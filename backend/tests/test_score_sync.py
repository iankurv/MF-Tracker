import unittest
from app.active_equity import canonical_category,canonical_plan,is_growth,is_active_equity
from app.score_sync import score_rows,shortlist_evidence,ter_rows,ter_category
from types import SimpleNamespace

class Response:
    def __init__(self,page): self.page=page
    def raise_for_status(self): pass
    def json(self): return {'data':[self.page],'meta':{'pageCount':2}}
class Client:
    def get(self,url,params): return Response(params['page'])

class ActiveEquityScoreTests(unittest.TestCase):
    def test_cumulative_is_growth_but_distribution_options_are_excluded(self):
        for option in ('Cumulative','Cumulative Option','GROWTH','Growth Option'):
            self.assertTrue(is_growth(option))
            f=SimpleNamespace(name='Example',segment='Equity',category='Open Ended Schemes(Equity Scheme - Sectoral/ Thematic)',plan='Direct Plan',option=option)
            self.assertTrue(is_active_equity(f))
        for option in ('IDCW','Dividend','Cumulative IDCW','Growth Dividend',''):
            self.assertFalse(is_growth(option))
    def test_ter_category_preserves_small_and_short(self):
        self.assertEqual(ter_category('Equity Scheme - Small Cap Fund'),ter_category('Equity Schemes - Small Cap Fund'))
        self.assertEqual(ter_category('Debt Scheme - Short Duration Fund'),'debtschemeshortdurationfund')
        self.assertEqual(ter_category('Income/Debt Oriented Schemes - Ultra Short to Short Term Fund'),ter_category('Debt Scheme - Low Duration Fund'))
        self.assertEqual(ter_category('Income/Debt Oriented Schemes - Banking and PSU Debt Fund'),ter_category('Debt Scheme - Banking and PSU Fund'))
    def test_ter_pagination(self):
        self.assertEqual(ter_rows(Client(),{}),[1,2])
    def test_canonical_peer_identity(self):
        self.assertEqual(canonical_category('Open Ended Schemes(Equity Schemes - Small Cap Fund)'),'Small Cap Fund')
        self.assertEqual(canonical_plan('Direct Plan','Example Fund'),'Direct')
        self.assertIsNone(canonical_category('Open Ended Schemes(Index Funds - Equity Funds)'))

    def test_scores_only_inside_same_category_plan_and_option(self):
        rows=[]
        for index in range(10):
            rows.append({'code':str(index),'category':'Small Cap Fund','plan':'Direct','beat_rate':index,'rolling_excess':index,'sortino':index,'drawdown':index,'downside_capture':10-index,'standard_deviation':10-index,'alpha':index,'ter':10-index,'raw':{'monthly_observations':60}})
        scored=score_rows(rows)
        self.assertGreater(scored[-1]['value'],scored[0]['value'])
        self.assertAlmostEqual(scored[-1]['coverage'],.9)
        self.assertIn('portfolio_stewardship',scored[-1]['missing'])

    def test_short_history_does_not_enter_peer_ranks(self):
        rows=[{'code':str(index),'category':'Small Cap Fund','plan':'Direct','beat_rate':index,'rolling_excess':index,'sortino':index,'drawdown':index,'downside_capture':10-index,'standard_deviation':10-index,'alpha':index,'ter':10-index,'raw':{'monthly_observations':60 if index<10 else 35}} for index in range(11)]
        scored=score_rows(rows)
        self.assertEqual(scored[-1]['peer_count'],10)
        self.assertIsNone(scored[-1]['value'])
        self.assertEqual(scored[-1]['unavailable_reasons'],['Needs 36 aligned monthly returns; 35 are available.'])

    def test_missing_cost_withholds_score(self):
        rows=[{'code':str(index),'category':'Small Cap Fund','plan':'Direct','beat_rate':index,'rolling_excess':index,'sortino':index,'drawdown':index,'downside_capture':10-index,'standard_deviation':10-index,'alpha':index,'ter':None if index==0 else 10-index,'raw':{'monthly_observations':60}} for index in range(11)]
        self.assertIsNone(score_rows(rows)[0]['value'])

    def test_stale_navs_do_not_enter_current_peer_ranks(self):
        rows=[{'code':str(index),'category':'Sectoral/Thematic','plan':'Direct','beat_rate':index,'rolling_excess':index,'sortino':index,'drawdown':index,'downside_capture':10-index,'standard_deviation':10-index,'alpha':index,'ter':10-index,'raw':{'monthly_observations':60,'nav_current':index<10,'nav_end':'2025-03-21' if index==10 else '2026-10-01'}} for index in range(11)]
        scores=score_rows(rows)
        self.assertEqual(scores[-1]['peer_count'],10);self.assertIsNone(scores[-1]['value'])
        self.assertIn('Latest NAV is stale (2025-03-21)',scores[-1]['unavailable_reasons'][0])

    def test_passive_scores_and_debt_waits_for_disclosures(self):
        passive=[{'code':str(index),'family':'passive','category':'Equity Funds','plan':'Direct','option':'Growth','tracking_difference':index,'tracking_error':10-index,'beta_fit':index,'ter':10-index,'raw':{'monthly_observations':60}} for index in range(10)]
        debt=[{'code':'d'+str(index),'family':'debt','category':'Corporate Bond Fund','plan':'Direct','option':'Growth','sortino':index,'drawdown':index,'standard_deviation':10-index,'ter':10-index,'raw':{'monthly_observations':60}} for index in range(10)]
        self.assertIsNotNone(score_rows(passive)[0]['value'])
        self.assertAlmostEqual(score_rows(passive)[0]['coverage'],.8)
        self.assertIsNone(score_rows(debt)[0]['value'])

    def test_shortlist_evidence_keeps_category_reference_provisional(self):
        score=SimpleNamespace(value=82.5,coverage=1,components={'peer_count':18,'inputs':{'monthly_observations':60,'ter_as_of':'2026-09-18','portfolio_as_of':'2026-08-31','reference':'NIFTY 500 TRI','reference_verified':False}})
        result=shortlist_evidence(score)
        self.assertTrue(result['qualified'])
        self.assertEqual(result['confidence'],'medium')
        self.assertFalse(result['gates']['verified_benchmark'])

if __name__=='__main__': unittest.main()
