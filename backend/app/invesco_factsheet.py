"""Retain dated metadata from Invesco's published factsheet, without guessing benchmarks."""
import base64, hashlib, html, json, logging, re
from datetime import datetime
from io import BytesIO
from urllib.parse import urljoin
import pdfplumber
from sqlalchemy import select
from app.ingestion import archive
from app.models import Disclosure, Fund, Nav
from app.portfolio_engine import base_scheme_name
from app.active_equity import normalized

PAGE='https://www.invescomutualfund.com/literature-forms/factsheets'
HEADERS={'User-Agent':'Mozilla/5.0','Referer':'https://www.invescomutualfund.com/'}
LEGACY_NAMES={
    'Invesco India Low Duration Fund':'Invesco India Ultra Short to Short Term Fund',
    'Invesco India Short Duration Fund':'Invesco India Short Term Fund',
    'Invesco India Ultra Short Duration Fund':'Invesco India Ultra Short Term Fund',
    'Invesco India Medium Duration Fund':'Invesco India Medium Term Fund',
    'Invesco India Banking and PSU Fund':'Invesco India Banking and PSU Debt Fund',
}


def metadata(text):
    result={}
    benchmark=re.search(r'Benchmark Index\s*\n(.+?)(?=\nAAuM|\nAuM|\nFund Manager)',text,re.S)
    if benchmark: result['official_benchmark']=' '.join(benchmark.group(1).split())
    for label,key in [('AAuM','average_aum_inr'),('AuM','aum_inr')]:
        match=re.search(r'\b'+label+r'\b[^₹]*₹\s*([\d,.]+)\s*crores',text,re.I)
        if match: result[key]=float(match.group(1).replace(',',''))*10_000_000
    ytm=re.search(r'\bYTM\d*\s+([\d.]+)%',text)
    if ytm: result['ytm']=float(ytm.group(1))/100
    for label,key in [('Average Maturity','average_maturity'),('Macaulay Duration','macaulay_duration'),('Modified Duration','modified_duration')]:
        match=re.search(label+r'\s+([\d.]+)\s*(days?|years?)',text,re.I)
        if match: result[key]={'value':float(match.group(1)),'unit':match.group(2).lower()}
    return result


def parse_factsheet(content):
    logging.getLogger('pdfminer').setLevel(logging.ERROR)
    records=[]
    with pdfplumber.open(BytesIO(content)) as pdf:
        for number,page in enumerate(pdf.pages,1):
            titles=page.search(re.compile(r'^Invesco India .+Fund$',re.M))
            for index,title in enumerate(titles):
                bottom=titles[index+1]['top'] if index+1<len(titles) else min(825,page.height)
                if title['bottom']+90>=bottom: continue
                # ponytail: published Key Facts columns; fail closed if the template changes.
                text=page.crop((15,title['bottom']+90,190,bottom)).extract_text() or ''
                if 'Benchmark Index' not in text or 'AAuM' not in text: continue
                data=metadata(text)
                if len(titles)>1:
                    side=metadata(page.crop((320,title['bottom']+90,450,bottom)).extract_text() or '')
                    data.update({key:value for key,value in side.items() if key in ('ytm','average_maturity','macaulay_duration','modified_duration')})
                if data.get('official_benchmark') and data.get('aum_inr',0)>0:
                    records.append({'name':title['text'],'source_page':number,**data})
                    records[-1]['growth_navs']=[float(value.replace(',','')) for value in re.findall(r'\bGrowth\s+([\d,]+\.\d+)',text)]
    if not records: raise ValueError('Factsheet template not recognized; no records changed')
    return records


def sync_factsheet(db,client,amc):
    response=client.get(PAGE,headers=HEADERS);response.raise_for_status()
    links={urljoin(PAGE,html.unescape(link)) for link in re.findall(r'href=["\']([^"\']+\.pdf(?:\?[^"\']*)?)["\']',response.text,re.I)}
    links.update(html.unescape(link) for link in re.findall(r'https://www\.invescomutualfund\.com/[^"\\\s<>]+\.pdf',response.text,re.I))
    dated=[]
    for link in links:
        match=re.search(r'factsheet-([a-z]+)-(20\d{2})\.pdf',link,re.I)
        if match:
            try: dated.append((datetime.strptime(' '.join(match.groups()),'%B %Y'),link))
            except ValueError: continue
    if not dated: raise ValueError('No published dated factsheet link found')
    month,url=max(dated)
    import calendar
    day=month.date().replace(day=calendar.monthrange(month.year,month.month)[1])
    response=client.get(url,headers=HEADERS);response.raise_for_status()
    if not response.content.startswith(b'%PDF'): raise ValueError('Factsheet source did not return PDF')
    records=parse_factsheet(response.content)
    raw=archive(db,'AMC-FACTSHEET:'+url,json.dumps({'url':url,'sha256':hashlib.sha256(response.content).hexdigest(),'pdf_base64':base64.b64encode(response.content).decode()}),[])
    funds=[f for f in db.scalars(select(Fund)) if normalized(f.amc)==normalized(amc)]
    loaded=set();unmatched=[]
    for record in records:
        matches=[f for f in funds if base_scheme_name(f.name)==base_scheme_name(record['name'])]
        if not matches and record['name'] in LEGACY_NAMES:
            # Verify the legacy identity against same-date published Growth NAVs, not name similarity.
            for fund in funds:
                if base_scheme_name(fund.name)!=base_scheme_name(LEGACY_NAMES[record['name']]): continue
                nav=db.scalar(select(Nav.value).where(Nav.code==fund.code,Nav.day==day))
                if nav is not None and any(abs(nav-value)<.00015 for value in record['growth_navs']): matches.append(fund)
        if not matches: unmatched.append(record['name']);continue
        for fund in matches:
            data={**record,'as_of':str(day),'raw_id':raw.id,'source_url':url}
            disclosure=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind=='factsheet',Disclosure.day==day))
            if disclosure: disclosure.source=url;disclosure.data=data
            else: db.add(Disclosure(code=fund.code,kind='factsheet',day=day,source=url,data=data))
            loaded.add(fund.code)
    db.commit()
    return {'funds':len(loaded),'as_of':str(day),'source':url,'unmatched':sorted(set(unmatched))}
