import re
from datetime import date, datetime
from io import BytesIO
from openpyxl import load_workbook
import xlrd


def clean(value):
    return re.sub(r'\s+', ' ', str(value or '')).strip()


def base_scheme_name(value):
    text=clean(value)
    text=re.sub(r'\s*\([^)]*(?:segregated portfolio|open[- ]ended|scheme)[^)]*\)\s*$', '', text, flags=re.I)
    text=re.sub(r'\s*[-–]\s*(Direct|Regular)(?:\s+Plan)?\b.*$', '', text, flags=re.I)
    text=re.sub(r'\s*[-–]\s*(Growth|IDCW|Dividend)\b.*$', '', text, flags=re.I)
    result=re.sub(r'[^a-z0-9]', '', text.lower().replace('elss tax saver','tax saver'))
    return result.replace('fundoffund','fof')


def _day(values):
    text=' '.join(clean(value) for value in values)
    match=re.search(r'(?:as\s+on\s+)?([A-Z][a-z]+)\s+(\d{1,2}),?\s*(20\d{2})', text)
    reverse=re.search(r'(\d{1,2})(?:st|nd|rd|th)?[- /]([A-Z]{3,9})[- /](20\d{2})',text,re.I)
    if not match and not reverse: return None
    try:
        if match: return datetime.strptime(' '.join(match.groups()), '%B %d %Y').date()
        return datetime.strptime(' '.join(reverse.groups()),'%d %b %Y').date()
    except ValueError: return None


def _parse_sheets(sheets):
    portfolios=[]
    for title,rows in sheets:
        header=None
        for index,row in enumerate(rows[:40]):
            labels=[clean(value).lower() for value in row]
            if any('name of' in label and 'instrument' in label for label in labels) and any('% to net asset' in label or '% to nav' in label for label in labels):
                header=index;break
        if header is None: continue
        labels=[clean(value).lower() for value in rows[header]]
        column=lambda phrase: next((i for i,label in enumerate(labels) if phrase in label),None)
        name_col=next((i for i,label in enumerate(labels) if 'name of' in label and 'instrument' in label),None)
        isin_col,sector_col=column('isin'),column('industry / rating')
        weight_col=next((i for i,label in enumerate(labels) if '% to net asset' in label or '% to nav' in label),None)
        if sector_col is None: sector_col=column('rating')
        if None in (name_col,weight_col): continue
        scheme_name=next((clean(value) for row in rows[:header] for value in row if value and ('fund' in clean(value).lower() or 'scheme' in clean(value).lower())), title)
        scheme_name=re.sub(r'\s*\(.*?\)\s*$', '', scheme_name).strip()
        as_of=next((_day(row) for row in rows[:header] if _day(row)), None)
        holdings=[]
        for row in rows[header+1:]:
            name=clean(row[name_col] if name_col<len(row) else '')
            if not name or name.lower().startswith(('total','grand total','notes')): continue
            try: weight=float(row[weight_col])
            except (TypeError,ValueError): continue
            if weight>1: weight/=100
            if not 0<weight<=1: continue
            isin=clean(row[isin_col] if isin_col is not None and isin_col<len(row) else '').upper()
            if not re.fullmatch(r'[A-Z]{2}[A-Z0-9]{10}',isin): continue
            sector=clean(row[sector_col] if sector_col is not None and sector_col<len(row) else '') or 'Unclassified'
            holdings.append({'name':name,'isin':isin,'sector':sector,'weight':weight})
        if holdings: portfolios.append({'scheme_name':scheme_name,'as_of':as_of,'holdings':holdings})
    if not portfolios: raise ValueError('No portfolio table found in workbook')
    return portfolios


def parse_portfolio_xlsx(content):
    workbook=load_workbook(BytesIO(content), read_only=True, data_only=True)
    return _parse_sheets((sheet.title,list(sheet.iter_rows(values_only=True))) for sheet in workbook.worksheets)


def parse_portfolio_xls(content):
    workbook=xlrd.open_workbook(file_contents=content)
    return _parse_sheets((sheet.name,[sheet.row_values(row) for row in range(sheet.nrows)]) for sheet in workbook.sheets())


def parse_market_caps(content):
    workbook=load_workbook(BytesIO(content), read_only=True, data_only=True)
    result={}
    for sheet in workbook.worksheets:
        rows=sheet.iter_rows(values_only=True); header=None
        for row in rows:
            labels=[clean(value).lower() for value in row]
            if any('isin' in label for label in labels) and any('categorization' in label or 'category' in label for label in labels):
                header=labels;break
        if not header: continue
        isin_col=next(i for i,label in enumerate(header) if 'isin' in label)
        cap_col=next(i for i,label in enumerate(header) if 'categorization' in label or 'category' in label)
        for row in rows:
            isin=clean(row[isin_col] if isin_col<len(row) else '').upper()
            cap=clean(row[cap_col] if cap_col<len(row) else '').title()
            if re.fullmatch(r'IN[A-Z0-9]{10}', isin) and cap in ('Large Cap','Mid Cap','Small Cap'): result[isin]=cap
    if not result: raise ValueError('No market-cap classifications found')
    return result


def mandate_result(category, exposure, classified, holdings):
    text=(category or '').lower(); rules=[]
    if 'large & mid cap' in text or 'large and mid cap' in text: rules=[('Large Cap',.35),('Mid Cap',.35)]
    elif 'large cap' in text: rules=[('Large Cap',.80)]
    elif 'mid cap' in text: rules=[('Mid Cap',.65)]
    elif 'small cap' in text: rules=[('Small Cap',.65)]
    elif 'multi cap' in text: rules=[('Large Cap',.25),('Mid Cap',.25),('Small Cap',.25)]
    elif 'focused' in text:
        return {'status':'aligned' if len(holdings)<=30 else 'outside','rule':'Maximum 30 holdings','observed':len(holdings)}
    elif 'flexi cap' in text:
        return {'status':'not_applicable','rule':'No fixed market-cap allocation','observed':None}
    else: return {'status':'not_applicable','rule':'No market-cap rule configured for this category','observed':None}
    if classified<.50: return {'status':'insufficient_data','rule':', '.join(f'{name} ≥ {minimum:.0%}' for name,minimum in rules),'observed':None}
    passed=all(exposure.get(name,0)>=minimum for name,minimum in rules)
    return {'status':'aligned' if passed else 'outside','rule':', '.join(f'{name} ≥ {minimum:.0%}' for name,minimum in rules),'observed':{name:exposure.get(name,0) for name,_ in rules}}


def calculate_portfolio(holdings, market_caps, category=''):
    rows=sorted((dict(row,market_cap=market_caps.get(row.get('isin'))) for row in holdings),key=lambda row:row['weight'],reverse=True)
    total=lambda count:sum(row['weight'] for row in rows[:count])
    sectors={}
    for row in rows: sectors[row['sector']]=sectors.get(row['sector'],0)+row['weight']
    sector_rows=sorted(({'name':name,'weight':weight} for name,weight in sectors.items()),key=lambda row:row['weight'],reverse=True)
    exposure={name:sum(row['weight'] for row in rows if row['market_cap']==name) for name in ('Large Cap','Mid Cap','Small Cap')}
    classified=sum(exposure.values())
    return {'holding_count':len(rows),'largest_holding':rows[0] if rows else None,'top_5':total(5),'top_10':total(10),'top_20':total(20),'hhi':sum((row['weight']*100)**2 for row in rows),'holdings':rows,'top_sector':sector_rows[0] if sector_rows else None,'top_3_sectors':sum(row['weight'] for row in sector_rows[:3]),'top_5_sectors':sum(row['weight'] for row in sector_rows[:5]),'sector_hhi':sum((row['weight']*100)**2 for row in sector_rows),'sectors':sector_rows,'market_cap':{'large':exposure['Large Cap'],'mid':exposure['Mid Cap'],'small':exposure['Small Cap'],'classified_coverage':classified},'mandate':mandate_result(category,exposure,classified,rows)}
