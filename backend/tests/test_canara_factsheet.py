import unittest
from app.canara_factsheet import parse_page
from app.portfolio_engine import calculate_portfolio

class CanaraTests(unittest.TestCase):
    def test_full_holdings_exclude_sector_totals_and_retain_cash_and_source_caps(self):
        page='''<h4>CANARA ROBECO SMALL CAP FUND</h4><p>(as on August 31, 2026)</p>
        <table><tr><td>BENCHMARK</td><td>Nifty Smallcap 250 TRI</td></tr>
        <tr><td>BASE EXPENSE RATIO^:</td><td>Regular Plan : 1.45% Direct Plan : 0.45%</td></tr>
        <tr><td>Month end Assets Under Management (AUM)</td><td>₹ 1,000.00 Crores</td></tr></table>
        <table><tr><th></th><th>Name of the Instruments/Issuer</th><th>Market Cap</th><th>% to NAV</th></tr>
        <tr><td></td><td><strong>Equities</strong></td><td></td><td>90.00%</td></tr>
        <tr><td></td><td><strong>Banks</strong></td><td></td><td>90.00%</td></tr>
        <tr><td></td><td>RBL Bank Ltd</td><td>S</td><td>90.00%</td></tr>
        <tr><td></td><td><strong>Money Market Instruments</strong></td><td></td><td>9.00%</td></tr>
        <tr><td></td><td>TREPS</td><td></td><td>9.00%</td></tr>
        <tr><td></td><td><strong>Net Current Assets</strong></td><td></td><td>1.00%</td></tr>
        <tr><td></td><td><strong>Grand Total ( Net Asset)</strong></td><td></td><td>100.00%</td></tr></table>'''
        parsed=parse_page(page,{'rblbanklimited':'INE000000001'})
        data=calculate_portfolio(parsed['holdings'],{'INE000000001':'Mid Cap'},'Small Cap Fund')
        self.assertEqual(parsed['holdings'][0]['isin'],'INE000000001')
        self.assertEqual(parsed['holdings'][0]['sector'],'Banks')
        self.assertEqual(data['holding_count'],3)
        self.assertAlmostEqual(sum(h['weight'] for h in data['holdings']),1)
        self.assertAlmostEqual(data['market_cap']['small'],.9)
        self.assertAlmostEqual(parsed['factsheet']['ber_by_plan']['Direct'],.0045)
        self.assertNotIn('ter',parsed['factsheet'])
        self.assertEqual(parsed['factsheet']['aum_inr'],10_000_000_000)
        with self.assertRaises(ValueError): parse_page(page.replace('August 31, 2026','August 31, 2099'))
