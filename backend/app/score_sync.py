import html, json, re
from datetime import date, datetime
import httpx
from sqlalchemy import select, func
from sqlalchemy.dialects.postgresql import insert
from app.active_equity import canonical_category, canonical_plan, category_key, category_label, is_active_equity, is_growth, normalized
from app.benchmark_api import mapped_benchmark
from app.db import Session
from app.ingestion import archive
from app.models import Disclosure, Fund, Job, Nav, Score
from app.research_metrics import calculate_research

VERSION='fund-universe-1.0-category-reference'
TER_PAGE='https://www.amfiindia.com/ter-of-mf-schemes'
TER_API='https://www.amfiindia.com/api'
WEIGHTS_BY_FAMILY={
    'active_equity':{'consistency':.30,'downside_risk':.25,'benchmark_adjusted':.20,'cost':.15,'portfolio_stewardship':.10},
    'passive':{'tracking':.40,'cost':.25,'aum_liquidity':.20,'operational_benchmark_fit':.15},
    'debt':{'downside_stability':.25,'credit_quality_concentration':.25,'duration_alignment':.20,'cost':.15,'liquidity_stewardship':.15},
    'hybrid':{'consistency':.30,'downside_risk':.25,'allocation_stability':.20,'cost':.15,'portfolio_stewardship':.10},
}
WEIGHTS=WEIGHTS_BY_FAMILY['active_equity']
REQUIRED_COVERAGE={'active_equity':.90,'passive':.80,'debt':.70,'hybrid':.70}

def fund_family(fund):
    text=((fund.category or '')+' '+fund.name).lower()
    if any(term in text for term in ('index fund','exchange traded',' etf')): return 'passive'
    if is_active_equity(fund): return 'active_equity'
    if fund.segment=='Debt': return 'debt'
    if fund.segment=='Hybrid': return 'hybrid'

def eligible_fund(fund):
    family=fund_family(fund);plan=canonical_plan(fund.plan,fund.name)
    return bool(family and plan and ('open ended' in (fund.category or '').lower()) and (is_growth(fund.option) or family=='passive'))

def parse_amcs(page):
    text=page.replace('\\"','"')
    return {normalized(html.unescape(name)):identifier for identifier,name in re.findall(r'"mfId":"(\d+)","mfName":"([^"]+)',text)}

def latest_month(client,today):
    year=f'{today.year}-{today.year+1}' if today.month>=4 else f'{today.year-1}-{today.year}'
    rows=client.get(TER_API+'/populate-ter-month',params={'year':year}).json()
    eligible=[row['MonthNumber'] for row in rows if datetime.strptime(row['MonthNumber'],'%m-%Y').date().replace(day=1)<=today.replace(day=1)]
    if not eligible: raise ValueError('AMFI TER has no available month')
    return max(eligible,key=lambda value:datetime.strptime(value,'%m-%Y'))

def category_ids(client):
    result={}
    broad_categories=[row['SchemeCat_Desc'] for row in client.get(TER_API+'/populate-sub-category',params={'type':1}).json()]
    for broad in broad_categories:
        for row in client.get(TER_API+'/populate-sub-category',params={'category':broad}).json(): result[broad+' - '+row['SubCat_Desc']]=str(row['SchemeCat_Id'])
    return result

def ter_rows(client,params):
    rows=[];page=1
    while True:
        response=client.get(TER_API+'/populate-te-rdata-revised',params={**params,'page':page});response.raise_for_status()
        payload=response.json();rows.extend(payload.get('data',[]))
        if page>=payload.get('meta',{}).get('pageCount',1): return rows
        page+=1

def sync_ter(db,client=None,today=None):
    today=today or date.today(); owned=client is None
    client=client or httpx.Client(headers={'User-Agent':'MF Atlas/1.0','Accept':'application/json'},timeout=90,follow_redirects=True)
    try:
        page=client.get(TER_PAGE);page.raise_for_status();amcs=parse_amcs(page.text)
        month=latest_month(client,today);categories=category_ids(client)
        funds=[fund for fund in db.scalars(select(Fund).where(Fund.active.is_(True))) if eligible_fund(fund)]
        month_start=datetime.strptime(month,'%m-%Y').date()
        current_codes=set(db.scalars(select(Disclosure.code).where(Disclosure.kind=='ter',Disclosure.day>=month_start)))
        pairs={(normalized(fund.amc),category_key(fund.category)) for fund in funds if fund.code not in current_codes}
        records={}
        for amc,category in sorted(pairs):
            if amc not in amcs or category not in categories: continue
            params={'MF_ID':amcs[amc],'Month':month,'strCat':categories[category],'strType':'1','pageSize':100}
            for row in ter_rows(client,params):
                key=(amc,normalized(row.get('Scheme_Name')))
                if key not in records or row.get('TER_Date','')>records[key].get('TER_Date',''): records[key]=row
        raw=archive(db,'AMFI-TER:'+month,json.dumps(list(records.values()),separators=(',',':')),[])
        loaded=0;missing=[]
        for fund in funds:
            row=records.get((normalized(fund.amc),normalized(fund.name)))
            if not row:
                if fund.code in current_codes: loaded+=1
                else: missing.append(fund.code)
                continue
            prefix='D' if canonical_plan(fund.plan,fund.name)=='Direct' else 'R'
            day=datetime.fromisoformat(row['TER_Date'].replace('Z','+00:00')).date()
            value=float(row[prefix+'_TER'])/100
            if not 0<=value<=.25: missing.append(fund.code);continue
            data={'ter':value,'ber':float(row[prefix+'_BER'])/100,'brokerage':float(row[prefix+'_BrokerageCost'])/100,'transaction_cost':float(row[prefix+'_TransactionCost'])/100,'statutory_levies':float(row[prefix+'_StatutoryLevies'])/100,'plan':canonical_plan(fund.plan,fund.name),'scheme_name':row['Scheme_Name'],'nsdl_scheme_code':row['NSDLSchemeCode'],'raw_id':raw.id}
            disclosure=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='ter',Disclosure.day==day))
            if disclosure: disclosure.source=TER_PAGE;disclosure.data=data
            else: db.add(Disclosure(code=fund.code,day=day,source=TER_PAGE,kind='ter',data=data))
            loaded+=1
        db.commit()
        return {'month':month,'eligible':len(funds),'loaded':loaded,'missing':len(missing)}
    finally:
        if owned: client.close()

def percentile(rows,key,higher=True):
    values=sorted(row[key] for row in rows if row.get(key) is not None)
    if len(values)<10:return {}
    result={}
    for row in rows:
        value=row.get(key)
        if value is None:continue
        below=sum(item<value for item in values);equal=sum(item==value for item in values)
        score=(below+(equal-1)/2)/(len(values)-1)*100
        result[row['code']]=score if higher else 100-score
    return result

def score_rows(rows):
    groups={}
    for row in rows: groups.setdefault((row.get('family','active_equity'),row['category'],row['plan'],row.get('option','Growth')),[]).append(row)
    results=[]
    for (family,category,plan,option),all_rows in groups.items():
        peers=[row for row in all_rows if (row.get('raw',{}).get('monthly_observations') or 0)>=36]
        ranks={
            'beat_rate':percentile(peers,'beat_rate'),
            'rolling_excess':percentile(peers,'rolling_excess'),
            'sortino':percentile(peers,'sortino'),
            'drawdown':percentile(peers,'drawdown'),
            'downside_capture':percentile(peers,'downside_capture',False),
            'standard_deviation':percentile(peers,'standard_deviation',False),
            'alpha':percentile(peers,'alpha'),
            'ter':percentile(peers,'ter',False),
            'tracking_difference':percentile(peers,'tracking_difference'),
            'tracking_error':percentile(peers,'tracking_error',False),
            'beta_fit':percentile(peers,'beta_fit'),
            'portfolio_quality':percentile(peers,'portfolio_quality'),
        }
        for row in all_rows:
            code=row['code']
            def average(keys):
                values=[ranks[key].get(code) for key in keys]
                return sum(values)/len(values) if all(value is not None for value in values) else None
            if family=='passive':
                components={'tracking':average(('tracking_difference','tracking_error')),'cost':average(('ter',)),'aum_liquidity':None,'operational_benchmark_fit':average(('beta_fit',))}
            elif family=='debt':
                components={'downside_stability':average(('sortino','drawdown','standard_deviation')),'credit_quality_concentration':None,'duration_alignment':None,'cost':average(('ter',)),'liquidity_stewardship':None}
            elif family=='hybrid':
                components={'consistency':average(('beat_rate','rolling_excess')),'downside_risk':average(('sortino','drawdown','downside_capture','standard_deviation')),'allocation_stability':None,'cost':average(('ter',)),'portfolio_stewardship':average(('portfolio_quality',))}
            else:
                components={'consistency':average(('beat_rate','rolling_excess')),'downside_risk':average(('sortino','drawdown','downside_capture','standard_deviation')),'benchmark_adjusted':average(('alpha',)),'cost':average(('ter',)),'portfolio_stewardship':average(('portfolio_quality',))}
            weights=WEIGHTS_BY_FAMILY[family]
            coverage=sum(weight for name,weight in weights.items() if components[name] is not None)
            value=sum(weights[name]*component for name,component in components.items() if component is not None)
            missing=[name for name,component in components.items() if component is None]
            results.append({**row,'value':round(value,2) if coverage>=REQUIRED_COVERAGE[family]-1e-9 and len(peers)>=10 else None,'coverage':coverage,'weights':weights,'components':components,'missing':missing,'peer_count':len(peers),'cohort':category+' · '+plan+' · '+option})
    return results

def calculate_scores(db,as_of=None):
    as_of=as_of or db.scalar(select(func.max(Nav.day)));
    funds=[fund for fund in db.scalars(select(Fund).where(Fund.active.is_(True))) if eligible_fund(fund)]
    rows=[]
    for fund in funds:
        nav=db.execute(select(Nav.day,Nav.value).where(Nav.code==fund.code).order_by(Nav.day)).all()
        benchmark=mapped_benchmark(db,fund.code)
        benchmark_rows=[(date.fromisoformat(row['date']),row['value']) for row in benchmark['nav']] if benchmark else []
        research=calculate_research(nav,benchmark_rows)
        rolling=research.get('rolling_1y') or {}
        disclosure=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='ter').order_by(Disclosure.day.desc()).limit(1))
        portfolio=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='portfolio').order_by(Disclosure.day.desc()).limit(1))
        family=fund_family(fund)
        rows.append({'code':fund.code,'family':family,'category':category_label(fund.category),'plan':canonical_plan(fund.plan,fund.name),'option':'Growth' if is_growth(fund.option) else 'Accumulation','beat_rate':rolling.get('beat_rate'),'rolling_excess':(rolling.get('fund',{}).get('average')-rolling.get('benchmark',{}).get('average')) if rolling else None,'sortino':research.get('sortino'),'drawdown':research.get('max_drawdown'),'downside_capture':research.get('downside_capture'),'standard_deviation':research.get('standard_deviation'),'alpha':research.get('alpha'),'tracking_difference':-abs(research['tracking_difference']) if research.get('tracking_difference') is not None else None,'tracking_error':research.get('tracking_error'),'beta_fit':-abs(research['beta']-1) if research.get('beta') is not None else None,'ter':disclosure.data.get('ter') if disclosure else None,'portfolio_quality':-portfolio.data.get('hhi') if portfolio and portfolio.data.get('hhi') is not None else None,'raw':{'family':family,'monthly_observations':research.get('monthly_observations'),'reference':benchmark['name'] if benchmark else None,'reference_verified':False,'ter_as_of':str(disclosure.day) if disclosure else None,'portfolio_as_of':str(portfolio.day) if portfolio else None}})
    scored=score_rows(rows)
    for row in scored:
        components={'status':'provisional' if row['value'] is not None else 'insufficient_data','family':row['family'],'cohort':row['cohort'],'peer_count':row['peer_count'],'weights':row['weights'],'scores':row['components'],'missing':row['missing'],'inputs':row['raw'],'maximum_available_score':round(row['coverage']*100,2)}
        statement=insert(Score).values(code=row['code'],version=VERSION,as_of=as_of,value=row['value'],coverage=row['coverage'],components=components)
        db.execute(statement.on_conflict_do_update(index_elements=['code','version','as_of'],set_={'value':statement.excluded.value,'coverage':statement.excluded.coverage,'components':statement.excluded.components}))
    db.commit()
    return {'version':VERSION,'as_of':str(as_of),'candidates':len(rows),'scored':sum(row['value'] is not None for row in scored)}

def refresh_active_equity_scores():
    with Session() as db:
        ter=sync_ter(db);scores=calculate_scores(db)
        job=db.get(Job,'active_equity_scores') or Job(name='active_equity_scores');job.last_success=datetime.utcnow();job.last_error=None;db.add(job);db.commit()
        return {'ter':ter,'scores':scores}

def main(): print(refresh_active_equity_scores(),flush=True)
if __name__=='__main__': main()
