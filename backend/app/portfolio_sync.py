import hashlib, html, json, os, re
from datetime import datetime
from urllib.parse import urljoin
import httpx
from sqlalchemy import select
from app.active_equity import normalized
from app.db import Session
from app.ingestion import archive
from app.models import Disclosure, Fund, Job
from app.portfolio_engine import base_scheme_name, calculate_portfolio, parse_market_caps, parse_portfolio_xls, parse_portfolio_xlsx

DIRECTORY_PAGE='https://www.amfiindia.com/online-center/portfolio-disclosure'
PPFAS_PAGE='https://amc.ppfas.com/downloads/portfolio-disclosure/'
CAP_PAGE='https://www.amfiindia.com/otherdata/categorisation-of-stocks'

def latest_links(page):
    links=re.findall(r'href=["\']([^"\']+\.xlsx[^"\']*)',page,re.I);dated=[]
    for link in links:
        match=re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)_(\d{1,2})_(20\d{2})',link,re.I)
        if match: dated.append((datetime.strptime(' '.join(match.groups()),'%B %d %Y').date(),urljoin(PPFAS_PAGE,link)))
    if not dated: raise ValueError('No dated PPFAS portfolio spreadsheets found')
    newest=max(day for day,_ in dated)
    return newest,sorted({url for day,url in dated if day==newest})

def portfolio_sources(page):
    decoded=html.unescape(page.replace('\\"','"').replace('\\u0026','&').replace('\\/','/'))
    return [(name,url) for name,url in re.findall(r'"mf_name":"([^"]+)".*?"amc_monthly_portfolio_disclosure":"([^"]*)"',decoded) if url]

def workbook_links(page_url,page):
    links=[]
    for link in re.findall(r'href=["\']([^"\']+\.xlsx?(?:\?[^"\']*)?)',page,re.I):
        url=urljoin(page_url,html.unescape(link))
        if url not in links: links.append(url)
    portfolio=[url for url in links if 'portfolio' in url.lower()]
    if portfolio: links=portfolio
    monthly=[url for url in links if 'monthly' in url.lower() and 'fortnight' not in url.lower()]
    if monthly: links=monthly
    dated=[]
    for url in links:
        match=re.search(r'(\d{1,2})(?:st|nd|rd|th)?[-_. ](Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)[-_. ](\d{2,4})',url,re.I)
        if match:
            year=int(match.group(3));year=year+2000 if year<100 else year
            dated.append(((year,datetime.strptime(match.group(2)[:3],'%b').month,int(match.group(1))),url))
            continue
        match=re.search(r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)[-_. ](20\d{2})',url,re.I)
        if match: dated.append(((int(match.group(2)),datetime.strptime(match.group(1)[:3],'%b').month,0),url))
    if dated:
        newest=max(day for day,_ in dated);links=[url for day,url in dated if day==newest]
    return links[:25]

def market_cap_link(page):
    links=re.findall(r'https?[^"\\ ]*AverageMarketCapitalization[^"\\ ]*\.xlsx[^"\\ ]*',page,re.I)
    if not links: raise ValueError('AMFI market-cap spreadsheet link is missing')
    def key(link):
        match=re.search(r'(\d{1,2})(?:June|Jun|Dec)(20\d{2})',link,re.I)
        return (int(match.group(2)),int(match.group(1))) if match else (0,0)
    return max(links,key=key)

def ingest_workbooks(db,client,links,funds,caps,cap_url,fallback_day=None):
    by_name={}
    for fund in funds: by_name.setdefault(base_scheme_name(fund.name),[]).append(fund)
    loaded=set();documents=0;unmatched=[];errors=[]
    for url in links:
        try:
            response=client.get(url);response.raise_for_status()
            portfolios=parse_portfolio_xlsx(response.content) if response.content.startswith(b'PK') else parse_portfolio_xls(response.content);documents+=1
            digest=hashlib.sha256(response.content).hexdigest()
            raw=archive(db,'AMC-PORTFOLIO:'+url,json.dumps({'url':url,'sha256':digest},separators=(',',':')),[])
            for parsed in portfolios:
                matches=by_name.get(base_scheme_name(parsed['scheme_name']),[])
                if not matches: unmatched.append(parsed['scheme_name']);continue
                day=parsed['as_of'] or fallback_day
                if not day: unmatched.append(parsed['scheme_name']+' (missing date)');continue
                for fund in matches:
                    data=calculate_portfolio(parsed['holdings'],caps,fund.category)
                    data.update({'scheme_name':parsed['scheme_name'],'as_of':str(day),'source_url':url,'market_cap_source':cap_url,'raw_id':raw.id})
                    disclosure=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='portfolio',Disclosure.day==day))
                    if disclosure: disclosure.source=url;disclosure.data=data
                    else: db.add(Disclosure(code=fund.code,day=day,source=url,kind='portfolio',data=data))
                    loaded.add(fund.code)
        except Exception as exc: errors.append(f'{url}: {exc}')
    return loaded,documents,unmatched,errors

def sync_portfolios(db,client=None,only_amc=None):
    owned=client is None
    client=client or httpx.Client(headers={'User-Agent':'MF Atlas/1.0'},timeout=30,follow_redirects=True)
    try:
        directory=client.get(DIRECTORY_PAGE);directory.raise_for_status();sources=portfolio_sources(directory.text)
        if only_amc: sources=[source for source in sources if normalized(source[0])==normalized(only_amc)]
        cap_page=client.get(CAP_PAGE);cap_page.raise_for_status();cap_url=market_cap_link(cap_page.text)
        cap_file=client.get(cap_url);cap_file.raise_for_status();caps=parse_market_caps(cap_file.content)
        funds=db.scalars(select(Fund).where(Fund.active.is_(True))).all();funds_by_amc={}
        for fund in funds: funds_by_amc.setdefault(normalized(fund.amc),[]).append(fund)
        loaded=set();documents=0;errors=[];unmatched=[];checked=0;discovered=0
        for amc,page_url in sources:
            amc_funds=funds_by_amc.get(normalized(amc),[])
            if not amc_funds: continue
            checked+=1
            try:
                page=client.get(page_url);page.raise_for_status()
                if page_url.rstrip('/')==PPFAS_PAGE.rstrip('/'): fallback_day,links=latest_links(page.text)
                else: fallback_day=None;links=workbook_links(page_url,page.text)
                if not links: raise ValueError('No directly linked XLSX portfolio found')
                discovered+=1
                source_loaded,count,source_unmatched,source_errors=ingest_workbooks(db,client,links,amc_funds,caps,cap_url,fallback_day)
                loaded.update(source_loaded);documents+=count;unmatched.extend(source_unmatched);errors.extend(source_errors);db.commit()
                source_job=db.get(Job,'portfolio:'+normalized(amc)) or Job(name='portfolio:'+normalized(amc))
                source_job.last_success=datetime.utcnow();source_job.last_error='; '.join(source_errors[:3]) or None;db.add(source_job);db.commit()
            except Exception as exc:
                db.rollback();errors.append(f'{amc}: {exc}')
                source_job=db.get(Job,'portfolio:'+normalized(amc)) or Job(name='portfolio:'+normalized(amc));source_job.last_error=str(exc);db.add(source_job);db.commit()
        job=db.get(Job,'portfolios') or Job(name='portfolios');job.last_success=datetime.utcnow();job.last_error='; '.join(errors[:5]) or None;db.add(job);db.commit()
        return {'sources_checked':checked,'sources_discovered':discovered,'documents':documents,'funds_loaded':len(loaded),'unmatched':len(set(unmatched)),'errors':len(errors),'market_caps':len(caps)}
    except Exception as exc:
        db.rollback();job=db.get(Job,'portfolios') or Job(name='portfolios');job.last_error=str(exc);db.add(job);db.commit();raise
    finally:
        if owned: client.close()

def main():
    with Session() as db: print(json.dumps(sync_portfolios(db,only_amc=os.getenv('PORTFOLIO_AMC')),indent=2),flush=True)
if __name__=='__main__': main()
