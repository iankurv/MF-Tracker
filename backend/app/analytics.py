from datetime import timedelta
from math import sqrt
from statistics import stdev, mean
VERSION = "nav-1.0"
def calculate(rows):
    rows = sorted(rows)
    if len(rows) < 2:
        return {}
    end, last = rows[-1]
    result = {"version": VERSION, "as_of": str(end), "observations": len(rows)}
    for years in (1, 3, 5, 10):
        try:
            target = end.replace(year=end.year-years)
        except ValueError:
            target = end.replace(year=end.year-years, day=28)
        eligible = [(d, v) for d, v in rows if target-timedelta(days=7) <= d <= target]
        result[f"return_{years}y"] = None
        if eligible:
            d, v = eligible[-1]
            result[f"return_{years}y"] = (last/v)**(365.25/(end-d).days)-1
    peak = rows[0][1]
    drawdown = 0
    for _, value in rows:
        peak = max(peak, value)
        drawdown = min(drawdown, value/peak-1)
    result["max_drawdown"] = drawdown
    # Risk uses month-end observations, avoiding daily-calendar differences across funds.
    months = {}
    for day, value in rows:
        months[(day.year, day.month)] = value
    prices = list(months.values())
    changes = [b/a-1 for a,b in zip(prices, prices[1:])]
    result["volatility"] = stdev(changes)*sqrt(12) if len(changes)>=36 else None
    result["score"] = None
    result["score_status"] = "Awaiting verified benchmark, cost and portfolio data"
    return result

