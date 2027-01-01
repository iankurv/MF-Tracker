"""Price-only performance of equities disclosed at the end of each period."""
import csv
import io
import math
import re
import zipfile
from datetime import timedelta
from functools import lru_cache

import httpx


def parse_prices(payload, day):
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        entry = next(f for f in archive.infolist() if f.filename.lower().endswith('.csv'))
        if entry.file_size > 16_000_000:
            raise OSError('Oversized archive')
        lines = archive.read(entry).decode('utf-8-sig').splitlines()
    prices = {}
    for row in csv.DictReader(lines):
        if row['TradDt'] != day.isoformat() or row['SctySrs'] not in ('EQ', 'BE', 'BZ'):
            continue
        try:
            price = float(row['ClsPric'])
        except (ValueError, TypeError):
            continue
        if price > 0 and math.isfinite(price):
            prices[row['ISIN']] = price
    if not prices:
        raise OSError('No daily prices')
    return prices


@lru_cache(maxsize=48)
def closes(day):
    with httpx.Client(timeout=5) as client:
        for offset in range(7):
            trading = day - timedelta(days=offset)
            url = ('https://nsearchives.nseindia.com/content/cm/'
                   f'BhavCopy_NSE_CM_0_0_0_{trading:%Y%m%d}_F_0000.csv.zip')
            try:
                response = client.get(url)
                if response.status_code == 404:
                    continue
                response.raise_for_status()
                return trading, parse_prices(response.content, trading)
            except (httpx.HTTPError, zipfile.BadZipFile, KeyError, StopIteration,
                    UnicodeError, csv.Error) as exc:
                raise OSError('NSE archive unavailable') from exc
    raise OSError('No trading session found')


def ranked(holdings, day, lookup=closes):
    stocks = {}
    for h in holdings:
        isin = (h.get('isin') or '').strip().upper()
        if not re.fullmatch(r'INE[A-Z0-9]{4}01[0-9]{3}', isin) or h['weight'] <= 0:
            continue
        stock = stocks.setdefault(isin, dict(name=h['name'], isin=isin, weight=0))
        stock['weight'] += h['weight']
    if not stocks:
        return dict(rows=[])
    start, before = lookup(day.replace(day=1) - timedelta(days=1))
    end, after = lookup(day)
    for key, stock in stocks.items():
        a, b = before.get(key), after.get(key)
        stock.update(opening=a, closing=b, change=b / a - 1 if a and b else None)
    rows = sorted(stocks.values(), key=lambda r: (r['change'] is None, -(r['change'] or 0), r['name']))
    return dict(start=start, end=end, rows=rows)
