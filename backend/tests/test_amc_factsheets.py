import unittest
from app.amc_factsheets import quant_metadata,one360_metadata,jio_metadata,latest_document

class FactsheetTests(unittest.TestCase):
    def test_jio_reported_cost_duration_and_tracking_error_keep_units_and_plans(self):
        text='JioBlackRock Money Market Fund\n₹ 3,332 Cr ₹ 3,541 Cr\nMr. Vikrant Mehta Mr. Siddharth Deb\nBase Expense Ratio Benchmark\nRegular Plan - 0.30% Nifty Money Market Index A-I\nDirect Plan - 0.13%\nNAV per Unit\nData as on 31st August, 2026 Page 15'
        right='Benchmark\nNifty Money Market Index A-I\nExit Load\nNil'
        data=jio_metadata(text,right,{'Macaulay':'Macaulay Duration\n211.7 Days','Modified':'Modified Duration\n197.1 Days','YTM':'YTM\n6.86%','Portfolio':'Portfolio Turnover\n165.12%','Tracking':'Tracking Error\nDirect Plan : 0.27%\nRegular Plan : 0.13%'})
        self.assertEqual(data['as_of'],'2026-08-31');self.assertEqual(data['aum_inr'],3332*10_000_000)
        self.assertEqual(data['fund_managers'],['Mr. Vikrant Mehta','Mr. Siddharth Deb'])
        self.assertEqual(data['modified_duration'],{'value':197.1,'unit':'days'})
        self.assertEqual(data['ber_by_plan'],{'Regular':.003,'Direct':.0013});self.assertNotIn('ter',data)
        self.assertAlmostEqual(data['ytm'],.0686);self.assertAlmostEqual(data['reported_portfolio_turnover'],1.6512)
        self.assertEqual(data['reported_tracking_error_by_plan'],{'Direct':.0027,'Regular':.0013})
        self.assertEqual(jio_metadata(text,'Benchmark\nNifty Liquid Index A-I\nFor fund TER data, please visit this link.',{})['official_benchmark'],'Nifty Liquid Index A-I')
    def test_quant_metadata_is_dated_and_source_metrics_do_not_replace_ter(self):
        left='Benchmark Name: NIFTY SMALLCAP 250 TRI\nNAV (30 September 2026):\nDirect Growth 315.92\nRegular Growth 287.81\nAUM (30 September 2026): Rs. 35,572.02 Cr\nAAUM (30 September 2026): Rs. 35,868.64 Cr\nName of Fund Manager: Sandeep Tandon\nRegular Plan (%): 1.75\nDirect Plan (%): 0.93'
        data=quant_metadata(left,'Standard Deviation (%) 20.24\nBeta (NAV Based) 0.88\nSharpe Ratio 0.6\nEquity Turnover: 0.39\nMacaulay Duration (years) 0.08')
        self.assertEqual(data['as_of'],'2026-09-30')
        self.assertEqual(data['official_benchmark'],'NIFTY SMALLCAP 250 TRI')
        self.assertAlmostEqual(data['aum_inr'],35572.02*10_000_000)
        self.assertAlmostEqual(data['amc_reported_metrics']['standard_deviation'],.2024)
        self.assertEqual(data['macaulay_duration'],{'value':.08,'unit':'years'})
        self.assertNotIn('ter',data)
    def test_360_wrapped_benchmark_and_ber_are_distinct_from_ter(self):
        left='Benchmark Index CRISIL Dynamic Bond\n:\nA-III Index\nPlans Offered : Regular & Direct\nNAV as on August 31, 2026\nRegular Plan Growth : ` 24.1872\nDirect Plan Growth : ` 25.5922\nNet AUM : ` 559.62 crore\nMonthly Average AUM : ` 564.45 crore\nBase Expense Ratio*\nRegular Plan : 0.50% p.a.\nDirect Plan : 0.29% p.a.\nAnnualised Portfolio YTM : 7.52%\nMacaulay Duration : 4.39 years\nPortfolio Beta 0.91 1.00'
        data=one360_metadata(left)
        self.assertEqual(data['as_of'],'2026-08-31')
        self.assertEqual(data['official_benchmark'],'CRISIL Dynamic Bond A-III Index')
        self.assertEqual(one360_metadata('Benchmark Index :Nifty 50 Hybrid\nComposite Debt 50:50 Index\nPlans Offered :Regular & Direct')['official_benchmark'],'Nifty 50 Hybrid Composite Debt 50:50 Index')
        self.assertAlmostEqual(data['ber_by_plan']['Direct'],.0029)
        self.assertEqual(data['amc_reported_metrics'],{'portfolio_beta':.91})
        self.assertNotIn('ter',data)
    def test_latest_link_uses_published_document_not_assumed_url(self):
        page='<a href="/Admin/Factsheet/quant_Factsheet_-_September_2026.pdf">x</a><a href="/Admin/Factsheet/quant_Factsheet_October_2026.pdf">y</a>'
        self.assertTrue(latest_document(page,'quant Mutual Fund').endswith('October_2026.pdf'))
