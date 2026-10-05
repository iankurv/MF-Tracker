"""Dated scheme metadata from Bandhan's publicly published factsheets."""
import base64,hashlib,json,logging,re
from datetime import datetime
from io import BytesIO
import pdfplumber
from sqlalchemy import select
from app.active_equity import normalized
from app.ingestion import archive
from app.models import Fund,Disclosure
from app.portfolio_engine import bandhan_scheme_key as scheme_key
from app.portfolio_sync import BANDHAN_FILES


def metadata(left,right):
    data={}
    match=re.search(r'\nAllotment\s*\n(.*?)(?=\nNAV as on)',left,re.S)
    if not match or 'Benchmark:' not in match.group(1):
        match=re.search(r'Benchmark:\s*(.*?)(?=\nNAV as on)',left,re.S)
    if match: data['official_benchmark']=' '.join(match.group(1).replace('Benchmark:','').split())
    for label,key in [('AUM','aum_inr'),('AAUM','average_aum_inr')]:
        match=re.search(r'\b'+label+r'\s*as on[^₹]*₹\s*([\d,.]+)\s*Crores',left,re.I)
        if match: data[key]=float(match.group(1).replace(',',''))*10_000_000
    data['growth_nav_by_plan']={plan:float(value.replace(',','')) for plan,value in re.findall(r'(Regular|Direct) Plan\s*-\s*Growth Option\s*₹\s*([\d,.]+)',left)}
    data['ber_by_plan']={plan:float(value)/100 for plan,value in re.findall(r'(Regular|Direct) Plan:\s*BER\s*([\d.]+)%',left)}
    for label,key in [('Average Maturity','average_maturity'),('Macaulay Duration','macaulay_duration'),('Modified Duration','modified_duration')]:
        match=re.search(label+r'\s*\((days?|years?)\):\s*([\d.]+)',right,re.I)
        if match: data[key]={'value':float(match.group(2)),'unit':match.group(1).lower()}
    for label,key,scale in [('Equity Turnover','reported_equity_turnover',1),('Gross Exposure Turnover','reported_gross_turnover',1),('Yield to Maturity','ytm',100)]:
        match=re.search(label+r'(?:\s*\(%\))?\s*([\d.]+)',right)
        if match: data[key]=float(match.group(1))/scale
    manager=re.search(r'Name of Fund Managers\s*\n(.*?)(?=\nTotal Experience)',left,re.S)
    if manager: data['fund_managers']=[line.strip('• ').strip() for line in manager.group(1).splitlines() if line.strip('• ').strip()]
    reported={}
    for label,key,scale in [('Standard Deviation','standard_deviation',100),('Beta','beta',1),('Sharpe Ratio','sharpe',1)]:
        match=re.search(label+r'(?:\s*\(%\))?\s*([-\d.]+)',left)
        if match: reported[key]=float(match.group(1))/scale
    data['amc_reported_metrics']=reported  # Retain source methodology; do not replace our calculated metrics.
    return data


def parse_factsheet(content):
    logging.getLogger('pdfminer').setLevel(logging.ERROR)
    records=[]
    with pdfplumber.open(BytesIO(content)) as pdf:
        cover=pdf.pages[0].extract_text() or ''
        match=re.search(r'(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+),?\s+(20\d{2})',cover)
        if not match: raise ValueError('Factsheet reporting date missing')
        day=datetime.strptime(' '.join(match.groups()),'%d %B %Y').date()
        for number,page in enumerate(pdf.pages,1):
            title=(page.crop((0,0,page.width,55)).extract_text() or '').splitlines()
            if not title or not title[0].startswith('Bandhan '): continue
            name=re.sub(r'(?:[£§¥¢ß^@$]|&&&?)+$','',title[0]).strip()
            # ponytail: published three-column template; require dated NAV and AUM before importing.
            left=page.crop((0,100,195,min(780,page.height))).extract_text() or ''
            if 'NAV as on' not in left or 'Fund Details' not in left: continue
            right=page.crop((400,420,590,min(780,page.height))).extract_text() or ''
            data=metadata(left,right)
            if not data.get('official_benchmark') or not data.get('aum_inr',0)>0: continue
            records.append({'name':name,'as_of':str(day),'source_page':number,**data})
    if not records: raise ValueError('Factsheet layout not recognized; no records changed')
    return records


def sync_factsheet(db,client,amc):
    documents={}
    page=1
    while True:
        response=client.post(BANDHAN_FILES,json={'type':'FACTSHEET_V2','data':{'subcategory':'','page':page,'posts_per_page':100}});response.raise_for_status()
        payload=response.json()
        for row in payload.get('data',[]):
            for file in row.get('acf_fields',{}).get('disclosure_files',[]):
                filename=file.get('filename','')
                match=re.search(r'bandhan-(passive-)?factsheet-([a-z]+)-(20\d{2})\.pdf$',filename,re.I)
                if not match: continue
                try: month=datetime.strptime(match.group(2)[:3]+' '+match.group(3),'%b %Y').date()
                except ValueError: continue
                key='passive' if match.group(1) else 'all'
                if key not in documents or month>documents[key][0]: documents[key]=(month,file['url'])
        if page>=payload.get('max_pages',1): break
        page+=1
    if 'all' not in documents: raise ValueError('No published all-scheme factsheet link found')
    funds=[f for f in db.scalars(select(Fund)) if normalized(f.amc)==normalized(amc)]
    loaded=set();unmatched=[]
    # The all-scheme PDF includes passive funds; a separate passive PDF is unnecessary.
    url=documents['all'][1]
    response=client.get(url);response.raise_for_status()
    if not response.content.startswith(b'%PDF'): raise ValueError('Source did not return a PDF')
    records=parse_factsheet(response.content)
    raw=archive(db,'AMC-FACTSHEET:'+url,json.dumps({'url':url,'sha256':hashlib.sha256(response.content).hexdigest(),'pdf_base64':base64.b64encode(response.content).decode()}),[])
    for record in records:
        matches=[f for f in funds if scheme_key(f.name)==scheme_key(record['name'])]
        if not matches: unmatched.append(record['name']);continue
        day=datetime.fromisoformat(record['as_of']).date()
        for fund in matches:
            data={**record,'raw_id':raw.id,'source_url':url}
            disclosure=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='factsheet',Disclosure.day==day))
            if disclosure: disclosure.source=url;disclosure.data=data
            else: db.add(Disclosure(code=fund.code,kind='factsheet',day=day,source=url,data=data))
            loaded.add(fund.code)
    db.commit()
    return {'funds':len(loaded),'as_of':records[0]['as_of'],'source':url,'unmatched':sorted(set(unmatched))}
