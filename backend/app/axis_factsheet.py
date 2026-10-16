"""Published Axis factsheet metadata; image portfolios are never treated as full holdings."""
import hashlib,json,re
from datetime import datetime
from urllib.parse import urljoin
from sqlalchemy import select
from app.canara_factsheet import Tables
from app.ingestion import archive
from app.models import Fund,Disclosure
from app.portfolio_engine import base_scheme_name,_day
from app.portfolio_sync import recent_months

ROOT='https://www.axismf.com/efactsheet/'

def parse_page(page):
    parser=Tables();parser.feed(page)
    rows=[[c[0] for c in row if c[0]] for row in parser.rows]
    title=next((r[0] for r in rows if r and re.match(r'^AXIS .+(?:FUND|ETF)',r[0],re.I)),None)
    if not title: raise ValueError('Axis scheme title missing')
    data={'scheme_name':re.sub(r'\s*(?:\(|Formerly known as).*$','',title,flags=re.I).strip().rstrip(' ^'),'source_limitations':['Portfolio tables are images; this adapter loads metadata only.']}
    for row in rows:
        if row and row[0].startswith('AS ON') and (day:=_day([row[0]])): data['as_of']=str(day)
        if len(row)!=2: continue
        label,value=row
        if label=='BENCHMARK': data['official_benchmark']=value
        if label.startswith('AS ON') and (day:=_day([label])):
            data['as_of']=str(day)
            if m:=re.fullmatch(r'([\d,.]+)\s*Cr\.',value,re.I): data['aum_inr']=float(m[1].replace(',',''))*10_000_000
        if label=='MONTHLY AVERAGE' and (m:=re.fullmatch(r'([\d,.]+)\s*Cr\.',value,re.I)): data['average_aum_inr']=float(m[1].replace(',',''))*10_000_000
        if label=='STATISTICAL MEASURES': data['amc_reported_metrics_period']=value
        for heading,key,scale in [('Standard Deviation','standard_deviation',100),('Beta','beta',1),('Sharpe Ratio','sharpe',1)]:
            if label.rstrip('*')==heading and re.fullmatch(r'-?[\d.]+%?',value): data.setdefault('amc_reported_metrics',{})[key]=float(value.rstrip('%'))/scale
        if label.startswith('PORTFOLIO TURNOVER') and (m:=re.match(r'([\d.]+)\s*times',value)): data['reported_portfolio_turnover']=float(m[1])
        for heading,key in [('Residual Maturity','average_maturity'),('Modified Duration','modified_duration'),('Macaulay Duration','macaulay_duration')]:
            if label.rstrip('*')==heading and (m:=re.fullmatch(r'([\d.]+)\s*(days?|years?)',value,re.I)): data[key]={'value':float(m[1]),'unit':m[2].lower()}
        if label in ('Large Cap:','Mid Cap:','Small Cap:','Cash & Others:') and re.fullmatch(r'[\d.]+%',value): data.setdefault('reported_market_cap',{})[label.rstrip(':')]=float(value[:-1])/100
    managers=[r[0] for r in rows if len(r)==1 and re.match(r'^(?:Mr\.|Ms\.)',r[0])]
    if managers: data['fund_managers']=managers
    if not data.get('as_of') or max(data.get('aum_inr',0),data.get('average_aum_inr',0))<=0: raise ValueError('Factsheet must report a date and positive AUM or average AUM')
    if not data.get('official_benchmark'): data['source_limitations'].append('Benchmark not available as source text.')
    if not data.get('aum_inr'): data['source_limitations'].append('Month-end AUM not available as source text; average AUM is stored separately.')
    if datetime.fromisoformat(data['as_of']).date()>datetime.utcnow().date(): raise ValueError('Future-dated factsheet')
    return data

def sync_factsheet(db,client,amc):
    index=None
    for month in recent_months(count=4):
        url=ROOT+month.strftime('%b-%Y')+'/index.html';response=client.get(url)
        if response.status_code==404: continue
        response.raise_for_status();index=response;break
    if index is None: raise ValueError('No published recent Axis digital factsheet found')
    urls=list(dict.fromkeys(urljoin(str(index.url),link.replace('\\','/')) for link in re.findall(r'href=["\'](Innerpage[/\\][^"\']+\.html)',index.text,re.I)))
    funds=db.scalars(select(Fund).where(Fund.amc==amc,Fund.active.is_(True))).all();by_name={}
    for fund in funds: by_name.setdefault(base_scheme_name(fund.name),[]).append(fund)
    loaded=set();unmatched=[];errors=[]
    for url in urls:
        if re.search(r'/(?:How-to-read|Tax-Reckoner|equity-market|fixed-income-outlook|Hybrid-outlook|product-labelling|annexure|disclaimer)\.html$',url,re.I): continue
        try:
            response=client.get(url);response.raise_for_status()
            # Index links also include market commentary and legal pages.
            try: data=parse_page(response.text)
            except ValueError as exc:
                if str(exc)=='Axis scheme title missing': continue
                raise
            matches=by_name.get(base_scheme_name(data['scheme_name']),[])
            if not matches: unmatched.append(data['scheme_name']);continue
            raw=archive(db,'AMC-DIGITAL-FACTSHEET:'+url,json.dumps({'url':url,'sha256':hashlib.sha256(response.content).hexdigest(),'html':response.text}),[])
            day=datetime.fromisoformat(data['as_of']).date()
            for fund in matches:
                values={**data,'raw_id':raw.id,'source_url':url}
                d=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='factsheet',Disclosure.day==day))
                if d: d.source=url;d.data=values
                else: db.add(Disclosure(code=fund.code,kind='factsheet',day=day,source=url,data=values))
                loaded.add(fund.code)
            db.commit()
        except Exception as exc: db.rollback();errors.append(url+': '+str(exc))
    if not loaded: raise ValueError('No matching dated Axis fund metadata loaded: '+ '; '.join(errors[:3]))
    return {'funds':len(loaded),'source':str(index.url),'unmatched':unmatched,'errors':len(errors),'source_errors':errors,'holdings_loaded':False}
