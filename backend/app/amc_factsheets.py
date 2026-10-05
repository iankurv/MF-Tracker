"""Official dated factsheets; reported metrics remain separate from calculated metrics."""
import base64,hashlib,html,json,logging,re
from datetime import datetime
from io import BytesIO
from urllib.parse import urljoin
import pdfplumber
from sqlalchemy import select
from app.active_equity import normalized
from app.ingestion import archive
from app.models import Fund,Disclosure
from app.portfolio_engine import base_scheme_name
from app.portfolio_sync import QUANT_ROOT,ONE360_PAGE,jio_documents


def jio_metadata(text,right,quantitative):
    data={}
    day=re.search(r'Data as on (\d{1,2})(?:st|nd|rd|th)? ([A-Za-z]+),? (20\d{2})',text)
    if day: data['as_of']=str(datetime.strptime(' '.join(day.groups()),'%d %B %Y').date())
    aum=re.search(r'₹\s*([\d,.]+)\s*Cr\s+₹\s*([\d,.]+)\s*Cr',text)
    if aum: data.update(aum_inr=float(aum[1].replace(',',''))*10_000_000,average_aum_inr=float(aum[2].replace(',',''))*10_000_000)
    benchmark=re.search(r'Benchmark\s*\n(.*?)(?=\nExit Load|\nFor fund TER|$)',right,re.S)
    if benchmark: data['official_benchmark']=' '.join(benchmark[1].split())
    costs=re.search(r'Base Expense Ratio(.*?)(?=NAV per Unit)',text,re.S)
    if costs:
        plans={p:float(v)/100 for p,v in re.findall(r'(Regular|Direct) Plan\s*-\s*([\d.]+)%',costs[1])}
        if plans: data['ber_by_plan']=plans
        elif m:=re.search(r'([\d.]+)%',costs[1]): data['ber']=float(m[1])/100
    managers=re.findall(r'(?:Mr\.|Ms\.)\s+[A-Za-z .]+?(?=\s+Mr\.|\s+Ms\.|\n)',text)
    if managers: data['fund_managers']=list(dict.fromkeys(managers))
    for label,key in [('Macaulay','macaulay_duration'),('Modified','modified_duration'),('Average','average_maturity'),('YTM','ytm'),('Portfolio','reported_portfolio_turnover'),('Tracking','reported_tracking_error')]:
        block=quantitative.get(label,'')
        if label=='Tracking' and (plans:=re.findall(r'(Direct|Regular) Plan\s*:\s*([\d.]+)%',block)):
            data['reported_tracking_error_by_plan']={p:float(v)/100 for p,v in plans};continue
        value=re.search(r'\n\s*([\d.]+)\s*(Days?|Years?|%)',block,re.I)
        if value: data[key]={'value':float(value[1]),'unit':value[2].lower()} if value[2]!='%' else float(value[1])/100
    if 'not computed owing to the short time frame' in text: data['source_limitations']=['AMC has not published full risk statistics because the scheme has a short history.']
    return data


def jio_page(page,text):
    words=page.extract_words()
    start=next((w['top'] for w in words if w['text']=='QUANTITATIVE'),None)
    end=next((w['top'] for w in words if w['text']=='SCHEME'),None)
    quantitative={}
    if start is not None and end is not None:
        anchors=[w for w in words if start<w['top']<end and w['text'] in ('Macaulay','Modified','Average','YTM','Portfolio','Tracking')]
        for word in anchors:
            right=min([w['x0']-2 for w in anchors if w['x0']>word['x0'] and abs(w['top']-word['top'])<3]+[page.width-35])
            quantitative[word['text']]=page.crop((word['x0']-1,word['top']-1,right,min(word['top']+60,end))).extract_text() or ''
    benchmark=next((w for w in words if w['text']=='Benchmark'),None)
    right=page.crop((benchmark['x0']-1,benchmark['top']-1,page.width-35,min(benchmark['top']+70,page.height-35))).extract_text() or '' if benchmark else ''
    return jio_metadata(text,right,quantitative)


def reported_metrics(text):
    data={}
    for label,key,scale in [('Standard Deviation','standard_deviation',100),('Std. Dev','standard_deviation',100),('Beta \\(NAV Based\\)','beta',1),('Portfolio Beta','portfolio_beta',1),('Sharpe Ratio','sharpe',1)]:
        match=re.search(label+r'(?:\s*\(%\))?\s+(-?[\d.]+)',text)
        if match: data[key]=float(match.group(1))/scale
    return data


def quant_metadata(left,full):
    data={}
    benchmark=re.search(r'Benchmark Name:\s*(.*?)(?=\nNAV\s*\()',left,re.S)
    if benchmark: data['official_benchmark']=' '.join(benchmark.group(1).split())
    day=re.search(r'NAV\s*\((\d{1,2} [A-Za-z]+ 20\d{2})\)',left)
    if day: data['as_of']=str(datetime.strptime(day.group(1),'%d %B %Y').date())
    for label,key in [('AUM','aum_inr'),('AAUM','average_aum_inr')]:
        match=re.search(r'\b'+label+r'\s*\([^)]*\):\s*Rs\.\s*([\d,.]+)\s*Cr',left)
        if match: data[key]=float(match.group(1).replace(',',''))*10_000_000
    navs={p:float(v.replace(',','')) for p,v in re.findall(r'(Direct|Regular) Growth\s+([\d,.]+)',left)}
    if navs: data['growth_nav_by_plan']=navs
    costs={p:float(v)/100 for p,v in re.findall(r'(Direct|Regular) Plan \(%\):\s*([\d.]+)',left)}
    if costs: data['reported_expense_ratio_by_plan']=costs
    managers=re.findall(r'Name of Fund Manager:\s*(.+)',left)
    if managers: data['fund_managers']=managers
    for label,key,scale in [('Equity Turnover','reported_equity_turnover',1),('Gross Exposure Turnover','reported_gross_turnover',1),('Yield to Maturity','ytm',100)]:
        match=re.search(label+r'(?:\s*\(%\))?\s*:?\s*([\d.]+)',full)
        if match: data[key]=float(match.group(1))/scale
    for label,key in [('Average Maturity','average_maturity'),('Macaulay Duration','macaulay_duration'),('Modified Duration','modified_duration')]:
        match=re.search(label+r'\s*\((days?|years?)\)\s*([\d.]+)',full,re.I)
        if match: data[key]={'value':float(match.group(2)),'unit':match.group(1).lower()}
    metrics=reported_metrics(full)
    if metrics: data['amc_reported_metrics']=metrics
    return data


def one360_metadata(left):
    data={}
    match=re.search(r'Benchmark Index\s*(.*?)(?=\nPlans Offered)',left,re.S)
    if match: data['official_benchmark']=' '.join(re.sub(r'(?m)^\s*:\s*','',match.group(1)).split())
    day=re.search(r'NAV as on ([A-Za-z]+ \d{1,2}, 20\d{2})',left)
    if day: data['as_of']=str(datetime.strptime(day.group(1),'%B %d, %Y').date())
    for label,key in [('Net AUM','aum_inr'),('Monthly Average AUM','average_aum_inr')]:
        match=re.search(label+r'\s*:\s*`\s*([\d,.]+)\s*crore',left,re.I)
        if match: data[key]=float(match.group(1).replace(',',''))*10_000_000
    navs={p:float(v.replace(',','')) for p,v in re.findall(r'(Regular|Direct)(?:\s+Plan|\s*-)\s*Growth\s*:\s*`\s*([\d,.]+)',left)}
    if navs: data['growth_nav_by_plan']=navs
    if 'Base Expense Ratio' in left:
        costs={p:float(v)/100 for p,v in re.findall(r'(Regular|Direct) Plan\s*:\s*([\d.]+)%',left)}
        if costs: data['ber_by_plan']=costs
    match=re.search(r'Portfolio Turnover\s*(?:Ratio)?\s*:\s*([\d.]+)\s*times',left)
    if match: data['reported_portfolio_turnover']=float(match.group(1))
    match=re.search(r'Annualised Portfolio\s*(?:YTM)?\s*:\s*([\d.]+)%',left)
    if match: data['ytm']=float(match.group(1))/100
    for label,key in [('Macaulay Duration','macaulay_duration'),('Residual Maturity','average_maturity')]:
        match=re.search(label+r'\s*:\s*([\d.]+)\s*(days?|years?)',left,re.I)
        if match: data[key]={'value':float(match.group(1)),'unit':match.group(2).lower()}
    metrics=reported_metrics(left)
    if metrics: data['amc_reported_metrics']=metrics
    managers=re.findall(r'(?:Fund Manager|Co- Fund Manager)\s+(Mr\..+)',left)
    if managers: data['fund_managers']=managers
    return data


def parse_factsheet(content,amc):
    logging.getLogger('pdfminer').setLevel(logging.ERROR)
    records={};quant=normalized(amc)=='quantmutualfund';jio=normalized(amc)=='jioblackrockmutualfund'
    with pdfplumber.open(BytesIO(content)) as pdf:
        for number,page in enumerate(pdf.pages,1):
            if jio: page=page.dedupe_chars()  # Some official pages overprint every footer glyph twice.
            full=page.extract_text() or '';lines=full.splitlines()
            if not lines: continue
            name=lines[0]
            if jio:
                if not re.fullmatch(r'JioBlackRock .+(?:Fund|ETF)',name) or not any(line.startswith('Category:') for line in lines[:3]): continue
                data=jio_page(page,full)
                records[base_scheme_name(name)]={'name':name,'source_pages':[number],**data}
                continue
            if not re.fullmatch(r'quant .+Fund|360 ONE .+(?:FUND|ETF)',name,re.I): continue
            key=base_scheme_name(name)
            # ponytail: verified left-column layouts; require dated NAV, benchmark and positive AUM.
            left=page.crop((0,75 if quant else 90,195 if quant else 161,page.height-30)).extract_text() or ''
            data=quant_metadata(left,full) if quant else one360_metadata(left)
            if not data: continue
            record=records.setdefault(key,{'name':name,'source_pages':[]})
            record['source_pages'].append(number)
            if data.get('amc_reported_metrics'): data['amc_reported_metrics']={**record.get('amc_reported_metrics',{}),**data['amc_reported_metrics']}
            record.update(data)
    result=[r for r in records.values() if r.get('as_of') and r.get('official_benchmark') and r.get('aum_inr',0)>0]
    if not result: raise ValueError('Factsheet layout not recognized; no records changed')
    if any(datetime.fromisoformat(r['as_of']).date()>datetime.utcnow().date() for r in result): raise ValueError('Factsheet reports a future NAV date')
    return result


def latest_document(page,amc):
    quant=normalized(amc)=='quantmutualfund'
    if quant:
        urls=[urljoin(QUANT_ROOT,html.unescape(u)) for u in re.findall(r'href=["\']([^"\']+\.pdf)',page,re.I) if '/factsheet/' in u.lower()]
    else:
        pairs=re.findall(r'fileName\\?":\\?"([^"]+).*?fileUrl\\?":\\?"([^"]+)',page,re.I)
        urls=[html.unescape(u.rstrip('\\')) for name,u in pairs if name.rstrip('\\').startswith('Fund Factsheet')]
    dated=[]
    for url in urls:
        match=re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)[-_ ]*(20\d{2})',url,re.I)
        if match: dated.append((datetime.strptime(' '.join(match.groups()),'%B %Y'),url))
    if not dated: raise ValueError('No official dated factsheet link found')
    return max(dated)[1]


def sync_factsheet(db,client,amc):
    if normalized(amc)=='jioblackrockmutualfund':
        url=None
        for rows in jio_documents(client,'factsheet',months=4):
            matches=[r for r in rows if r.get('title','').startswith('JioBlackRock Mutual Fund') and (r.get('file') or {}).get('ext')=='.pdf']
            if matches: url=matches[0]['file']['url'];break
        if not url or not url.startswith('https://'): raise ValueError('No recent official Jio factsheet PDF found')
    else:
        page_url=QUANT_ROOT+'/downloads/Factsheet' if normalized(amc)=='quantmutualfund' else ONE360_PAGE
        page=client.get(page_url);page.raise_for_status();url=latest_document(page.text,amc)
    response=client.get(url);response.raise_for_status()
    if not response.content.startswith(b'%PDF'): raise ValueError('Factsheet source did not return PDF')
    records=parse_factsheet(response.content,amc)
    raw=archive(db,'AMC-FACTSHEET:'+url,json.dumps({'url':url,'sha256':hashlib.sha256(response.content).hexdigest(),'pdf_base64':base64.b64encode(response.content).decode()}),[])
    funds=[f for f in db.scalars(select(Fund)) if normalized(f.amc)==normalized(amc)]
    loaded=set();unmatched=[]
    for record in records:
        matches=[f for f in funds if base_scheme_name(f.name)==base_scheme_name(record['name'])]
        if not matches: unmatched.append(record['name']);continue
        day=datetime.fromisoformat(record['as_of']).date()
        for fund in matches:
            data={**record,'source_url':url,'raw_id':raw.id}
            d=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='factsheet',Disclosure.day==day))
            if d: d.source=url;d.data=data
            else: db.add(Disclosure(code=fund.code,kind='factsheet',source=url,day=day,data=data))
            loaded.add(fund.code)
    db.commit()
    return {'funds':len(loaded),'source':url,'as_of':max(r['as_of'] for r in records),'unmatched':sorted(set(unmatched))}
