import unittest
from datetime import date
from app.benchmark_sync import category_reference, hybrid_rows, month_ends, sampled

class BenchmarkSyncTests(unittest.TestCase):
    def test_category_mapping_and_monthly_series(self):
        self.assertEqual(category_reference('Equity Scheme - Small Cap Fund','Equity'),'NIFTY SMALLCAP 250 TRI')
        self.assertEqual(category_reference('Income Scheme','Others'),'NIFTY Composite G-sec Index')
        self.assertEqual(category_reference('Balanced Advantage','Hybrid'),'NIFTY 50 / Composite G-sec 50:50 monthly reference')
        rows=month_ends([(date(2026,1,2),10),(date(2026,1,31),11),(date(2026,2,28),12)])
        self.assertEqual(rows,[(date(2026,1,31),11),(date(2026,2,28),12)])
        self.assertEqual(sampled([(date(2025,12,31),9),*rows],date(2026,1,15))[0],(date(2025,12,31),9))
        hybrid=hybrid_rows([(date(2026,1,31),100),(date(2026,2,28),110)],[(date(2026,1,31),100),(date(2026,2,28),102)])
        self.assertAlmostEqual(hybrid[-1][1],1060)
