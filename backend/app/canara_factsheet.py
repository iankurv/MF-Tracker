"""Full, dated equity portfolios from Canara Robeco's public digital factsheets."""
import hashlib, html, json, re
from datetime import datetime
from html.parser import HTMLParser
from io import BytesIO
from urllib.parse import quote, urljoin
from openpyxl import load_workbook
from sqlalchemy import select
from app.active_equity import normalized
from app.ingestion import archive
from app.models import Disclosure
from app.portfolio_engine import base_scheme_name, calculate_portfolio, portfolio_issues

ROOT='https://digitalassets.canararobeco.com/digital-factsheet/'

class Tables(HTMLParser):
    def __init__(self):
        super().__init__();self.rows=[];self.row=None;self.cell=None;self.bold=False;self.text=[]
    def handle_starttag(self,tag,attrs):
        if tag=='tr': self.row=[]
        if tag in ('td','th'): self.cell='';self.bold=False
        if tag in ('strong','b') and self.cell is not None: self.bold=True
    def handle_data(self,data):
        self.text.append(data.strip())
        if self.cell is not None: self.cell+=data+' '
    def handle_endtag(self,tag):
        if tag in ('td','th') and self.cell is not None:
            if self.row is not None: self.row.append((' '.join(self.cell.split()),self.bold))
            self.cell=None
        if tag=='tr' and self.row is not None: self.rows.append(self.row);self.row=None

def security_name(name):
    return normalized(re.sub(r'\bltd\.?\b','limited',name,flags=re.I))

def security_names(content):
    result={}
    workbook=load_workbook(BytesIO(content),read_only=True,data_only=True)
    for sheet in workbook:
        rows=sheet.iter_rows(values_only=True)
        for row in rows:
            labels=[str(v or '').lower() for v in row]
            if 'isin' in labels and 'company name' in labels: break
        else: continue
        name_col=labels.index('company name');isin_col=labels.index('isin')
        for row in rows:
            if max(name_col,isin_col)>=len(row): continue
            isin=str(row[isin_col] or '')
            if re.fullmatch(r'IN[A-Z0-9]{10}',isin): result.setdefault(security_name(str(row[name_col])),set()).add(isin)
    return {name:next(iter(isins)) for name,isins in result.items() if len(isins)==1}

def parse_page(page,names=None):
    parser=Tables();parser.feed(page);text='\n'.join(t for t in parser.text if t)
    date_match=re.search(r'\(as on ([A-Za-z]+ \d{1,2}, 20\d{2})\)',text,re.I)
    if not date_match: raise ValueError('Digital factsheet date missing')
    day=datetime.strptime(date_match[1],'%B %d, %Y').date()
    if day>datetime.utcnow().date(): raise ValueError('Digital factsheet date is in the future')
    text=text[text.index(date_match[0]):];data={'as_of':str(day)}
    # The scheme heading immediately precedes the dated body, after the navigation.
    headings=re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>',page,re.I|re.S)
    titles=[re.sub('<[^>]+>','',h).strip() for h in headings if 'CANARA ROBECO' in h.upper()]
    if not titles: raise ValueError('Scheme heading missing')
    name=re.sub(r'[*^&#]+$','',titles[0]).strip()
    for row in parser.rows:
        cells=[c[0] for c in row]
        if len(cells)<2: continue
        label=cells[0];value=' '.join(cells[1:])
        if label=='BENCHMARK': data['official_benchmark']=value
        if label=='FUND MANAGER': data['fund_managers']=[value]
        if 'Assets Under Management' in label:
            number=re.search(r'([\d,]+\.\d+)\s*Crores?',value,re.I)
            if number: data['average_aum_inr' if 'AAUM' in label else 'aum_inr']=float(number[1].replace(',',''))*10_000_000
        if 'BASE EXPENSE RATIO' in label:
            data['ber_by_plan']={p:float(v)/100 for p,v in re.findall(r'(Regular|Direct) Plan\s*:\s*([\d.]+)%',value)}
        for label_name,key,scale in [('Standard Deviation','standard_deviation',100),('Portfolio Beta','portfolio_beta',1),('Sharpe Ratio','sharpe',1),('Information Ratio','information_ratio',1)]:
            if label==label_name and re.fullmatch(r'-?[\d.]+',value): data.setdefault('amc_reported_metrics',{})[key]=float(value)/scale
        if label=='Portfolio Turnover Ratio' and (m:=re.match(r'([\d.]+)\s*times',value)): data['reported_portfolio_turnover']=float(m[1])
    holdings=[];sector='Unclassified';started=False
    for row in parser.rows:
        if any('Name of the Instruments/Issuer' in c[0] for c in row): started=True;continue
        if not started or len(row)!=4: continue
        label,bold=row[1];cap=row[2][0];weight=row[3][0]
        if re.match(r'Grand Total',label,re.I): break
        if not re.fullmatch(r'-?[\d.]+%',weight): continue
        if bold and not re.fullmatch(r'Net Current Assets',label,re.I):
            sector='Cash' if re.search(r'Money Market|Cash',label,re.I) else label
            continue
        if not label: continue
        holding={'name':label,'isin':(names or {}).get(security_name(label)),'sector':'Cash' if label=='Net Current Assets' else sector,'weight':float(weight[:-1])/100}
        if cap in ('L','M','S'): holding['reported_market_cap']={'L':'Large Cap','M':'Mid Cap','S':'Small Cap'}[cap]
        holdings.append(holding)
    if not holdings: raise ValueError('Full portfolio table missing')
    return {'scheme_name':name,'as_of':day,'holdings':holdings,'factsheet':data}

def sync_digital(db,client,funds,caps,cap_url,cap_content,months=2):
    from app.portfolio_sync import recent_months
    names=security_names(cap_content);by_name={}
    for fund in funds:
        if fund.segment=='Equity': by_name.setdefault(base_scheme_name(fund.name),[]).append(fund)
    loaded=set();documents=0;errors=[];unmatched=[];found=0
    for month in recent_months(count=months+2):
        index_url=ROOT+month.strftime('%Y/%B').lower()+'/index.html'
        index=client.get(index_url)
        if index.status_code==404: continue
        index.raise_for_status()
        anchors=re.findall(r'<a[^>]+href=["\'](Scheme/[^"\']+\.html)["\'][^>]*>(.*?)</a>',index.text,re.I|re.S)
        links=list(dict.fromkeys(link for link,title in anchors if base_scheme_name(re.sub('<[^>]+>','',html.unescape(title))) in by_name))
        if not links: continue
        found+=1
        for link in links:
            url=quote(urljoin(index_url,link),safe=':/%')
            try:
                response=client.get(url);response.raise_for_status();parsed=parse_page(response.text,names)
                matches=by_name.get(base_scheme_name(parsed['scheme_name']),[])
                if not matches: unmatched.append(parsed['scheme_name']);continue
                raw=archive(db,'AMC-DIGITAL-FACTSHEET:'+url,json.dumps({'url':url,'sha256':hashlib.sha256(response.content).hexdigest(),'html':response.text}),[])
                documents+=1
                for fund in matches:
                    data=calculate_portfolio(parsed['holdings'],caps,fund.category)
                    data.update({'scheme_name':parsed['scheme_name'],'as_of':str(parsed['as_of']),'source_url':url,'raw_id':raw.id,'market_cap_source':url,'security_identity_source':cap_url,'quality_issues':portfolio_issues(data),'identity_limitations':'ISIN assigned only for unambiguous exact AMFI company-name matches; other positions use source names.'})
                    for kind,values in [('portfolio',data),('factsheet',{**parsed['factsheet'],'scheme_name':parsed['scheme_name'],'source_url':url,'raw_id':raw.id})]:
                        d=db.scalar(select(Disclosure).where(Disclosure.code==fund.code,Disclosure.kind==kind,Disclosure.day==parsed['as_of']))
                        if d: d.source=url;d.data=values
                        else: db.add(Disclosure(code=fund.code,kind=kind,day=parsed['as_of'],source=url,data=values))
                    loaded.add(fund.code)
                db.commit()
            except Exception as exc: db.rollback();errors.append(f'{url}: {exc}')
        if found>=months: break
    if not documents: raise ValueError('No matching published full equity portfolios found')
    return loaded,documents,unmatched,errors
