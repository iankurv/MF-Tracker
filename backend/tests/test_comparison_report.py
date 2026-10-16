import unittest
from copy import deepcopy
from datetime import date
from unittest.mock import Mock,patch
from pydantic import ValidationError
from fastapi.testclient import TestClient
from app import comparison_report as report
from app.main import app


def fund(code,value):
    return {'code':code,'name':'Fund '+code,'category_display':'Small Cap Fund','plan':'Direct','option':'Growth',
            'nav':[{'date':'2021-10-14','value':100},{'date':'2025-10-14','value':110},{'date':'2026-10-14','value':121}],
            'research_score':{'value':value,'as_of':'2026-10-14','version':'original','coverage':1,
                              'components':{'cohort':'Small Cap · Direct · Growth','family':'equity','peer_count':20,
                                            'weights':{'cost':.2,'risk':.8},'scores':{'cost':value,'risk':value},'inputs':{},'missing':[]}},
            'expense_ratio':{'value':.005,'as_of':'2026-10-01'},'research':{},'portfolio':None}


class ComparisonReportTests(unittest.TestCase):
    def setUp(self):
        self.funds=[fund('123',80),fund('456',60)]
        self.today=date(2026,10,15)
        report._cache.clear();report._last_request=0

    def evidence(self):return report.evidence(self.funds,'1y',self.today)

    def test_attributes_actual_score_gap_without_changing_scores(self):
        before=deepcopy(self.funds);data=self.evidence();pair=data['score_comparisons'][0]
        self.assertTrue(pair['comparable']);self.assertEqual(pair['score_difference'],20)
        self.assertEqual(sum(r['points_difference'] for r in pair['drivers']),20)
        self.assertEqual(self.funds,before)
        self.assertEqual(data['performance']['start'],'2025-10-14')
        self.assertAlmostEqual(data['performance']['rows'][0]['total_return'],.1)

    def test_different_cohort_date_or_formula_cannot_be_ranked(self):
        for change in ('cohort','as_of','weights'):
            with self.subTest(change=change):
                self.funds=[fund('123',80),fund('456',60)]
                s=self.funds[1]['research_score']
                if change=='cohort':s['components']['cohort']='Large Cap'
                elif change=='as_of':s['as_of']='2026-10-13'
                else:s['components']['weights']={'cost':.4,'risk':.6}
                pair=self.evidence()['score_comparisons'][0]
                self.assertFalse(pair['comparable']);self.assertIsNone(pair['score_difference'])

    def test_stale_or_unreconciled_scores_withhold_attribution(self):
        for s in ({'as_of':'2021-01-01'},{'value':99}):
            self.funds=[fund('123',80),fund('456',60)]
            self.funds[0]['research_score'].update(s)
            self.assertFalse(self.evidence()['score_comparisons'][0]['comparable'])

    def test_missing_component_is_flagged_not_assumed_poor(self):
        s=self.funds[0]['research_score'];s['components']['scores']['cost']=None;s['value']=64;s['coverage']=.8
        pair=self.evidence()['score_comparisons'][0]
        self.assertEqual(pair['score_difference'],4)
        self.assertTrue(next(d for d in pair['drivers'] if d['component']=='cost')['missing_input'])

    def test_idcw_and_insufficient_history_are_explicit(self):
        self.funds[0]['option']='IDCW'
        self.assertIn('IDCW',self.evidence()['performance']['error'])
        self.funds[0]['option']='Growth'
        self.assertIn('Insufficient',report.performance(self.funds,'10y')['error'])

    def test_invalid_or_different_month_holdings_never_become_zero_overlap(self):
        for f in self.funds:f['portfolio']={'as_of':'2026-09-30','holdings':[{'name':'A','weight':1}]}
        self.assertEqual(self.evidence()['overlap'][0]['value'],1)
        self.funds[0]['portfolio']['as_of']='2026-08-31'
        self.assertIsNone(self.evidence()['overlap'][0]['value'])
        self.funds[0]['portfolio']['as_of']='2026-09-30';self.funds[0]['portfolio']['holdings'][0]['weight']=.2
        self.assertIsNone(self.evidence()['overlap'][0]['value'])

    def test_duplicate_and_oversized_selection_rejected(self):
        for codes in (['123','123'],['123'],['1','2','3','4','5'],['123','../env']):
            with self.assertRaises(ValidationError):report.ReportRequest(codes=codes)

    def test_endpoint_loads_database_data_and_never_accepts_browser_scores(self):
        with patch('app.main.detail',side_effect=self.funds) as detail,patch('app.main.ai_report') as ai:
            response=TestClient(app).post('/api/comparison/report',json={'codes':['123','456'],'period':'1y','use_ai':False,'scores':[999,999]})
        self.assertEqual(response.status_code,200);self.assertEqual([c.args[0] for c in detail.call_args_list],['123','456']);ai.assert_not_called()
        self.assertEqual(response.json()['evidence']['funds'][0]['score']['value'],80)

    def test_no_key_never_calls_provider(self):
        with patch.dict('os.environ',{'OPENAI_API_KEY':''}),patch.object(report.httpx,'Client') as client:
            self.assertEqual(report.ai_report(self.evidence(),True)['status'],'not_configured')
        client.assert_not_called()

    def test_provider_failure_is_safe_and_retains_data_only_mode(self):
        client=Mock();client.post.side_effect=report.httpx.ConnectError('private details')
        with patch.dict('os.environ',{'OPENAI_API_KEY':'test-only'}),patch.object(report.httpx,'Client') as create:
            create.return_value.__enter__.return_value=client
            result=report.ai_report(self.evidence())
        self.assertEqual(result['status'],'unavailable');self.assertNotIn('private details',str(result))

    def test_web_opt_in_citations_and_cache_are_bound_to_evidence(self):
        client=Mock();client.post.return_value.json.return_value={'status':'completed','output':[{'type':'web_search_call'},{'type':'message','content':[{'type':'output_text','text':'Official source','annotations':[{'type':'url_citation','url':'https://www.amfiindia.com/','title':'AMFI','start_index':0,'end_index':15}]}]}]}
        with patch.dict('os.environ',{'OPENAI_API_KEY':'test-only'}),patch.object(report.httpx,'Client') as create:
            create.return_value.__enter__.return_value=client
            first=report.ai_report(self.evidence(),True);second=report.ai_report(self.evidence(),True)
            self.assertTrue(first['web_used']);self.assertTrue(second['cached']);client.post.assert_called_once()
            payload=client.post.call_args.kwargs['json'];self.assertEqual(payload['tools'],[{'type':'web_search'}]);self.assertFalse(payload['store'])
            report._last_request=0
            self.funds[0]['expense_ratio']['value']=.004
            report.ai_report(self.evidence(),False)
            self.assertNotIn('tools',client.post.call_args.kwargs['json']);self.assertEqual(client.post.call_count,2)
