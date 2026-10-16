import unittest
from datetime import date
from app.research_metrics import calculate_research

class ResearchMetricsTests(unittest.TestCase):
    def test_monthly_risk_and_rolling_metrics(self):
        fund=[]; benchmark=[]; fv=bv=100
        for index in range(49):
            year,month=2022+index//12,index%12+1
            fund.append((date(year,month,28),fv));benchmark.append((date(year,month,28),bv))
            fv*=1.015 if index%2==0 else .995
            bv*=1.01 if index%2==0 else .99
        result=calculate_research(fund,benchmark)
        self.assertGreater(result['upside_capture'],1)
        self.assertLess(result['downside_capture'],1)
        self.assertIsNotNone(result['sharpe'])
        self.assertIsNotNone(result['alpha'])
        self.assertGreaterEqual(result['rolling_1y']['observations'],36)

    def test_short_history_withholds_annualized_risk_metrics(self):
        rows=[(date(2026,1,1),100),(date(2026,2,1),90)]
        result=calculate_research(rows,rows)
        self.assertIsNone(result['sharpe'])
        self.assertAlmostEqual(result['max_drawdown'],-.1)

    def test_rolling_multi_year_distributions(self):
        fund=[]; benchmark=[]; fv=bv=100
        for index in range(73):
            year,month=2020+index//12,index%12+1
            fund.append((date(year,month,28),fv)); benchmark.append((date(year,month,28),bv))
            fv*=1.02; bv*=1.01
        result=calculate_research(fund,benchmark)
        for horizon in ('rolling_3y','rolling_5y'):
            rolling=result[horizon]
            self.assertIsNotNone(rolling)
            self.assertGreater(rolling['observations'],0)
            self.assertGreater(rolling['excess']['average'],0)
            self.assertEqual(rolling['consistency'],1)
            self.assertEqual(rolling['beat_rate'],1)

if __name__=='__main__': unittest.main()
