import unittest
from app.axis_factsheet import parse_page

class AxisFactsheetTests(unittest.TestCase):
    def test_only_dated_metadata_is_loaded_with_explicit_units(self):
        page='''<table><tr><td>AXIS VALUE FUND (An open ended equity scheme)</td></tr>
        <tr><td></td><td>MONTHLY AVERAGE</td><td>1,833.14Cr.</td></tr>
        <tr><td></td><td>AS ON 31st August, 2026</td><td>1,879.94Cr.</td></tr>
        <tr><td></td><td>BENCHMARK</td><td>NIFTY 500 TRI</td></tr>
        <tr><td></td><td>Standard Deviation</td><td>14.97%</td></tr>
        <tr><td></td><td>Beta</td><td>0.95</td></tr>
        <tr><td></td><td>Residual Maturity*</td><td>33 days</td></tr>
        <tr><td></td><td>Small Cap:</td><td>20.27%</td></tr></table>'''
        data=parse_page(page)
        self.assertEqual(data['as_of'],'2026-08-31')
        self.assertAlmostEqual(data['aum_inr'],1879.94*10_000_000)
        self.assertAlmostEqual(data['amc_reported_metrics']['standard_deviation'],.1497)
        self.assertEqual(data['average_maturity'],{'value':33,'unit':'days'})
        self.assertNotIn('holdings',data)
        self.assertTrue(data['source_limitations'])
        partial=parse_page(page.replace('<tr><td></td><td>BENCHMARK</td><td>NIFTY 500 TRI</td></tr>',''))
        self.assertNotIn('official_benchmark',partial)
        self.assertGreater(len(partial['source_limitations']),1)
        with self.assertRaises(ValueError): parse_page(page.replace('31st August, 2026','31st August, 2099'))
