from datetime import date, timedelta
from uuid import uuid4
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, ConfigDict, model_validator
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from app.db import Session
from app.models import Fund, Nav, Disclosure, PortfolioScenario
from app.active_equity import category_label, canonical_plan, normalized, is_growth
from app.portfolio_engine import base_scheme_name
from app.whatif import analyze
from app.score_sync import VERSION as SCORE_VERSION, fund_family
from app.queries import latest_scores

router = APIRouter(prefix='/api/whatif')

class Allocation(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)
    code: str = Field(min_length=1,max_length=30)
    weight: float = Field(gt=0,le=100)
    retained: bool = False

class Scenario(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)
    name: str = Field(default='My portfolio',min_length=1,max_length=120)
    investment: float = Field(default=1000000,gt=0,le=1e12)
    years: int = Field(default=5,ge=1,le=10)
    rebalance: str = Field(default='buy_hold',pattern='^(buy_hold|annual)$')
    goal_horizon: int = Field(default=5,ge=1,le=40)
    risk_profile: str = Field(default='unassessed',pattern='^(unassessed|conservative|balanced|aggressive)$')
    freshness_days: int = Field(default=75,ge=1,le=365)
    holding_limit: float = Field(default=10,gt=0,le=100)
    sector_limit: float = Field(default=30,gt=0,le=100)
    amc_limit: float = Field(default=40,gt=0,le=100)
    overlap_limit: float = Field(default=40,gt=0,le=100)
    funds: list[Allocation] = Field(min_length=1,max_length=12)

    @model_validator(mode='after')
    def validate_weights(self):
        if abs(sum(f.weight for f in self.funds)-100)>.01: raise ValueError('Allocations must total 100%.')
        if len({f.code for f in self.funds})!=len(self.funds): raise ValueError('A fund can appear only once.')
        return self

def inputs(db, config, include_history=True):
    codes=[r['code'] for r in config['funds']]
    funds={f.code:f for f in db.scalars(select(Fund).where(Fund.code.in_(codes)))}
    if len(funds)!=len(codes): raise HTTPException(422,'A selected fund no longer exists.')
    identities=[(normalized(f.amc),base_scheme_name(f.name)) for f in funds.values()]
    if len(set(identities))!=len(identities): raise HTTPException(422,'Select one plan/option per underlying scheme to avoid counting the same portfolio twice.')
    snapshots={c:[] for c in codes}
    for d in db.scalars(select(Disclosure).where(Disclosure.code.in_(codes),Disclosure.kind=='portfolio',Disclosure.day>=date.today()-timedelta(days=730)).order_by(Disclosure.day,Disclosure.id)):
        snapshots[d.code].append((d.day,d.data or {}))
    histories={c:[] for c in codes}
    if include_history:
        for row in db.execute(select(Nav.code,Nav.day,Nav.value).where(Nav.code.in_(codes),Nav.value>0).order_by(Nav.day)):
            histories[row.code].append((row.day,row.value))
    costs={}
    for d in db.scalars(select(Disclosure).where(Disclosure.code.in_(codes),Disclosure.kind=='ter').order_by(Disclosure.day,Disclosure.id)):
        value=(d.data or {}).get('ter')
        if isinstance(value,(int,float)) and value>=0: costs[d.code]=(d.day,value)
    return funds,snapshots,histories,costs

def run(db, config, include_history=True):
    return analyze(config,*inputs(db,config,include_history))

@router.post('/analyze')
def analysis(scenario: Scenario):
    with Session() as db: return run(db,scenario.model_dump())

class AlternativeRequest(BaseModel):
    scenario: Scenario
    replace: str

@router.post('/alternatives')
def alternatives(request: AlternativeRequest):
    config=request.scenario.model_dump()
    allocation=next((r for r in config['funds'] if r['code']==request.replace),None)
    if not allocation or allocation['retained']: raise HTTPException(422,'Choose an unpinned fund to replace.')
    with Session() as db:
        original=db.get(Fund,request.replace)
        if not original: raise HTTPException(404,'Fund not found')
        baseline=run(db,config,False)
        category,plan=category_label(original.category),canonical_plan(original.plan,original.name)
        option_key=lambda option: 'Growth' if is_growth(option) else normalized(option)
        options=option_key(original.option)
        if not plan: return {'items':[],'reason':'Plan type is unknown; comparable peers cannot be identified safely.'}
        if category=='Sectoral/Thematic' or fund_family(original)=='passive':
            return {'items':[],'reason':'This category needs a verified theme or tracking-index mandate before replacements can be treated as comparable peers.'}
        scores={code:score.value for code,score in latest_scores(db,SCORE_VERSION).items()}
        peers=[f for f in db.scalars(select(Fund).where(Fund.active.is_(True),Fund.segment==original.segment)) if f.code not in {r['code'] for r in config['funds']} and category_label(f.category)==category and canonical_plan(f.plan,f.name)==plan and option_key(f.option)==options and fund_family(f)==fund_family(original)]
        peers.sort(key=lambda f:scores[f.code] if scores.get(f.code) is not None else -1,reverse=True)
        results=[]
        # ponytail: screen the top 20 scored peers; expand only if the shortlist misses useful candidates.
        for f in peers[:20]:
            candidate={**config,'funds':[{**r,'code':f.code} if r['code']==request.replace else r for r in config['funds']]}
            try: result=run(db,candidate,False)
            except HTTPException: continue
            if result['month']!=baseline['month'] or result['coverage']<.999 or result['stale'] or baseline['coverage']<.999 or baseline['stale']: continue
            def max_overlap(r): return max((p['overlap'] for p in r['pairs'] if p['overlap'] is not None),default=0)
            results.append({'code':f.code,'name':f.name,'score':scores.get(f.code),'category':category,'plan':plan,'option':f.option,'before':{'overlap':max_overlap(baseline),'top_10':baseline['top_10'],'hhi':baseline['hhi'],'ter':baseline['weighted_ter']},'after':{'overlap':max_overlap(result),'top_10':result['top_10'],'hhi':result['hhi'],'ter':result['weighted_ter']},'warnings':result['warnings']})
        results.sort(key=lambda r:(r['after']['overlap'],r['after']['top_10']))
        return {'items':results[:6],'reason':'Screened up to 20 highest-scored peers in the same category, segment, plan and option. Only complete, fresh, same-month comparisons are shown. Lower overlap does not imply better returns.'}

class SaveRequest(BaseModel):
    scenario: Scenario
    id: str | None = Field(default=None,max_length=36)
    expected_revision: int = Field(default=0,ge=0)

@router.post('/scenarios')
def save(request: SaveRequest):
    config=request.scenario.model_dump()
    with Session() as db:
        ident=request.id or str(uuid4())
        revision=db.scalar(select(func.max(PortfolioScenario.revision)).where(PortfolioScenario.id==ident)) or 0
        if request.id and not revision: raise HTTPException(404,'Scenario not found')
        if revision!=request.expected_revision: raise HTTPException(409,'A newer revision exists. Reload before saving.')
        result=run(db,config)
        row=PortfolioScenario(id=ident,revision=revision+1,name=config['name'],config=config,result=result)
        db.add(row)
        try: db.commit()
        except IntegrityError:
            db.rollback(); raise HTTPException(409,'A newer revision exists. Reload before saving.')
        return {'id':ident,'revision':revision+1,'result':result}

@router.get('/scenarios')
def saved():
    with Session() as db:
        return [{'id':r.id,'revision':r.revision,'name':r.name,'created_at':str(r.created_at)} for r in db.scalars(select(PortfolioScenario).order_by(PortfolioScenario.created_at.desc()).limit(200))]

@router.get('/scenarios/{ident}/{revision}')
def load(ident:str, revision:int):
    with Session() as db:
        row=db.get(PortfolioScenario,(ident,revision))
        if not row: raise HTTPException(404,'Scenario not found')
        return {'id':row.id,'revision':row.revision,'config':row.config,'result':row.result,'created_at':str(row.created_at)}
