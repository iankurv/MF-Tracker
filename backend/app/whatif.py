"""Deterministic portfolio analysis; weights and exposures are fractions of NAV."""
from collections import defaultdict
from datetime import date, timedelta
from math import sqrt
from statistics import stdev, correlation
import re
from app.active_equity import normalized, category_label, is_growth

VERSION = "whatif-1.0"

def cash_position(row):
    return bool(re.search(r'\bcash\b|\brepo\b|current assets|\bmargin\b',row.get('name') or '',re.I))

def analyze(config, funds, snapshots, histories, costs=None):
    weights = {r['code']: r['weight']/100 for r in config['funds']}
    months = {code: {str(day)[:7]: (day, data) for day, data in sorted(rows)} for code, rows in snapshots.items()}
    available = [set(months.get(code, {})) for code in weights if months.get(code)]
    common = set.intersection(*available) if available else set()
    # Prefer a common month among funds with disclosures; otherwise maximize invested coverage.
    candidates = set.union(*available) if available else set()
    month = max(common) if common else max(candidates, key=lambda m: (sum(w for c,w in weights.items() if m in months.get(c,{})),m), default=None)
    positions, sectors, caps, amcs = {}, defaultdict(float), defaultdict(float), defaultdict(float)
    maps, coverage, missing, stale, invalid, derivatives = {}, 0, [], [], [], []
    fund_rows, categories, cost_coverage, weighted_cost = [], defaultdict(float), 0, 0
    for code, weight in weights.items():
        f = funds[code]
        amcs[f.amc or 'Unknown'] += weight
        categories[category_label(getattr(f,'category',None)) or 'Unknown'] += weight
        cost=(costs or {}).get(code)
        if cost and (date.today()-cost[0]).days <= config['freshness_days']:
            weighted_cost += weight*cost[1]
            cost_coverage += weight
        entry = months.get(code,{}).get(month)
        fund_rows.append({'code':code,'name':f.name,'amc':f.amc,'category':category_label(getattr(f,'category',None)),'plan':getattr(f,'plan',None),'option':f.option,'weight':weight,'amount':weight*config['investment'],'snapshot':str(entry[0]) if entry else None,'source':entry[1].get('source_url') if entry else None,'ter':cost[1] if cost else None,'ter_date':str(cost[0]) if cost else None})
        if not entry:
            missing.append(code)
            continue
        day, data = entry
        if (date.today()-day).days > config['freshness_days']: stale.append(code)
        holdings = data.get('holdings', [])
        if not holdings:
            missing.append(code)
            continue
        total=sum(row.get('weight',0) for row in holdings if isinstance(row.get('weight'),(int,float)))
        if not .95<=total<=1.05 or any(row.get('weight',0)>1 for row in holdings):
            invalid.append(code)
            missing.append(code)
            continue
        coverage += weight
        if data.get('derivative_exposures'): derivatives.append(f.name)
        own = defaultdict(float)
        for row in holdings:
            value = row.get('weight')
            if not isinstance(value,(int,float)): continue
            key = row.get('isin') or 'name:'+normalized(row.get('name'))
            if key == 'name:': continue
            cash = cash_position(row)
            if not cash and value>0: own[key] += value
            if key not in positions: positions[key] = {'name':row.get('name'), 'isin':row.get('isin'), 'sector':row.get('sector') or 'Unclassified','weight':0,'funds':[]}
            positions[key]['weight'] += value*weight
            if code not in positions[key]['funds']: positions[key]['funds'].append(code)
            sectors[row.get('sector') or 'Unclassified'] += value*weight
            caps[row.get('market_cap') or 'Unclassified'] += value*weight
        maps[code] = own
    pairs = []
    codes = list(weights)
    for i,left in enumerate(codes):
        for right in codes[i+1:]:
            overlap = sum(min(v,maps[right].get(k,0)) for k,v in maps[left].items()) if left in maps and right in maps else None
            pairs.append({'left':left,'right':right,'overlap':overlap})
    holdings = sorted(positions.values(),key=lambda r:r['weight'],reverse=True)
    securities=[row for row in holdings if not cash_position(row) and row['weight']>0]
    warnings, strengths = [], []
    if derivatives: warnings.append('Derivatives are disclosed separately from NAV assets for: '+', '.join(derivatives)+'. Holdings overlap and sector/cap allocation exclude futures notionals; effective market exposure can differ.')
    if missing: warnings.append(f"Holdings missing for {len(missing)} funds in {month or 'the selected period'}; unknown exposures are not treated as zero.")
    if invalid: warnings.append('Invalid disclosure totals (outside 95–105% of NAV) excluded for: '+', '.join(funds[c].name for c in invalid)+'. Recheck the AMC import before using these exposures.')
    if stale: warnings.append(f"{len(stale)} snapshots exceed the {config['freshness_days']}-day freshness setting.")
    if cost_coverage < .999: warnings.append('Recent TER is unavailable for part of the allocation; portfolio cost is unknown.')
    if sum(r['weight'] for r in holdings)>1.02 or any(r['weight']<0 for r in holdings): warnings.append('Disclosed exposure includes leverage, liabilities or inconsistent totals; concentration needs review.')
    largest = securities[0]['weight'] if securities else None
    if largest is not None and largest > config['holding_limit']/100: warnings.append('Largest look-through holding exceeds your holding limit.')
    known_sectors = {k:v for k,v in sectors.items() if k != 'Unclassified'}
    if max(known_sectors.values(),default=0) > config['sector_limit']/100: warnings.append('Largest classified sector exceeds your sector limit.')
    if max(amcs.values(),default=0) > config['amc_limit']/100: warnings.append('Fund-house allocation exceeds your AMC limit.')
    if any(p['overlap'] is not None and p['overlap'] > config['overlap_limit']/100 for p in pairs): warnings.append('At least one fund pair exceeds your overlap limit.')
    if coverage >= .999 and not stale: strengths.append('Every selected fund has a recent portfolio in the same reporting month.')
    if pairs and all(p['overlap'] is not None and p['overlap'] <= config['overlap_limit']/100 for p in pairs): strengths.append('All observed fund pairs are within your overlap limit.')
    shared = [r for r in securities if len(r['funds'])>1]
    history = historical(config, histories, weights)
    if any(not is_growth(funds[c].option) for c in weights):
        history = {'error':'Historical analysis requires Growth options; IDCW NAV excludes distributions.'}
    if history.get('error'): warnings.append(history['error'])
    if history.get('short_history'): warnings.append('Backtest covers less than the requested duration because a selected fund has shorter shared history.')
    return {'version':VERSION,'calculated_at':date.today().isoformat(),'month':month,'coverage':coverage,'funds':fund_rows,'missing':missing,'stale':stale,'holdings':holdings,'shared_holdings':shared,'sectors':sorted(({'name':k,'weight':v} for k,v in sectors.items()),key=lambda r:r['weight'],reverse=True),'market_cap':dict(caps),'amcs':dict(amcs),'categories':dict(categories),'weighted_ter':weighted_cost if cost_coverage>=.999 else None,'ter_coverage':cost_coverage,'pairs':pairs,'top_5':sum(r['weight'] for r in securities[:5]) if coverage else None,'top_10':sum(r['weight'] for r in securities[:10]) if coverage else None,'hhi':sum((r['weight']*100)**2 for r in securities) if coverage else None,'accounted_exposure':sum(r['weight'] for r in holdings),'strengths':strengths,'warnings':warnings,'history':history,'methodology':'Same-month disclosures; allocation-weighted % of NAV without normalizing missing funds. Overlap is the sum of minimum security weights (ISIN, exact normalized name fallback), excluding cash, repo, margins and current assets. HHI and top holdings exclude cash-like balances and measure securities, not consolidated issuers. Disclosures outside 95–105% of NAV are withheld pending import review. Historical returns exclude taxes, exit loads and cashflows; TER is reflected in NAV. Thresholds are user settings, not suitability advice.'}

def historical(config, histories, weights):
    prices = {c:dict(rows) for c,rows in histories.items()}
    common = sorted(set.intersection(*(set(prices.get(c,{})) for c in weights)))
    if len(common)<2: return {'error':'Insufficient shared NAV dates for a portfolio backtest.'}
    end = common[-1]
    target = end - timedelta(days=round(config['years']*365.25))
    common = [d for d in common if d>=target]
    if len(common)<2: return {'error':'Insufficient NAV data for this duration.'}
    start = common[0]
    units = {c:w/prices[c][start] for c,w in weights.items()}
    last_rebalance, peak, drawdown, peak_day = start, 1, 0, start
    trough_peak, recovery_day, seeking = start, None, False
    series = []
    for day in common:
        value = sum(units[c]*prices[c][day] for c in weights)
        if config['rebalance']=='annual' and (day-last_rebalance).days>=365:
            units = {c:value*w/prices[c][day] for c,w in weights.items()}
            last_rebalance = day
        if seeking and value>=peak: recovery_day=day; seeking=False
        if value>=peak: peak=value; peak_day=day
        if value/peak-1 < drawdown:
            drawdown=value/peak-1; trough_peak=peak_day; recovery_day=None; seeking=True
        series.append({'date':str(day),'value':value*100,'return':value-1})
    monthly = {}
    for day in common: monthly[(day.year,day.month)] = day
    month_days=list(monthly.values())
    consecutive=[(a,b) for a,b in zip(month_days,month_days[1:]) if b.year*12+b.month-a.year*12-a.month==1]
    values={r['date']:r['value'] for r in series}
    returns=[values[str(b)]/values[str(a)]-1 for a,b in consecutive]
    correlations=[]
    codes=list(weights)
    for i,a in enumerate(codes):
        for b in codes[i+1:]:
            ra=[prices[a][y]/prices[a][x]-1 for x,y in consecutive]
            rb=[prices[b][y]/prices[b][x]-1 for x,y in consecutive]
            corr=correlation(ra,rb) if len(ra)>=12 and stdev(ra)>0 and stdev(rb)>0 else None
            correlations.append({'left':a,'right':b,'value':corr})
    days=(end-start).days
    return {'start':str(start),'end':str(end),'short_history':(start-target).days>7,'total_return':series[-1]['return'],'cagr':(series[-1]['value']/100)**(365.25/days)-1 if days>=365 else None,'drawdown':drawdown,'volatility':stdev(returns)*sqrt(12) if len(returns)>=36 else None,'monthly_observations':len(returns),'recovery_days':(recovery_day-trough_peak).days if recovery_day else None,'recovery_status':'Recovered' if recovery_day else ('Ongoing' if drawdown<0 else 'No drawdown'),'series':series,'correlations':correlations}
