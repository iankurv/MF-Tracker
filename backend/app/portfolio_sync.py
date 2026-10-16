import base64, hashlib, html, json, re
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from io import BytesIO
from urllib.parse import quote, unquote, urljoin
from uuid import uuid4
from zipfile import ZipFile
import httpx
from sqlalchemy import select
from app.active_equity import normalized
from app.ingestion import archive
from app.models import Disclosure, Fund, Job
from app.portfolio_engine import base_scheme_name, bandhan_scheme_key, calculate_portfolio, portfolio_issues, parse_market_caps, parse_portfolio_xls, parse_portfolio_xlsx

DIRECTORY_PAGE='https://www.amfiindia.com/online-center/portfolio-disclosure'
PPFAS_PAGE='https://amc.ppfas.com/downloads/portfolio-disclosure/'
CAP_PAGE='https://www.amfiindia.com/otherdata/categorisation-of-stocks'
MIRAE_DOWNLOADS='https://www.miraeassetmf.co.in/AjaxService/GetDownloadsData'
UTI_DOWNLOADS='https://www.utimf.com/api/page/forms-and-downloads-downloads'
ICICI_API='https://apimf.icicipruamc.com/nms/v1/downloads'
ICICI_BLOB='https://www.icicipruamc.com/blob'
SBI_PAGE='https://www.sbimf.com/portfolios'
SBI_PORTFOLIOS='https://www.sbimf.com/ajaxcall/CMS/GetSchemePortfolioSheets'
TATA_PAGE='https://www.tatamutualfund.com/schemes-related/portfolio'
MOTILAL_ROOT='https://www.motilaloswalmf.com'
MOTILAL_INDEX=MOTILAL_ROOT+'/query-index.json'
HDFC_FILES='https://files.hdfcfund.com/s3fs-public/'
ONE360_PAGE='https://www.360.one/asset/mutual-funds/downloads/'
INVESCO_HOLDINGS='https://www.invescomutualfund.com/api/CompleteMonthlyHoldings'
QUANT_ROOT='https://quantmutual.com'
QUANT_FILES=QUANT_ROOT+'/statutorydisclosures.aspx/displaydisclouser2'
BANDHAN_FILES='https://bandhanmutual.com/investor/v1/dashboard/cms-call'
JIO_ROOT='https://www.jioblackrockamc.com'

def recent_months(now=None,count=2):
    day=(now or date.today()).replace(day=1)-timedelta(days=1)
    result=[]
    for _ in range(count):
        result.append(day)
        day=day.replace(day=1)-timedelta(days=1)
    return result

def jio_documents(client,section,months=2,now=None):
    # The public month selector uses a Next server action; discover its current ID each run.
    page_url=JIO_ROOT+'/statutory-disclosure/'+('fund-documents' if section=='factsheet' else 'disclosures')+'/'+section
    page=client.get(page_url);page.raise_for_status()
    scripts=re.findall(r'<script[^>]+src="([^"]+statutory-disclosure[^\"]+\.js)"',page.text)
    action=None
    for script in scripts:
        response=client.get(urljoin(JIO_ROOT,script));response.raise_for_status()
        match=re.search(r'createServerReference\)\("([0-9a-f]+)"[^;]*?"getDisclosureL3Data"',response.text)
        if match: action=match[1];break
    if not action: raise ValueError('Jio public disclosure selector changed; no download action found')
    for day in recent_months(now,months):
        fiscal=day.year if day.month>=4 else day.year-1
        response=client.post(page_url,headers={'Next-Action':action,'Content-Type':'text/plain;charset=UTF-8','Origin':JIO_ROOT},json=[section,{'year':f'FI{fiscal}-{fiscal+1}','month':day.strftime('%B')},'MF'])
        response.raise_for_status()
        payload=next((json.loads(line.split(':',1)[1]) for line in response.text.splitlines() if re.match(r'^\d+:\{"data":',line)),None)
        if payload is None or not isinstance(payload.get('data'),list): raise ValueError('Jio disclosure selector returned an unrecognized response')
        rows=payload['data']
        if payload.get('meta',{}).get('pagination',{}).get('total',len(rows))>len(rows): raise ValueError('Jio disclosure listing is paginated; refusing partial coverage')
        yield [r for r in rows if r.get('year')==f'FI{fiscal}-{fiscal+1}' and r.get('month')==day.strftime('%B')]

def jio_links(client,months=2,now=None):
    links=[]
    for rows in jio_documents(client,'monthly-portfolio-disclosure',months,now):
        rows=[r for r in rows if (r.get('file') or {}).get('ext','').lower() in ('.xlsx','.xls')]
        # One consolidated workbook contains the same scheme tables as the individual downloads.
        combined=[r for r in rows if re.match(r'^JioBlackRock Mutual Fund-Monthly-Portfolio-',r.get('title',''),re.I)]
        for row in combined or rows:
            url=row['file']['url']
            if not url.startswith('https://'): raise ValueError('Jio portfolio download URL is not HTTPS')
            links.append(url)
    return list(dict.fromkeys(links))

def hdfc_links(funds,months=2,now=None):
    links=[]
    for day in recent_months(now,months):
        published=(day.replace(day=28)+timedelta(days=4)).replace(day=1)
        for name in sorted({fund.name for fund in funds}):
            name=re.sub(r'large\s*&\s*mid cap','Large Mid Cap',name,flags=re.I)
            name=re.sub(r'banking\s*&\s*financial','Banking Financial',name,flags=re.I)
            name=re.sub(r'\bdividend yield fund\b','Dividend Yield Fund',name,flags=re.I)
            name=re.sub(r'\binnovation fund\b','Innovation Fund',name,flags=re.I)
            filename=f'Monthly {name} - {day.day} {day.strftime("%B %Y")}.xlsx'
            links.append(HDFC_FILES+published.strftime('%Y-%m')+'/'+quote(filename))
    return links

def one360_links(page,months=2):
    pairs=re.findall(r'fileName\\?":\\?"([^"]+).*?fileUrl\\?":\\?"([^"]+)',page,re.I)
    dated=[]
    for name,url in pairs:
        url=url.rstrip('\\')
        if 'monthlyportfolio' not in normalized(url): continue
        match=re.search(r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)[-_ ]*(20\d{2})',url,re.I)
        if match: dated.append(((int(match.group(2)),datetime.strptime(match.group(1)[:3],'%b').month),html.unescape(url)))
    keep=sorted({day for day,_ in dated},reverse=True)[:months]
    return sorted({url for day,url in dated if day in keep})

def invesco_links(client,months=2,now=None,equity_only=True):
    now=now or date.today();dated=[]
    for year in range(now.year,now.year-3,-1):
        classifications=('equity','hybrid','Exchange Traded Fund','Index Funds') if equity_only else ('equity','hybrid','Exchange Traded Fund','Index Funds','Fund of Funds','Fixed Income')
        for classification in classifications:
            response=client.get(INVESCO_HOLDINGS,params={'year':year,'classification':classification},headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.invescomutualfund.com/'});response.raise_for_status()
            for row in response.json():
                for month in range(1,13):
                    url=row.get(datetime(year,month,1).strftime('%b')+'Url')
                    if url: dated.append(((year,month),html.unescape(url)))
        if len({day for day,_ in dated})>=months: break
    keep=sorted({day for day,_ in dated},reverse=True)[:months]
    return sorted({url for day,url in dated if day in keep})

def quant_links(client,months=2,now=None):
    result=[];found=0
    for day in recent_months(now,months+3):
        response=client.post(QUANT_FILES,json={'id':str(day.month),'cat':'MONTHLY PORTFOLIO - FUND - WISE','tab':str(day.year)});response.raise_for_status()
        body=response.json().get('d','')
        links={urljoin(QUANT_ROOT,html.unescape(url)) for url in re.findall(r'href=["\']([^"\']+\.xlsx?(?:\?[^"\']*)?)',body,re.I)}
        if links:
            result.extend(links);found+=1
            if found>=months: break
    return sorted(set(result))

def bandhan_links(client,months=2,now=None):
    response=client.post(BANDHAN_FILES,json={'type':'FUNDING_INFORMATION_PORTFOLIO'});response.raise_for_status()
    links={file['url'] for row in response.json().get('data',[]) for item in row.get('acf_fields',{}).get('fund_files',[]) if (file:=item.get('file')) and file.get('url','').lower().endswith(('.xls','.xlsx'))}
    found=0
    for day in recent_months(now,months+2):
        page=1;monthly=set()
        while True:
            response=client.post(BANDHAN_FILES,json={'type':'SCHEME_PORTFOLIOS','data':{'subcategory':'Monthly and Half-yearly','financial_year':str(day.year),'month':day.strftime('%B'),'page':page,'posts_per_page':100}});response.raise_for_status()
            payload=response.json()
            monthly.update(file['url'] for row in payload.get('data',[]) for file in row.get('acf_fields',{}).get('disclosure_files',[]) if file.get('url','').lower().endswith(('.xls','.xlsx')))
            if page>=payload.get('max_pages',1): break
            page+=1
        if monthly: links.update(monthly);found+=1
        if found>=months: break
    return sorted(links)

def quant_scheme_name(url):
    match=re.search(r'/quant_(.+?)_\d{1,2}_[A-Z]{3}_20\d{2}\.xlsx?',unquote(url),re.I)
    return 'quant '+match.group(1).replace('_and_','_').replace('_',' ') if match else None

def equity_workbook_links(links,funds):
    if len(links)<=25: return links
    variants=set()
    for fund in funds:
        amc=normalized(fund.amc).replace('mutualfund','')
        name=base_scheme_name(fund.name)
        short=name.replace(amc,'')
        variants.update((name,short,re.sub(r'(?:fund|scheme)$','',short)))
    matched=[url for url in links if any(len(name)>=5 and name in normalized(unquote(url)) for name in variants)]
    return matched or links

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

def workbook_links(page_url,page,months=2):
    page=html.unescape(page.replace('\\/','/').replace('\\"','"'))
    candidates=re.findall(r'href=["\']([^"\']+\.xlsx?(?:\?[^"\']*)?)',page,re.I)
    candidates += [u for u in re.findall(r'["\']([^"\']+\.xlsx?(?:\?[^"\']*)?)["\']',page,re.I) if '/' in u]
    links=list(dict.fromkeys(quote(urljoin(page_url,u),safe=':/%?&=+#') for u in candidates if not re.search(r'overlap|fortnight|performance|dashboard|branches|bank[-_ ]list|pms[-_ ]fee',unquote(u).rsplit('/',1)[-1],re.I)))
    portfolio=[u for u in links if 'portfolio' in u.lower()]
    if portfolio: links=portfolio
    monthly=[u for u in links if 'monthly' in u.lower()]
    if monthly: links=monthly
    dated=[];undated=[]
    month=r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)'
    for url in links:
        name=unquote(url);day=None
        numeric=re.search(r'(?<!\d)(\d{1,2})[-_. ](\d{1,2})[-_. ](20\d{2})(?!\d)',name)
        iso=re.search(r'(?<!\d)(20\d{2})[-_. ](\d{1,2})[-_. ](\d{1,2})(?!\d)',name)
        text=re.search(r'(\d{1,2})(?:st|nd|rd|th)?[-_. ]'+month+r'[-_. ](\d{2,4})(?!\d)',name,re.I)
        compact=re.search(month+r'[-_. ]*(20\d{2}|\d{2})(?!\d)',name,re.I)
        try:
            if numeric: day=date(int(numeric[3]),int(numeric[2]),int(numeric[1]))
            elif iso: day=date(*map(int,iso.groups()))
            elif text:
                year=int(text[3]);day=date(year+2000 if year<100 else year,datetime.strptime(text[2][:3],'%b').month,int(text[1]))
            elif compact:
                year=int(compact[2]);day=date(year+2000 if year<100 else year,datetime.strptime(compact[1][:3],'%b').month,1)
        except ValueError: pass
        if day: dated.append(((day.year,day.month),url))
        else: undated.append(url)
    keep=sorted({day for day,_ in dated},reverse=True)[:months]
    return list(dict.fromkeys([u for day,u in dated if day in keep]+undated))

def sbi_links(client,now=None,months=1):
    now=now or datetime.utcnow()
    result=[]
    for offset in range(months+2):
        month=now.month-offset
        year=now.year
        while month<1: month+=12;year-=1
        response=client.post(SBI_PORTFOLIOS,headers={'Referer':SBI_PAGE},json={'FundId':0,'PSYear':str(year),'PSMonth':datetime(year,month,1).strftime('%B'),'PSFrequency':'Monthly'})
        response.raise_for_status()
        links=re.findall(r'href=["\']([^"\']+\.xlsx?(?:\?[^"\']*)?)',response.text,re.I)
        consolidated=next((html.unescape(url) for url in links if 'all-schemes' in url.lower()),None)
        if consolidated:
            result.append(consolidated)
            if len(result)>=months: return result
    raise ValueError('No SBI consolidated monthly portfolio workbook found')

def boi_links(client,months=2):
    links=[]
    for page in range((months+9)//10):
        response=client.post('https://www.boimf.in/AjaxService.asmx/GetDocuments',json={'pagno':page,'category':None,'fromDate':None,'toDate':None,'LibraryName':'InvestorCorner','folderName':'MONTHLY PORTFOLIO','CategoryValue':'no'})
        response.raise_for_status();data=json.loads(response.json()['d'])
        rows=data.get('Documents',[])
        links.extend(row['FolderUrl'] for row in rows if row.get('FolderUrl'))
        if len(rows)<10: break
    selected=workbook_links('https://www.boimf.in/',json.dumps(links),months)
    if not selected: raise ValueError('No published Bank of India monthly workbooks found')
    return selected

def bajaj_links(client,months=2):
    page=client.get('https://www.bajajamc.com/downloads?statutory-disclosures=');page.raise_for_status()
    config=re.search(r'var bajajDownloads\s*=\s*(\{.*?\});',page.text)
    section=re.search(r'Monthly Portfolio</span>.*?data-section-id="(\d+)"',page.text,re.S)
    if not config or not section: raise ValueError('Bajaj public download configuration missing')
    config=json.loads(config[1])
    def request(action,**parameters):
        response=client.post(config['ajaxUrl'],data={'action':action,'nonce':config['nonce'],'section_id':section[1],**parameters})
        response.raise_for_status();payload=response.json()
        if not payload.get('success'): raise ValueError('Bajaj public download request failed')
        return payload['data']
    dates=[]
    years=request('bajaj_get_filter_options',filter_for='years')['options']
    for year in sorted((y['value'] for y in years),reverse=True):
        options=request('bajaj_get_filter_options',filter_for='months',year=year)['options']
        for option in options:
            month=datetime.strptime(option['value'],'%B').month
            calendar_year=int(year[:4])+(month<4)
            dates.append((calendar_year,month,year,option['value']))
        if len(dates)>=months: break
    links=[]
    for _,_,year,month in sorted(dates,reverse=True)[:months]:
        body=request('bajaj_get_downloads',year=year,month=month)['html']
        links.extend(workbook_links('https://www.bajajamc.com/',body,1))
    if not links: raise ValueError('No published Bajaj monthly portfolio workbooks found')
    return list(dict.fromkeys(links))

def tata_links(client,months=1):
    response=client.get(TATA_PAGE);response.raise_for_status()
    page=html.unescape(response.text.replace('\\u0026','&').replace('\\/','/'))
    links=sorted(set(re.findall(r'https?[^" ]+?\.xlsx?(?:\?[^" ]*)?',page,re.I)))
    links=[url for url in links if re.search(r'monthly(?:%20|[-_ ])+portfolio',url,re.I)]
    dated=[]
    for url in links:
        match=re.search(r'(\d{1,2})(?:st|nd|rd|th)?(?:%20|[-_ ])+(January|February|March|April|May|June|July|August|September|October|November|December)(?:%20|[-_ ])+(20\d{2})',url,re.I)
        if match: dated.append((datetime.strptime(' '.join(match.groups()),'%d %B %Y').date(),url))
    if not dated: raise ValueError('No Tata consolidated monthly portfolio workbook found')
    keep=sorted({(day.year,day.month) for day,_ in dated},reverse=True)[:months]
    return sorted({url for day,url in dated if (day.year,day.month) in keep})

def motilal_links(client):
    response=client.get(MOTILAL_INDEX);response.raise_for_status()
    paths=[row['path'] for row in response.json().get('data',[]) if row.get('path','').startswith('/mutual-funds/')]
    def portfolio(path):
        page=client.get(MOTILAL_ROOT+path+'.plain.html');page.raise_for_status()
        url=re.search(r'portfolioUrl:</strong>\s*([^<]+\.xlsx?)',page.text,re.I)
        day=re.search(r'Date As On:</strong>\s*(\d{1,2}\s+[A-Z][a-z]+\s+20\d{2})',page.text)
        if not url or not day: return None
        parsed=datetime.strptime(day.group(1),'%d %b %Y').date()
        return (parsed,urljoin(MOTILAL_ROOT,html.unescape(url.group(1).strip()))) if parsed.day>=28 else None
    with ThreadPoolExecutor(max_workers=8) as pool: dated=[row for row in pool.map(portfolio,paths) if row]
    if not dated: raise ValueError('No Motilal Oswal month-end portfolio workbooks found')
    newest=max(day for day,_ in dated)
    return newest,sorted({url for day,url in dated if day==newest})

def mirae_links(data,months=1):
    rows=data.get('Data',[]); dated=[]
    for row in rows:
        match=re.search(r'\d+',row.get('PublishDate',''))
        if match and row.get('URL','').lower().endswith(('.xls','.xlsx')): dated.append((int(match.group()),urljoin('https://www.miraeassetmf.co.in/',row['URL'])))
    if not dated: raise ValueError('No Mirae monthly portfolio workbooks found')
    keep=sorted({datetime.fromtimestamp(day/1000).strftime('%Y-%m') for day,_ in dated},reverse=True)[:months]
    return sorted({url for day,url in dated if datetime.fromtimestamp(day/1000).strftime('%Y-%m') in keep})

def uti_links(client,months=1):
    data=client.get(UTI_DOWNLOADS).json()
    form=next(row for row in data['field_component'] if row.get('document_category_key')=='consolidate-all-portfolio-disclosure')
    years=next(row['filter_year_month'] for row in form['filters'] if row.get('filter_year_month'))
    dates=sorted(((int(row['year']),datetime.strptime(month,'%B').month,month) for row in years for month in row['months']),reverse=True)
    links=[]
    for year,_,month in dates:
        response=client.get(urljoin('https://www.utimf.com/',form['document_filter_api'].replace('{year}',str(year)).replace('{month}',month)));response.raise_for_status()
        found=[row.get('url') or row.get('doc') for row in response.json().get('rows',[]) if row.get('url') or row.get('doc')]
        if found:
            links.extend(found)
            if len(links)>=months: return links
    raise ValueError('No UTI consolidated portfolio archive found')

def icici_links(client,months=1):
    headers=lambda: {'env':'api','requestAPIId':str(uuid4()),'Origin':'https://www.icicipruamc.com','Referer':'https://www.icicipruamc.com/media-center/downloads'}
    response=client.get(f'{ICICI_API}/categories?userType=Investor',headers=headers());response.raise_for_status()
    categories=response.json()['success']['data']
    category=next(row for row in categories for item in row.get('subCategory',[]) if 'monthly portfolio' in item.get('title',{}).get('text','').lower())
    monthly=next(item for item in category['subCategory'] if 'monthly portfolio' in item.get('title',{}).get('text','').lower())
    payload={'categoryId':monthly['id'],'schemeCategory':'','userType':'Investor','fileType':'All','page':'1','size':'100','filter':[],'categoryName':category['title']['code']}
    response=client.post(f'{ICICI_API}/files',headers=headers(),json=payload);response.raise_for_status()
    files=response.json()['success']['data']['files']
    if not files: raise ValueError('No ICICI monthly portfolio archive found')
    keep=sorted({row.get('applicableMonth') or row.get('fileDate') or 0 for row in files},reverse=True)[:months]
    return sorted({ICICI_BLOB+row['url'] for row in files if (row.get('applicableMonth') or row.get('fileDate') or 0) in keep and row.get('url')})

def portfolio_tables(content):
    if not content.startswith(b'PK'): return parse_portfolio_xls(content)
    with ZipFile(BytesIO(content)) as bundle:
        if '[Content_Types].xml' in bundle.namelist(): return parse_portfolio_xlsx(content)
        parsed=[]
        for name in bundle.namelist():
            if name.lower().endswith(('.xls','.xlsx')):
                file=bundle.read(name)
                try: parsed.extend(parse_portfolio_xlsx(file) if file.startswith(b'PK') else parse_portfolio_xls(file))
                except Exception: continue
    if not parsed: raise ValueError('No portfolio table found in archive')
    return parsed

def market_cap_link(page):
    links=re.findall(r'https?[^"\\ ]*AverageMarketCapitalization[^"\\ ]*\.xlsx[^"\\ ]*',page,re.I)
    if not links: raise ValueError('AMFI market-cap spreadsheet link is missing')
    def key(link):
        match=re.search(r'(\d{1,2})(?:June|Jun|Dec)(20\d{2})',link,re.I)
        return (int(match.group(2)),int(match.group(1))) if match else (0,0)
    return max(links,key=key)

def ingest_workbooks(db,client,links,funds,caps,cap_url,fallback_day=None):
    by_name={}
    scheme_key=bandhan_scheme_key if funds and all(normalized(f.amc)=='bandhanmutualfund' for f in funds) else base_scheme_name
    for fund in funds: by_name.setdefault(scheme_key(fund.name),[]).append(fund)
    loaded=set();documents=0;unmatched=[];errors=[]
    for index,url in enumerate(links,1):
        document_loaded=set()
        try:
            headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.invescomutualfund.com/'} if 'invescomutualfund.com' in url else {}
            response=client.get(url,headers=headers);response.raise_for_status()
            portfolios=portfolio_tables(response.content);documents+=1
            digest=hashlib.sha256(response.content).hexdigest()
            raw=archive(db,'AMC-PORTFOLIO:'+url,json.dumps({'url':url,'sha256':digest,'workbook_base64':base64.b64encode(response.content).decode()},separators=(',',':')),[])
            for parsed in portfolios:
                matches=by_name.get(scheme_key(parsed['scheme_name']),[])
                if not matches and (name:=quant_scheme_name(url)): matches=by_name.get(base_scheme_name(name),[])
                if not matches: unmatched.append(parsed['scheme_name']);continue
                day=parsed['as_of'] or fallback_day
                if not day: unmatched.append(parsed['scheme_name']+' (missing date)');continue
                issues=portfolio_issues({'holdings':parsed['holdings']})
                if issues:
                    errors.append(f"{url}: {parsed['scheme_name']}: {'; '.join(issues)}; existing snapshot retained")
                    continue
                for fund in matches:
                    data=calculate_portfolio(parsed['holdings'],caps,fund.category)
                    data['derivative_exposures']=parsed.get('derivative_exposures',[])
                    data['quality_issues']=portfolio_issues(data)
                    data.update({'scheme_name':parsed['scheme_name'],'as_of':str(day),'source_url':url,'market_cap_source':cap_url,'raw_id':raw.id})
                    disclosure=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='portfolio',Disclosure.day==day))
                    if disclosure: disclosure.source=url;disclosure.data=data
                    else: db.add(Disclosure(code=fund.code,day=day,source=url,kind='portfolio',data=data))
                    document_loaded.add(fund.code)
            db.commit()  # One complete workbook is a checkpoint; later source failures preserve it.
            loaded.update(document_loaded)
        except Exception as exc:
            db.rollback();errors.append(f'{url}: {exc}')
        if index%10==0 or index==len(links): print(f'Portfolio files {index}/{len(links)}; {len(loaded)} fund records loaded; {len(errors)} source errors',flush=True)
    return loaded,documents,unmatched,errors

def sync_portfolios(db,client=None,only_amc=None,equity_only=True,months=2):
    owned=client is None
    client=client or httpx.Client(headers={'User-Agent':'MF Atlas/1.0'},timeout=30,follow_redirects=True)
    try:
        directory=client.get(DIRECTORY_PAGE);directory.raise_for_status();sources=portfolio_sources(directory.text)
        if not sources: raise ValueError('AMFI directory did not expose any AMC portfolio sources')
        if only_amc: sources=[source for source in sources if normalized(source[0])==normalized(only_amc)]
        if only_amc and not sources: raise ValueError('AMC has no portfolio source listed in the AMFI directory')
        cap_page=client.get(CAP_PAGE);cap_page.raise_for_status();cap_url=market_cap_link(cap_page.text)
        cap_file=client.get(cap_url);cap_file.raise_for_status();caps=parse_market_caps(cap_file.content)
        query=select(Fund).where(Fund.active.is_(True))
        if equity_only: query=query.where(Fund.segment=='Equity')
        funds=db.scalars(query).all();funds_by_amc={}
        for fund in funds: funds_by_amc.setdefault(normalized(fund.amc),[]).append(fund)
        loaded=set();documents=0;errors=[];unmatched=[];checked=0;discovered=0
        for amc,page_url in sources:
            amc_funds=funds_by_amc.get(normalized(amc),[])
            if not amc_funds: continue
            checked+=1
            try:
                if normalized(amc)=='canararobecomutualfund':
                    from app.canara_factsheet import sync_digital
                    source_loaded,count,source_unmatched,source_errors=sync_digital(db,client,amc_funds,caps,cap_url,cap_file.content,months)
                    loaded.update(source_loaded);documents+=count;unmatched.extend(source_unmatched);errors.extend(source_errors);discovered+=1
                    source_job=db.get(Job,'portfolio:'+normalized(amc)) or Job(name='portfolio:'+normalized(amc));source_job.last_success=datetime.utcnow();source_job.last_error='; '.join(source_errors[:3]) or None;db.add(source_job);db.commit()
                    continue
                elif normalized(amc)=='hdfcmutualfund': fallback_day=None;links=hdfc_links(amc_funds,months)
                elif normalized(amc)=='bankofindiamutualfund': fallback_day=None;links=boi_links(client,months)
                elif normalized(amc)=='bajajfinservmutualfund': fallback_day=None;links=bajaj_links(client,months)
                elif normalized(amc)=='iciciprudentialmutualfund': fallback_day=None;links=icici_links(client,months)
                elif normalized(amc)=='sbimutualfund': fallback_day=None;links=sbi_links(client,months=months)
                elif normalized(amc)=='tatamutualfund': fallback_day=None;links=tata_links(client,months)
                elif normalized(amc)=='motilaloswalmutualfund': fallback_day,links=motilal_links(client)
                elif normalized(amc)=='360onemutualfund':
                    fallback_day=None;page=client.get(ONE360_PAGE);page.raise_for_status();links=one360_links(page.text,months)
                elif normalized(amc)=='invescomutualfund': fallback_day=None;links=invesco_links(client,months,equity_only=equity_only)
                elif normalized(amc)=='quantmutualfund': fallback_day=None;links=quant_links(client,months)
                elif normalized(amc)=='bandhanmutualfund': fallback_day=None;links=bandhan_links(client,months)
                elif normalized(amc)=='jioblackrockmutualfund': fallback_day=None;links=jio_links(client,months)
                else:
                    page=client.get(page_url);page.raise_for_status()
                    if page_url.rstrip('/')==PPFAS_PAGE.rstrip('/'): fallback_day,links=latest_links(page.text)
                    elif normalized(amc)=='miraeassetmutualfund':
                        fallback_day=None
                        response=client.post(MIRAE_DOWNLOADS,json={'request':{'modulename':'portfolio_tab1','pgno':1,'pgsize':500}});response.raise_for_status();links=mirae_links(response.json(),months)
                    elif normalized(amc)=='utimutualfund': fallback_day=None;links=uti_links(client,months)
                    else: fallback_day=None;links=workbook_links(page_url,page.text,months)
                if not links: raise ValueError('No directly linked XLSX portfolio found')
                if equity_only and normalized(amc)!='invescomutualfund': links=equity_workbook_links(links,amc_funds)
                discovered+=1
                source_loaded,count,source_unmatched,source_errors=ingest_workbooks(db,client,links,amc_funds,caps,cap_url,fallback_day)
                if not source_loaded: source_errors.append('No active fund matched the published portfolio tables; source or name mapping needs review')
                loaded.update(source_loaded);documents+=count;unmatched.extend(source_unmatched);errors.extend(source_errors);db.commit()
                source_job=db.get(Job,'portfolio:'+normalized(amc)) or Job(name='portfolio:'+normalized(amc))
                if source_loaded: source_job.last_success=datetime.utcnow()
                source_job.last_error='; '.join(source_errors[:3]) or None;db.add(source_job);db.commit()
            except Exception as exc:
                db.rollback();errors.append(f'{amc}: {exc}')
                source_job=db.get(Job,'portfolio:'+normalized(amc)) or Job(name='portfolio:'+normalized(amc));source_job.last_error=str(exc);db.add(source_job);db.commit()
        name='portfolios:'+normalized(only_amc) if only_amc else 'portfolios'
        job=db.get(Job,name) or Job(name=name)
        if loaded: job.last_success=datetime.utcnow()
        job.last_error='; '.join(errors[:5]) or None;db.add(job);db.commit()
        return {'scope':'equity' if equity_only else 'all','months':months,'sources_checked':checked,'sources_discovered':discovered,'documents':documents,'funds_loaded':len(loaded),'unmatched':len(set(unmatched)),'errors':len(errors),'market_caps':len(caps)}
    except Exception as exc:
        db.rollback();name='portfolios:'+normalized(only_amc) if only_amc else 'portfolios';job=db.get(Job,name) or Job(name=name);job.last_error=str(exc);db.add(job);db.commit();raise
    finally:
        if owned: client.close()

def main():
    from app.sync_jobs import main as sync_main
    sync_main(['portfolios'])
if __name__=='__main__': main()
