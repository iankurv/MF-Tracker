import calendar, csv, io
from datetime import date, datetime, timedelta
import httpx
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from app.db import Session
from app.models import Benchmark, BenchmarkMapping, BenchmarkNav, Fund, Job
from app.sync_policy import history_cutoff

SOURCE = 'https://www.niftyindices.com/reports/historical-data'
TRI_URL = 'https://www.niftyindices.com/BackPage/getTotalReturnIndexString'
SNAPSHOT = 'https://www.niftyindices.com/Daily_Snapshot/ind_close_all_{:%d%m%Y}.csv'
EQUITY = ['NIFTY 500', 'NIFTY 100', 'NIFTY LARGEMIDCAP 250', 'NIFTY MIDCAP 150', 'NIFTY SMALLCAP 250']
NAMES = {name: name + ' TRI' for name in EQUITY} | {
    'debt': 'NIFTY Composite G-sec Index',
    'hybrid': 'NIFTY 50 / Composite G-sec 50:50 monthly reference',
}
HEADERS = {'Content-Type':'application/json; charset=UTF-8','X-Requested-With':'XMLHttpRequest','Referer':SOURCE,'User-Agent':'MF Atlas/1.0'}

def month_ends(rows):
    result = {}
    for day, value in rows: result[(day.year, day.month)] = (day, value)
    return [result[key] for key in sorted(result)]

def sampled(rows, start):
    rows = sorted(rows)
    anchor = max((row for row in rows if row[0] <= start), default=rows[0])
    return sorted(dict([anchor, *month_ends(rows)]).items())

def category_reference(category, segment):
    text = (category or '').lower()
    if 'small cap' in text: return NAMES['NIFTY SMALLCAP 250']
    if 'large & mid' in text or 'large and mid' in text: return NAMES['NIFTY LARGEMIDCAP 250']
    if 'mid cap' in text: return NAMES['NIFTY MIDCAP 150']
    if 'large cap' in text: return NAMES['NIFTY 100']
    if segment == 'Debt' or any(word in text for word in ('income','debt','gilt','money market')): return NAMES['debt']
    if segment == 'Hybrid' or any(word in text for word in ('retirement','children','multi asset')): return NAMES['hybrid']
    return NAMES['NIFTY 500']

def fetch_tri(client, name, start, end):
    fmt = lambda day: day.strftime('%d-%b-%Y')
    value = "{'name':'%s','startDate':'%s','endDate':'%s','indexName':'%s'}" % (name, fmt(start), fmt(end), name)
    response = client.post(TRI_URL, headers=HEADERS, json={'cinfo':value}); response.raise_for_status()
    rows = [(datetime.strptime(row['Date'], '%d %b %Y').date(), float(row['TotalReturnsIndex'])) for row in response.json()]
    if not rows: raise ValueError(f'No TRI history returned for {name}')
    return sampled(rows, start + timedelta(days=10))

def fetch_debt(client, start, end):
    rows = []
    cursor = date(start.year, start.month, 1)
    while cursor <= end:
        last = min(date(cursor.year, cursor.month, calendar.monthrange(cursor.year, cursor.month)[1]), end)
        if (cursor.year,cursor.month)==(start.year,start.month): last=start
        for offset in range(8):
            day = last - timedelta(days=offset)
            if day.month != cursor.month: break
            response = client.get(SNAPSHOT.format(day), headers={'User-Agent':HEADERS['User-Agent']})
            if response.status_code == 404: continue
            response.raise_for_status()
            reader = csv.DictReader(io.StringIO(response.text.lstrip('\ufeff')))
            if not reader.fieldnames or 'Index Name' not in reader.fieldnames: continue
            match = next((r for r in reader if r['Index Name'].strip().lower() == 'nifty composite g-sec index'), None)
            if match:
                rows.append((day, float(match['Closing Index Value']))); break
        cursor = date(cursor.year + (cursor.month == 12), cursor.month % 12 + 1, 1)
    if len(rows) < 2: raise ValueError('Insufficient NIFTY Composite G-sec history')
    return rows

def hybrid_rows(equity, debt):
    common = sorted(set(dict(equity)) & set(dict(debt)))
    if len(common) < 2: raise ValueError('Insufficient shared history for hybrid reference')
    e, d = dict(equity), dict(debt); value = 1000.0; result = [(common[0], value)]
    for previous, current in zip(common, common[1:]):
        value *= .5 * e[current] / e[previous] + .5 * d[current] / d[previous]
        result.append((current, value))
    return result

def sync_benchmarks(today=None):
    today = today or date.today(); start = history_cutoff(today); cutoff = start+timedelta(days=10)
    with httpx.Client(timeout=90, follow_redirects=True) as client:
        series = {NAMES[name]:fetch_tri(client, name, start, today) for name in EQUITY}
        series[NAMES['debt']] = fetch_debt(client, start, today)
        series[NAMES['hybrid']] = hybrid_rows(series[NAMES['NIFTY 500']], series[NAMES['debt']])
    with Session() as db:
        ids = {}
        for name, rows in series.items():
            benchmark = db.scalar(select(Benchmark).where(Benchmark.name == name)) or Benchmark(name=name, source=SOURCE)
            benchmark.source = SOURCE; db.add(benchmark); db.flush(); ids[name] = benchmark.id
            statement = insert(BenchmarkNav).values([{'benchmark_id':benchmark.id,'day':day,'value':value} for day,value in rows])
            db.execute(statement.on_conflict_do_update(index_elements=['benchmark_id','day'], set_={'value':statement.excluded.value}))
        funds = db.scalars(select(Fund).where(Fund.active.is_(True))).all()
        mappings = [{'code':fund.code,'effective_date':cutoff,'benchmark_id':ids[category_reference(fund.category,fund.segment)]} for fund in funds]
        for offset in range(0, len(mappings), 1000):
            statement = insert(BenchmarkMapping).values(mappings[offset:offset+1000])
            db.execute(statement.on_conflict_do_update(index_elements=['code','effective_date'], set_={'benchmark_id':statement.excluded.benchmark_id}))
        job = db.get(Job, 'benchmarks_5y') or Job(name='benchmarks_5y'); job.last_success=datetime.utcnow(); job.last_error=None; db.add(job)
        db.commit()
    return {'benchmarks':len(series),'mappings':len(mappings),'observations':sum(map(len,series.values()))}
