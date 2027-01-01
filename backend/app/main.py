from typing import Literal
from fastapi import FastAPI, Query, HTTPException
from sqlalchemy import select, func, or_, not_, text
from app.db import Session
from app.models import Disclosure, Fund, Nav, Job, SyncState, Score
from datetime import date, datetime, timedelta
from app.sync_policy import daily_slot, bootstrap_cutoff
from app.research_metrics import calculate_research
from app.score_sync import VERSION as SCORE_VERSION, shortlist_evidence
from app.active_equity import canonical_category, canonical_plan, category_label, is_growth
from app.portfolio_engine import base_scheme_name, portfolio_history, portfolio_overlap
from app.queries import latest_scores
from app.sync_jobs import JOBS, job_mode
app=FastAPI(title="MF Tracker",version="1.0")
from app.benchmark_api import router as benchmark_router, mapped_benchmark
app.include_router(benchmark_router)
from app.whatif_api import router as whatif_router
app.include_router(whatif_router)
from app.comparison_report import ReportRequest, evidence as comparison_evidence, ai_report, config as report_config

@app.get('/api/comparison/config')
def comparison_config():
    return report_config()

@app.post('/api/comparison/report')
def comparison_report(request: ReportRequest):
    # Load trusted database records; the browser supplies only scheme IDs/options.
    data=comparison_evidence([detail(code) for code in request.codes],request.period)
    result=ai_report(data,request.web_search) if request.use_ai else {'status':'disabled','message':'Database analysis only. No AI or web request was made.'}
    return {'evidence':data,'ai':result}

Universe=Literal["","equity","debt","hybrid","index","etf","elss","international","gold_silver","multi_asset","cap"]
SHORTLIST_CATEGORIES=('Large Cap Fund','Flexi Cap Fund','Large & Mid Cap Fund','Mid Cap Fund','Small Cap Fund')
@app.get("/health")
def health():
    with Session() as db: db.execute(select(1))
    return {"status":"ok"}
def serial(f,score=None):
    research_score=None if not score else {"value":score.value,"coverage":score.coverage,"as_of":score.as_of,"version":score.version,"components":score.components}
    reason='; '.join((score.components or {}).get('unavailable_reasons',[])) if score else 'Research score has not been calculated.'
    if not score and not canonical_plan(f.plan,f.name): reason='Plan type is missing or unrecognized in the source data.'
    elif not score and not is_growth(f.option): reason='A Growth/Cumulative option is required; IDCW needs distribution-adjusted returns.'
    return {"code":f.code,"name":f.name,"amc":f.amc,"category":f.category,"category_display":category_label(f.category),"segment":f.segment,"plan":f.plan,"option":f.option,"metrics":f.metrics or {},"research_score":research_score,"research_score_reason":reason}
def latest_score(db,code):
    return db.scalar(select(Score).where(Score.code==code,Score.version==SCORE_VERSION).order_by(Score.as_of.desc()).limit(1))
def universe_clause(universe):
    text=func.lower(func.concat(func.coalesce(Fund.name,"")," ",func.coalesce(Fund.category,"")))
    any_text=lambda *values: or_(*(text.like("%"+value+"%") for value in values))
    if universe in ("equity","debt","hybrid"): return Fund.segment==universe.title()
    if universe=="index": return any_text("index fund")
    if universe=="etf": return any_text("exchange traded"," etf")
    if universe=="elss": return any_text("elss")
    if universe=="international": return any_text("overseas","international","global","foreign")
    if universe=="gold_silver": return any_text("gold","silver")
    if universe=="multi_asset": return any_text("multi asset")
    if universe=="cap": return any_text("small cap","mid cap","large cap","flexi cap")
@app.get("/api/funds")
def funds(q:str="", amc:str="", universe:Universe="", plan:Literal["","direct","regular"]="", option:Literal["","growth","idcw"]="", style:Literal["","active","passive"]="", category:str="", sort:Literal["name","return_1y","return_3y","return_5y","max_drawdown","research_score"]="name", direction:Literal["asc","desc"]="asc", page:int=Query(1,ge=1), size:int=Query(30,ge=1,le=100)):
    with Session() as db:
        query=select(Fund).where(Fund.active.is_(True))
        text=func.lower(func.concat(func.coalesce(Fund.name,"")," ",func.coalesce(Fund.category,"")))
        plan_text=func.lower(func.concat(func.coalesce(Fund.plan,"")," ",Fund.name))
        option_text=func.lower(func.concat(func.coalesce(Fund.option,"")," ",Fund.name))
        any_text=lambda *values: or_(*(text.like("%"+value+"%") for value in values))
        passive=any_text("index fund","exchange traded"," etf")
        if q: query=query.where(Fund.name.ilike("%"+q+"%"))
        if amc: query=query.where(Fund.amc==amc)
        if universe: query=query.where(universe_clause(universe))
        if plan: query=query.where(plan_text.like("%"+plan+"%"))
        if option=="growth": query=query.where(or_(option_text.like("%growth%"),option_text.like("%cumulative%")))
        elif option=="idcw": query=query.where(or_(option_text.like("%idcw%"),option_text.like("%dividend%")))
        if style=="passive": query=query.where(passive)
        elif style=="active": query=query.where(not_(passive))
        if category:
            raw_categories=db.scalars(select(Fund.category).where(Fund.active.is_(True),Fund.category.is_not(None)).distinct()).all()
            query=query.where(Fund.category.in_([raw for raw in raw_categories if category_label(raw)==category]))
        total=db.scalar(select(func.count()).select_from(query.subquery()))
        score_value=select(Score.value).where(Score.code==Fund.code,Score.version==SCORE_VERSION).order_by(Score.as_of.desc()).limit(1).scalar_subquery()
        col=Fund.name if sort=="name" else score_value if sort=="research_score" else Fund.metrics[sort].as_float()
        query=query.order_by((col.asc() if direction=="asc" else col.desc()).nullslast(),Fund.code)
        page_funds=db.scalars(query.offset((page-1)*size).limit(size)).all()
        scores=latest_scores(db,SCORE_VERSION,[fund.code for fund in page_funds])
        return {"total":total,"page":page,"items":[serial(f,scores.get(f.code)) for f in page_funds]}
@app.get("/api/amcs")
def amcs():
    with Session() as db:
        return db.scalars(select(Fund.amc).where(Fund.active.is_(True),Fund.amc.is_not(None),Fund.amc!="").distinct().order_by(Fund.amc)).all()
@app.get("/api/categories")
def categories(universe:Universe="",amc:str=""):
    with Session() as db:
        query=select(Fund.segment,Fund.category).where(Fund.active.is_(True))
        if amc: query=query.where(Fund.amc==amc)
        if universe: query=query.where(universe_clause(universe))
        grouped={}
        for segment,raw in db.execute(query.distinct()):
            if raw: grouped.setdefault(category_label(raw),set()).add(segment)
        return [{"category":category,"segments":sorted(segments)} for category,segments in sorted(grouped.items())]
@app.get('/api/shortlist')
def shortlist(category:str='Flexi Cap Fund',limit:int=Query(10,ge=3,le=30)):
    if category not in SHORTLIST_CATEGORIES: raise HTTPException(422,'Choose a supported active-equity category')
    with Session() as db:
        candidates=[fund for fund in db.scalars(select(Fund).where(Fund.active.is_(True),Fund.segment=='Equity')) if canonical_category(fund.category)==category and canonical_plan(fund.plan,fund.name)=='Direct' and is_growth(fund.option)]
        scores=latest_scores(db,SCORE_VERSION,[fund.code for fund in candidates])
        rows=[]
        for fund in candidates:
            score=scores.get(fund.code)
            evidence=shortlist_evidence(score) if score else {'qualified':False,'confidence':'low','reason':'Research score has not been calculated','gates':{}}
            rows.append({**serial(fund,score),**evidence})
        rows.sort(key=lambda row:((row['research_score'] or {}).get('value') is not None,(row['research_score'] or {}).get('value') or -1,(row['metrics'] or {}).get('return_5y') or -99),reverse=True)
        deduplicated={}
        for row in rows: deduplicated.setdefault(base_scheme_name(row['name']),row)
        rows=list(deduplicated.values())
        excluded={}
        for row in rows:
            if not row['qualified']: excluded[row['reason']]=excluded.get(row['reason'],0)+1
        return {'category':category,'plan':'Direct','option':'Growth','methodology':'Ranked only inside the same canonical category, plan and option. Category-reference benchmarks remain provisional.','eligible':len(rows),'qualified':sum(row['qualified'] for row in rows),'items':[row for row in rows if row['qualified']][:limit],'excluded':[{'reason':reason,'count':count} for reason,count in sorted(excluded.items())]}
@app.get("/api/status")
def status():
    with Session() as db:
        job=db.get(Job,"current")
        cutoff=bootstrap_cutoff(datetime.utcnow().date())
        recent=db.scalar(select(func.count(func.distinct(Nav.code))).join(Fund).where(Fund.active.is_(True),Nav.day>=cutoff))
        portfolio_coverage=db.scalar(select(func.count(func.distinct(Disclosure.code))).join(Fund,Fund.code==Disclosure.code).where(Fund.active.is_(True),Disclosure.kind=='portfolio'))
        return {"funds":db.scalar(select(func.count()).select_from(Fund).where(Fund.active.is_(True))),"recent_coverage":recent,"recent_since":cutoff,"history_complete":db.scalar(select(func.count()).select_from(Fund).where(Fund.active.is_(True),Fund.history_checked.is_not(None))),"portfolio_coverage":portfolio_coverage,"nav_rows":db.scalar(select(func.count()).select_from(Nav).join(Fund).where(Fund.active.is_(True))),"latest_nav":db.scalar(select(func.max(Nav.day)).join(Fund).where(Fund.active.is_(True))),"last_refresh":job.last_success if job else None,"error":job.last_error if job else None}
@app.get("/api/sync-progress")
def sync_progress():
    now=datetime.utcnow()
    def utc(value):
        return value.isoformat()+"Z" if value else None
    with Session() as db:
        worker=db.get(Job,'worker')
        needs_history=or_(Fund.history_checked.is_(None),Fund.history_checked<now-timedelta(days=30))
        total, complete, waiting=db.execute(select(
            func.count(Fund.code),
            func.count(Fund.code).filter(Fund.history_checked.is_not(None)),
            func.count(Fund.code).filter(Fund.retry_after>now,needs_history)
        ).where(Fund.active.is_(True))).one()
        due=db.scalar(select(func.count(Fund.code)).where(Fund.active.is_(True),needs_history))
        locks=set(db.scalars(text("SELECT objid FROM pg_locks WHERE locktype='advisory' AND granted AND classid=0 AND objsubid=1 AND database=(SELECT oid FROM pg_database WHERE datname=current_database())")))
        sources=[]
        for name in JOBS:
            job=db.get(Job,name); state=db.get(SyncState,name)
            mode=job_mode(name)
            next_run=state.next_request if state else None
            if name=="current" and job and job.last_success and job.last_success>=daily_slot(now):
                scheduled=daily_slot(now)+timedelta(days=1)
                next_run=max(next_run,scheduled) if next_run else scheduled
            if name=="history" and due and waiting>=due:
                retry=db.scalar(select(func.min(Fund.retry_after)).where(Fund.active.is_(True),or_(Fund.history_checked.is_(None),Fund.history_checked<now-timedelta(days=30)),Fund.retry_after>now))
                if retry: next_run=max(next_run,retry) if next_run else retry
            sources.append({"name":name,"label":JOBS[name][1],"running":JOBS[name][0] in locks,
                "mode":mode,"setup_complete":bool(mode=="setup" and job and job.last_success),
                "started_at":utc(job.started_at) if job else None,"finished_at":utc(job.finished_at) if job else None,
                "last_success":utc(job.last_success) if job else None,
                "error":job.last_error if job else None,"failures":state.failures if state else 0,
                "next_eligible":utc(next_run) if name!="bootstrap_5y" else None,
                "cursor":str(next_run.date()) if name=="bootstrap_5y" and next_run else None,
                "cooling_down":bool(state and state.failures and next_run and next_run>now)})
        recent=db.scalars(select(Fund).where(Fund.active.is_(True),Fund.history_checked.is_not(None)).order_by(Fund.history_checked.desc()).limit(5)).all()
        return {"checked_at":utc(now),"worker":{"active":bool(worker and worker.last_success and worker.last_success>=now-timedelta(minutes=2)),"last_seen":utc(worker.last_success) if worker else None},"total":total,"complete":complete,"pending":total-complete,"due":due,
            "retry_waiting":waiting,"percent":round(complete/total*100,2) if total else 0,
            "sources":sources,"recent":[{"name":f.name,"code":f.code,"at":utc(f.history_checked)} for f in recent]}
@app.get("/api/funds/{code}")
def detail(code:str):
    with Session() as db:
        fund=db.get(Fund,code)
        if not fund or not fund.active: raise HTTPException(404,"Fund not found")
        rows=db.execute(select(Nav.day,Nav.value).where(Nav.code==code).order_by(Nav.day)).all()
        benchmark=mapped_benchmark(db,code)
        benchmark_rows=[(date.fromisoformat(row['date']),row['value']) for row in benchmark['nav']] if benchmark else []
        research=calculate_research(rows,benchmark_rows) if is_growth(fund.option) else {"error":"Risk metrics require Growth/Cumulative-option NAV history."}
        portfolios=list(db.scalars(select(Disclosure).where(Disclosure.code==code,Disclosure.kind=='portfolio').order_by(Disclosure.day.desc()).limit(13)))
        portfolio=dict(portfolios[0].data) if portfolios else None
        if portfolio: portfolio['history']=portfolio_history([row.data for row in portfolios])
        ter=db.scalar(select(Disclosure).where(Disclosure.code==code,Disclosure.kind=='ter').order_by(Disclosure.day.desc(),Disclosure.id.desc()).limit(1))
        return {**serial(fund,latest_score(db,code)),"nav":[{"date":str(d),"value":v} for d,v in rows],"benchmark":benchmark,"research":research,"portfolio":portfolio,"expense_ratio":{"value":ter.data.get("ter"),"as_of":str(ter.day)} if ter else None}

@app.get('/api/portfolio-overlap/{left}/{right}')
def overlap(left:str,right:str):
    with Session() as db:
        funds=[db.get(Fund,code) for code in (left,right)]
        if any(not fund or not fund.active for fund in funds): raise HTTPException(404,'Fund not found')
        disclosures=[db.scalar(select(Disclosure).where(Disclosure.code==code,Disclosure.kind=='portfolio').order_by(Disclosure.day.desc()).limit(1)) for code in (left,right)]
        if any(row is None for row in disclosures): raise HTTPException(404,'Portfolio holdings are unavailable')
        return {'funds':[{'code':fund.code,'name':fund.name,'as_of':str(row.day)} for fund,row in zip(funds,disclosures)],'overlap':portfolio_overlap(disclosures[0].data.get('holdings'),disclosures[1].data.get('holdings'))}


@app.get("/api/funds/{code}/stock-returns")
def stock_returns(code: str, snapshot: date | None = None):
    from app.stock_returns import ranked
    with Session() as db:
        filters = (Disclosure.code == code, Disclosure.kind == 'portfolio')
        days = list(db.scalars(select(Disclosure.day).where(*filters)
                               .distinct().order_by(Disclosure.day.desc())))
        dates = list({d.strftime('%Y-%m'): d for d in reversed(days)}.values())[::-1]
        if not dates or (snapshot and snapshot not in dates):
            raise HTTPException(404, 'Snapshot unavailable')
        day = snapshot or dates[0]
        data = db.scalar(select(Disclosure.data).where(*filters, Disclosure.day == day))
    try:
        return dict(dates=dates, snapshot=day, **ranked(data.get('holdings', []), day))
    except OSError:
        return dict(dates=dates, snapshot=day, unavailable=True)
