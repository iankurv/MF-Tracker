import calendar,re
from math import isfinite
from datetime import date, datetime
from io import BytesIO
from openpyxl import load_workbook
import xlrd

class PercentWeight(float):
    """Excel percent-formatted values are already fractions of NAV."""
    pass

def portfolio_issues(data):
    holdings=data.get('holdings') or []
    weights=[row.get('weight') for row in holdings]
    if not weights or any(not isinstance(w,(int,float)) or not isfinite(w) for w in weights): return ['Missing or invalid holding weights']
    issues=[]
    if not .95<=sum(weights)<=1.05: issues.append('Net holdings total outside 95–105% of NAV')
    if any(re.match(r'^(?:total|grand\s*total|sub\s*total)\b',row.get('name',''),re.I) for row in holdings): issues.append('Subtotal rows included as holdings')
    return issues


def clean(value):
    return re.sub(r'\s+', ' ', str(value or '')).strip()


def base_scheme_name(value):
    text=re.sub(r'\band\b','&',clean(value),flags=re.I)
    text=re.sub(r'\s*\([^)]*(?:segregated portfolio|open[- ]ended|scheme)[^)]*\)\s*$', '', text, flags=re.I)
    text=re.sub(r'\s*[-–]\s*An?\s+Open[- ]Ended\b.*$', '', text, flags=re.I)
    text=re.sub(r'\s*[-–]\s*(Direct|Regular)(?:\s+Plan)?\b.*$', '', text, flags=re.I)
    text=re.sub(r'\s*[-–]\s*(Growth|IDCW|Dividend)\b.*$', '', text, flags=re.I)
    result=re.sub(r'[^a-z0-9]', '', text.lower().replace('elss tax saver','tax saver'))
    return result.replace('elsstaxsaver','taxsaver').replace('fundoffund','fof')

def bandhan_scheme_key(value):
    value=re.sub(r'\band\b','&',value,flags=re.I).replace('+',' Plus ')
    value=re.sub(r'\bNovember\b','Nov',value,flags=re.I)
    key=base_scheme_name(value).replace('fofs','fof').replace('elss','')
    # Renames explicitly disclosed in Bandhan's August 2026 factsheet, pages 99–162.
    aliases={
        'bankingpsufund':'bankingpsudebtfund',
        'bondfundincomeplan':'mediumtolongtermfund',
        'mediumtolongdurationfund':'mediumtolongtermfund',
        'bondfundmediumtermplan':'mediumtermfund',
        'mediumdurationfund':'mediumtermfund',
        'bondfundshorttermplan':'shorttermfund',
        'shortdurationfund':'shorttermfund',
        'dynamicbondfund':'dynamictermfund',
        'floaterfund':'floatinginterestratesfund',
        'floatingratefund':'floatinginterestratesfund',
        'lowdurationfund':'ultrashorttoshorttermfund',
        'longdurationfund':'longtermfund',
        'ultrashortdurationfund':'ultrashorttermfund',
        'governmentsecuritiesfundinvestmentplan':'giltfund',
        'governmentsecuritiesfundconstantmaturityplan':'10yearconstantmaturitygiltfund',
        'giltfundwith10yearconstantdurationfund':'10yearconstantmaturitygiltfund',
        'assetallocationfofaggressiveplan':'aggressivehybridpassivefof',
        'assetallocationfofconservativeplan':'conservativehybridpassivefof',
        'assetallocationfofmoderateplan':'multiassetpassivefof',
        'incomeplusarbitragefof':'incomeplusarbitrageactivefof',
        'usequityfof':'usspecificequityactivefof',
        'ustreasurybond01yearfof':'ustreasurybond01yearspecificdebtpassivefof',
        'fixedtermplanseries1793652days':'fixedtermplanseries179',
    }
    return 'bandhan'+aliases.get(key[7:],key[7:]) if key.startswith('bandhan') else key


def _day(values):
    for value in values:
        if isinstance(value, datetime): return value.date()
        if isinstance(value, date): return value
    text=' '.join(clean(value) for value in values)
    match=re.search(r'(?:as\s+on\s+)?([A-Z][a-z]+)\s+(\d{1,2}),?\s*(20\d{2})', text,re.I)
    reverse=re.search(r'(\d{1,2})(?:st|nd|rd|th)?[- /]([A-Z]{3,9}),?[- /](20\d{2})',text,re.I)
    numeric=re.search(r'(\d{1,2})/(\d{1,2})/(20\d{2})',text)
    short=re.search(r'(\d{1,2})[- /]([A-Z]{3,9}|\d{1,2})[- /](\d{2})(?!\d)',text,re.I)
    iso=re.search(r'(20\d{2})-(\d{1,2})-(\d{1,2})',text)
    if not match and not reverse and not numeric and not short and not iso: return None
    try:
        if match:
            value=' '.join(match.groups())
            for pattern in ('%B %d %Y','%b %d %Y'):
                try: return datetime.strptime(value,pattern).date()
                except ValueError: pass
            return None
        if reverse: return date(int(reverse[3]),datetime.strptime(reverse[2][:3],'%b').month,int(reverse[1]))
        if numeric: return date(int(numeric.group(3)),int(numeric.group(2)),int(numeric.group(1)))
        if iso: return date(int(iso.group(1)),int(iso.group(2)),int(iso.group(3)))
        month=int(short.group(2)) if short.group(2).isdigit() else datetime.strptime(short.group(2)[:3],'%b').month
        return date(2000+int(short.group(3)),month,int(short.group(1)))
    except ValueError: return None


def _parse_sheets(sheets):
    portfolios=[]
    for title,sheet_rows in sheets:
        starts=[i for i,row in enumerate(sheet_rows) if clean(row[0] if row else '').upper().startswith('SCHEME CODE') and clean(row[0]).upper().endswith('STARTS')]
        blocks=[sheet_rows[start:starts[index+1] if index+1<len(starts) else len(sheet_rows)] for index,start in enumerate(starts)] if starts else [sheet_rows]
        for rows in blocks:
            header=None
            for index,row in enumerate(rows[:40]):
                labels=[clean(value).lower() for value in row]
                if any('name' in label and ('instrument' in label or 'issuer' in label) for label in labels) and any('% to net asset' in label or '% to nav' in label or '% to aum' in label for label in labels):
                    header=index;break
            if header is None: continue
            labels=[clean(value).lower() for value in rows[header]]
            column=lambda phrase: next((i for i,label in enumerate(labels) if phrase in label),None)
            name_col=next((i for i,label in enumerate(labels) if 'name' in label and 'instrument' in label),None)
            isin_col,sector_col=column('isin'),column('industry / rating')
            weight_col=next((i for i,label in enumerate(labels) if '% to net asset' in label or '% to nav' in label or '% to aum' in label),None)
            if sector_col is None: sector_col=column('industry')
            if sector_col is None: sector_col=column('rating')
            rating_col=column('rating')
            if None in (name_col,weight_col): continue
            scheme_name=None
            for row in rows[:header]:
                for index,value in enumerate(row):
                    label=clean(value)
                    if re.match(r'^scheme(?:\s+name)?\s*:',label,re.I):
                        scheme_name=re.sub(r'^scheme(?:\s+name)?\s*:\s*','',label,flags=re.I)
                        if not scheme_name: scheme_name=next((clean(item) for item in row[index+1:] if clean(item)),None)
                        break
                if scheme_name: break
            candidates=[re.sub(r'\s*\(.*$','',clean(value)).strip() for row in rows[:header] for value in row if value and ('fund' in clean(value).lower() or 'scheme' in clean(value).lower() or re.search(r'\betf\b',clean(value),re.I)) and not re.search(r'(risk.?o.?meter|product is suitable|mutual fund|scheme code|investment manager|asset management|^an? open[- ]ended)',clean(value),re.I)]
            bandhan_title=next((clean(value) for row in rows[:header] for value in row if re.match(r'^bandhan\s+',clean(value),re.I) and not re.search(r'mutual fund$',clean(value),re.I)),None)
            statement=next((clean(value) for row in rows[:header] for value in row if re.fullmatch(r'MONTHLY PORTFOLIO STATEMENT OF .+ FOR [A-Z]+ 20\d{2}',clean(value),re.I)),None)
            scheme_name=scheme_name or statement or bandhan_title or (candidates[0] if candidates else title)
            scheme_name=re.sub(r'\s*\(.*?\)\s*$', '', scheme_name).strip().rstrip('.')
            as_of=next((_day(row) for row in rows[:header] if _day(row)), None)
            period=re.fullmatch(r'MONTHLY PORTFOLIO STATEMENT OF (.+?) FOR ([A-Z]+) (20\d{2})',scheme_name,re.I)
            if period:
                scheme_name=period[1];month=datetime.strptime(period[2][:3],'%b').month;year=int(period[3])
                as_of=as_of or date(year,month,calendar.monthrange(year,month)[1])
            holdings=[]
            native_percent=any(weight_col<len(row) and isinstance(row[weight_col],PercentWeight) for row in rows[header+1:])
            for row in rows[header+1:]:
                name=clean(row[name_col] if name_col<len(row) else '')
                if holdings and re.match(r'^(?:grand\s*total\b|net assets$)',name,re.I): break
                if not name or re.match(r'^(?:total|grand\s*total|sub\s*total|notes)\b|^\(\d+\)\s',name,re.I): continue
                try: weight=float(row[weight_col])
                except (TypeError,ValueError): continue
                if not isfinite(weight) or weight==0: continue
                isin=clean(row[isin_col] if isin_col is not None and isin_col<len(row) else '').upper()
                if not re.fullmatch(r'[A-Z]{2}[A-Z0-9]{10}',isin): isin=None
                if not isin and (re.search(r'\btotal$',name,re.I) or re.match(r'^(?:equity.*instruments|listed.*stock exchanges|unlisted.*stock exchanges|debt instruments|money market instruments)\b',name,re.I)): continue
                sector=clean(row[sector_col] if sector_col is not None and sector_col<len(row) else '') or 'Unclassified'
                rating_value=clean(row[rating_col]) if rating_col is not None and rating_col<len(row) else sector
                rating=rating_value if re.search(r'\b(?:AAA|AA[+-]?|A1[+-]?|A2[+-]?|BBB[+-]?|BB[+-]?|SOVEREIGN)\b',rating_value,re.I) else None
                holdings.append({'name':name,'isin':isin,'sector':'Unclassified' if rating and rating_value==sector else sector,'rating':rating,'weight':weight})
            if not native_percent and sum(abs(row['weight']) for row in holdings)>2:
                for row in holdings: row['weight']/=100
            derivatives=[]
            if scheme_name.lower().startswith('zerodha ') and any(clean(v).lower()=='futures' for row in rows for v in row):
                derivatives=[row for row in holdings if row['weight']<0 and not row['isin'] and re.search(r'\d{1,2}/\d{1,2}/20\d{2}$',row['name'])]
                holdings=[row for row in holdings if row not in derivatives]
            if scheme_name.lower().startswith('tata '):
                # Tata's ^ hedging futures and IRS notionals are separate from NAV assets.
                hedges=any(re.search(r'\^\s*hedging positions through.*futures',clean(value),re.I) for row in rows for value in row)
                derivatives=[row for row in holdings if re.match(r'^IRS\s*-',row['name'],re.I) or (hedges and row['weight']<0 and re.search(r'(?<!\^)\^$',row['name']))]
                holdings=[row for row in holdings if row not in derivatives]
            if scheme_name.lower().startswith('bandhan '):
                # Bandhan reports futures notionals separately from assets contributing to NAV.
                derivatives=[row for row in holdings if not row['isin'] and re.search(r'\bfutures?\b',row['name'],re.I)]
                holdings=[row for row in holdings if row not in derivatives]
                if any(re.fullmatch(r'net current assets',row['name'],re.I) for row in holdings):
                    holdings=[row for row in holdings if not re.match(r'^(?:cash margin\s*-\s*derivatives|cash\s*/\s*bank balance|net receivables)',row['name'],re.I)]
            if holdings: portfolios.append({'scheme_name':scheme_name,'as_of':as_of,'holdings':holdings,'derivative_exposures':derivatives})
    if not portfolios: raise ValueError('No portfolio table found in workbook')
    return portfolios


def parse_portfolio_xlsx(content):
    workbook=load_workbook(BytesIO(content), read_only=True, data_only=True)
    return _parse_sheets((sheet.title,[[PercentWeight(cell.value) if isinstance(cell.value,(int,float)) and '%' in cell.number_format else cell.value for cell in row] for row in sheet.iter_rows()]) for sheet in workbook.worksheets)


def parse_portfolio_xls(content):
    workbook=xlrd.open_workbook(file_contents=content,formatting_info=True)
    def values(sheet):
        return [[PercentWeight(sheet.cell_value(r,c)) if sheet.cell_type(r,c)==xlrd.XL_CELL_NUMBER and '%' in workbook.format_map[workbook.xf_list[sheet.cell_xf_index(r,c)].format_key].format_str else sheet.cell_value(r,c) for c in range(sheet.ncols)] for r in range(sheet.nrows)]
    return _parse_sheets((sheet.name,values(sheet)) for sheet in workbook.sheets())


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
        stocks=sum(row.get('market_cap') in ('Large Cap','Mid Cap','Small Cap') for row in holdings)
        unknown=any(not row.get('market_cap') and not row.get('rating') and not re.search(r'cash|repo|current assets|receivables|payables|margin|treasury|government|debenture|bond',row.get('name',''),re.I) for row in holdings)
        return {'status':'outside' if stocks>30 else 'insufficient_data' if unknown else 'aligned','rule':'Maximum 30 equity holdings','observed':stocks if not unknown else None}
    elif 'flexi cap' in text:
        return {'status':'not_applicable','rule':'No fixed market-cap allocation','observed':None}
    else: return {'status':'not_applicable','rule':'No market-cap rule configured for this category','observed':None}
    if classified<.50: return {'status':'insufficient_data','rule':', '.join(f'{name} ≥ {minimum:.0%}' for name,minimum in rules),'observed':None}
    passed=all(exposure.get(name,0)>=minimum for name,minimum in rules)
    return {'status':'aligned' if passed else 'outside','rule':', '.join(f'{name} ≥ {minimum:.0%}' for name,minimum in rules),'observed':{name:exposure.get(name,0) for name,_ in rules}}


def calculate_portfolio(holdings, market_caps, category=''):
    rows=sorted((dict(row,market_cap=row.get('reported_market_cap') if row.get('reported_market_cap') in ('Large Cap','Mid Cap','Small Cap') else market_caps.get(row.get('isin'))) for row in holdings),key=lambda row:row['weight'],reverse=True)
    total=lambda count:sum(row['weight'] for row in rows[:count])
    sectors={}
    for row in rows:
        if row['sector'].lower() not in ('unclassified','cash','cash & cash equivalents'):
            sectors[row['sector']]=sectors.get(row['sector'],0)+row['weight']
    sector_rows=sorted(({'name':name,'weight':weight} for name,weight in sectors.items()),key=lambda row:row['weight'],reverse=True)
    exposure={name:sum(row['weight'] for row in rows if row['market_cap']==name) for name in ('Large Cap','Mid Cap','Small Cap')}
    classified=sum(exposure.values())
    hhi=sum((row['weight']*100)**2 for row in rows)
    return {'holding_count':len(rows),'largest_holding':rows[0] if rows else None,'top_5':total(5),'top_10':total(10),'top_20':total(20),'hhi':hhi,'issuer_hhi':hhi,'holdings':rows,'top_sector':sector_rows[0] if sector_rows else None,'top_3_sectors':sum(row['weight'] for row in sector_rows[:3]),'top_5_sectors':sum(row['weight'] for row in sector_rows[:5]),'sector_hhi':sum((row['weight']*100)**2 for row in sector_rows),'sectors':sector_rows,'market_cap':{'large':exposure['Large Cap'],'mid':exposure['Mid Cap'],'small':exposure['Small Cap'],'classified_coverage':classified},'mandate':mandate_result(category,exposure,classified,rows)}


def _weights(rows, group=None):
    result={}
    for row in rows or []:
        key=group(row) if group else row.get('isin') or re.sub(r'[^a-z0-9]','',row.get('name','').lower())
        if key: result[key]=result.get(key,0)+row.get('weight',0)
    return result


def portfolio_overlap(left, right):
    left,right=_weights(left),_weights(right)
    return sum(min(weight,right.get(key,0)) for key,weight in left.items())


def portfolio_history(snapshots):
    excluded=sum(bool(portfolio_issues(row)) for row in snapshots)
    snapshots=sorted((row for row in snapshots if not portfolio_issues(row)),key=lambda row:row.get('as_of',''))
    if not snapshots: return None
    result={'snapshots':len(snapshots),'start':snapshots[0].get('as_of'),'end':snapshots[-1].get('as_of'),'mandate_breaches':sum(row.get('mandate',{}).get('status')=='outside' for row in snapshots)}
    result['excluded_invalid_snapshots']=excluded
    if len(snapshots)<2: return result
    previous,current=snapshots[-2:]
    def drift(a,b): return sum(abs(a.get(key,0)-b.get(key,0)) for key in set(a)|set(b))/2
    result.update({
        'previous':previous.get('as_of'),
        'holding_turnover_proxy':drift(_weights(previous.get('holdings')),_weights(current.get('holdings'))),
        'sector_drift':drift(_weights(previous.get('sectors'),lambda row:row.get('name')),_weights(current.get('sectors'),lambda row:row.get('name'))),
        'style_drift':drift({key:previous.get('market_cap',{}).get(key,0) for key in ('large','mid','small')},{key:current.get('market_cap',{}).get(key,0) for key in ('large','mid','small')}),
    })
    return result
