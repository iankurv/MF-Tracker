import unittest
from datetime import date
from types import SimpleNamespace
from app.whatif import analyze, historical

class WhatIfTests(unittest.TestCase):
    def config(self):
        return dict(investment=1000000,years=5,rebalance='buy_hold',freshness_days=365,holding_limit=10,sector_limit=30,amc_limit=60,overlap_limit=40,funds=[dict(code='a',weight=50),dict(code='b',weight=50)])

    def test_same_month_weighted_exposure_and_unknown_overlap(self):
        cfg=self.config()
        funds={c:SimpleNamespace(name=c,amc=c,option='Growth') for c in ('a','b')}
        rows={'a':[(date.today(),{'holdings':[dict(name='Stock',isin='X',weight=.4,sector='Banking',market_cap='large'),dict(name='Cash',weight=.6)]})],'b':[]}
        r=analyze(cfg,funds,rows,{'a':[],'b':[]})
        self.assertEqual(r['coverage'],.5)
        self.assertEqual(r['top_10'],.2)
        self.assertIsNone(r['pairs'][0]['overlap'])
        rows['b']=[(date.today(),{'holdings':[dict(name='Stock',isin='X',weight=.2,sector='Banking',market_cap='large'),dict(name='Cash',weight=.8)]})]
        r=analyze(cfg,funds,rows,{'a':[],'b':[]})
        self.assertAlmostEqual(r['top_10'],.3)
        self.assertAlmostEqual(r['pairs'][0]['overlap'],.2)
        self.assertEqual(len(r['shared_holdings']),1)
        rows['a'][0][1]['derivative_exposures']=[dict(name='Stock Future',weight=-.3)]
        r=analyze(cfg,funds,rows,{'a':[],'b':[]})
        self.assertTrue(any('Derivatives are disclosed separately' in warning for warning in r['warnings']))

    def test_buy_hold_and_annual_rebalance(self):
        cfg=self.config()
        prices={'a':[(date(2023,1,1),100),(date(2024,1,2),200),(date(2025,1,3),100)],'b':[(date(2023,1,1),100),(date(2024,1,2),100),(date(2025,1,3),200)]}
        r=historical(cfg,prices,{'a':.5,'b':.5})
        self.assertAlmostEqual(r['total_return'],.5)
        cfg['rebalance']='annual'
        r=historical(cfg,prices,{'a':.5,'b':.5})
        self.assertAlmostEqual(r['total_return'],.875)
        self.assertIsNone(r['volatility'])

    def test_mismatched_months_are_not_compared(self):
        cfg=self.config()
        funds={c:SimpleNamespace(name=c,amc=c,option='Growth') for c in ('a','b')}
        holding={'holdings':[dict(name='Stock',isin='X',weight=.2),dict(name='Cash',weight=.8)]}
        r=analyze(cfg,funds,{'a':[(date(2026,8,31),holding)],'b':[(date(2026,9,30),holding)]},{'a':[],'b':[]})
        self.assertEqual(r['month'],'2026-09')
        self.assertEqual(r['coverage'],.5)
        self.assertIsNone(r['pairs'][0]['overlap'])

    def test_bad_import_is_unknown_not_low_overlap(self):
        cfg=self.config()
        funds={c:SimpleNamespace(name=c,amc=c,option='Growth') for c in ('a','b')}
        rows={c:[(date.today(),{'holdings':[dict(name='Stock',isin='X',weight=.01)]})] for c in ('a','b')}
        r=analyze(cfg,funds,rows,{'a':[],'b':[]})
        self.assertEqual(r['coverage'],0)
        self.assertIsNone(r['top_10'])
        self.assertIsNone(r['pairs'][0]['overlap'])
        self.assertTrue(any('Invalid disclosure' in warning for warning in r['warnings']))

if __name__=='__main__': unittest.main()
