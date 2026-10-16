from math import prod, sqrt
from statistics import mean, stdev, covariance, variance

RISK_FREE_RATE = .06

def month_ends(rows):
    result = {}
    for day, value in sorted(rows): result[(day.year, day.month)] = (day, value)
    return result

def annualized_capture(fund, benchmark):
    if not fund: return None
    fund_return = prod(1 + value for value in fund) ** (12 / len(fund)) - 1
    benchmark_return = prod(1 + value for value in benchmark) ** (12 / len(benchmark)) - 1
    return fund_return / benchmark_return if benchmark_return else None

def rolling_returns(fund_months, benchmark_months, common, years):
    rolling = []
    for end_month in common:
        start_month = (end_month[0] - years, end_month[1])
        if start_month not in fund_months or start_month not in benchmark_months: continue
        start_day = max(fund_months[start_month][0], benchmark_months[start_month][0])
        end_day = min(fund_months[end_month][0], benchmark_months[end_month][0])
        days = (end_day - start_day).days
        if days < 330 * years: continue
        fund = (fund_months[end_month][1] / fund_months[start_month][1]) ** (365.25 / days) - 1
        benchmark = (benchmark_months[end_month][1] / benchmark_months[start_month][1]) ** (365.25 / days) - 1
        rolling.append({'end':str(end_day),'fund':fund,'benchmark':benchmark,'excess':fund-benchmark})
    if not rolling: return None
    def distribution(values): return {'average':mean(values),'minimum':min(values),'maximum':max(values)}
    fund_values = [row['fund'] for row in rolling]
    benchmark_values = [row['benchmark'] for row in rolling]
    return {
        'observations':len(rolling), 'latest':rolling[-1],
        'fund':distribution(fund_values), 'benchmark':distribution(benchmark_values),
        'excess':distribution([row['excess'] for row in rolling]),
        'consistency':sum(value > 0 for value in fund_values) / len(rolling),
        'beat_rate':sum(row['excess'] > 0 for row in rolling) / len(rolling),
    }

def calculate_research(fund_rows, benchmark_rows=(), risk_free_rate=RISK_FREE_RATE):
    fund_rows = sorted(fund_rows)
    if len(fund_rows) < 2: return {}
    peak = fund_rows[0][1]
    drawdown = 0
    for _, value in fund_rows:
        peak = max(peak, value); drawdown = min(drawdown, value / peak - 1)
    fund_months, benchmark_months = month_ends(fund_rows), month_ends(benchmark_rows)
    common = sorted(set(fund_months) & set(benchmark_months))
    fund_returns, benchmark_returns = [], []
    for previous, current in zip(common, common[1:]):
        if current[0] * 12 + current[1] != previous[0] * 12 + previous[1] + 1: continue
        fund_returns.append(fund_months[current][1] / fund_months[previous][1] - 1)
        benchmark_returns.append(benchmark_months[current][1] / benchmark_months[previous][1] - 1)
    result = {'version':'research-1.0','risk_free_rate':risk_free_rate,'monthly_observations':len(fund_returns),'max_drawdown':drawdown}
    result.update({key:None for key in ('sharpe','sortino','alpha','beta','standard_deviation','upside_capture','downside_capture','tracking_difference','tracking_error')})
    if len(fund_returns) >= 12:
        monthly_rf = (1 + risk_free_rate) ** (1 / 12) - 1
        excess = [value - monthly_rf for value in fund_returns]
        deviation = stdev(fund_returns)
        downside = sqrt(mean(min(value, 0) ** 2 for value in excess))
        result['standard_deviation'] = deviation * sqrt(12)
        active_returns=[fund-benchmark for fund,benchmark in zip(fund_returns,benchmark_returns)]
        result['tracking_difference']=mean(active_returns)*12
        result['tracking_error']=stdev(active_returns)*sqrt(12)
        result['sharpe'] = mean(excess) / deviation * sqrt(12) if deviation else None
        result['sortino'] = mean(excess) / downside * sqrt(12) if downside else None
        benchmark_variance = variance(benchmark_returns)
        result['beta'] = covariance(fund_returns, benchmark_returns) / benchmark_variance if benchmark_variance else None
        if result['beta'] is not None:
            result['alpha'] = ((mean(fund_returns) - monthly_rf) - result['beta'] * (mean(benchmark_returns) - monthly_rf)) * 12
        up = [index for index, value in enumerate(benchmark_returns) if value > 0]
        down = [index for index, value in enumerate(benchmark_returns) if value < 0]
        result['upside_capture'] = annualized_capture([fund_returns[i] for i in up],[benchmark_returns[i] for i in up])
        result['downside_capture'] = annualized_capture([fund_returns[i] for i in down],[benchmark_returns[i] for i in down])
    for years in (1, 3, 5): result[f'rolling_{years}y'] = rolling_returns(fund_months, benchmark_months, common, years)
    return result
