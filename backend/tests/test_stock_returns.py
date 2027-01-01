from datetime import date
from io import BytesIO
from unittest import TestCase
from zipfile import ZipFile

from app.stock_returns import ranked, parse_prices


class StockReturnsTest(TestCase):
    def test_snapshot(self):
        a, b, c = 'INE002A01018', 'INE009A01021', 'INE040A01034'
        prices = {date(2025,12,31): {a:100,b:50}, date(2026,1,31): {a:90,b:60,c:100}}
        positions = [dict(isin=k, weight=.1, name=k) for k in (a,b,c,b,'','INE002A08011')]
        result = ranked(positions, date(2026,1,31), lambda d:(d, prices[d]))
        rows = result['rows']
        self.assertEqual([r['isin'] for r in rows], [b,a,c])
        self.assertAlmostEqual(rows[0]['change'], .2)
        self.assertAlmostEqual(rows[1]['change'], -.1)
        self.assertEqual(rows[0]['weight'], .2)
        self.assertIsNone(rows[2]['change'])

    def test_daily_file(self):
        buf = BytesIO()
        with ZipFile(buf,'w') as z:
            z.writestr('daily.csv','TradDt,SctySrs,ISIN,ClsPric\n2026-01-30,EQ,INE002A01018,125.5\n')
        self.assertEqual(parse_prices(buf.getvalue(), date(2026,1,30)), {'INE002A01018':125.5})
        with self.assertRaises(OSError):
            parse_prices(buf.getvalue(), date(2026,1,29))
