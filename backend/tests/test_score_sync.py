import unittest
from app.active_equity import canonical_category,canonical_plan
from app.score_sync import score_rows,ter_rows

class Response:
    def __init__(self,page): self.page=page
    def raise_for_status(self): pass
    def json(self): return {'data':[self.page],'meta':{'pageCount':2}}
class Client:
    def get(self,url,params): return Response(params['page'])

class ActiveEquityScoreTests(unittest.TestCase):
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

    def test_missing_cost_withholds_score(self):
        rows=[{'code':str(index),'category':'Small Cap Fund','plan':'Direct','beat_rate':index,'rolling_excess':index,'sortino':index,'drawdown':index,'downside_capture':10-index,'standard_deviation':10-index,'alpha':index,'ter':None if index==0 else 10-index,'raw':{'monthly_observations':60}} for index in range(11)]
        self.assertIsNone(score_rows(rows)[0]['value'])

    def test_passive_scores_and_debt_waits_for_disclosures(self):
        passive=[{'code':str(index),'family':'passive','category':'Equity Funds','plan':'Direct','option':'Growth','tracking_difference':index,'tracking_error':10-index,'beta_fit':index,'ter':10-index,'raw':{'monthly_observations':60}} for index in range(10)]
        debt=[{'code':'d'+str(index),'family':'debt','category':'Corporate Bond Fund','plan':'Direct','option':'Growth','sortino':index,'drawdown':index,'standard_deviation':10-index,'ter':10-index,'raw':{'monthly_observations':60}} for index in range(10)]
        self.assertIsNotNone(score_rows(passive)[0]['value'])
        self.assertAlmostEqual(score_rows(passive)[0]['coverage'],.8)
        self.assertIsNone(score_rows(debt)[0]['value'])

if __name__=='__main__': unittest.main()
