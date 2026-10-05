import unittest
from app.invesco_factsheet import metadata

class FactsheetTests(unittest.TestCase):
    def test_dated_column_units(self):
        result=metadata('Benchmark Index\nNIFTY Liquid Index A-I\nAAuM for the month of\nJuly, 2026: ₹ 21052.39 crores\nAuM as on\n31st July, 2026: ₹ 20723.49 crores\nYTM4 6.32%\nAverage Maturity 42 days\nMacaulay Duration 42 days\nModified Duration 42 days')
        self.assertEqual(result['official_benchmark'],'NIFTY Liquid Index A-I')
        self.assertAlmostEqual(result['aum_inr']/10_000_000,20723.49)
        self.assertAlmostEqual(result['ytm'],.0632)
        self.assertEqual(result['modified_duration'],{'value':42.,'unit':'days'})
        self.assertFalse(metadata('No key facts published'))
