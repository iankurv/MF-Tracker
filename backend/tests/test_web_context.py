import unittest
from unittest.mock import Mock,patch
import httpx
from app import comparison_report,web_context


class WebContextTests(unittest.TestCase):
    def setUp(self):
        comparison_report._cache.clear();comparison_report._last_request=0
        self.env=patch.dict('os.environ',{'AI_PROVIDER':'gemini','GEMINI_API_KEY':'test','TAVILY_API_KEY':'test-search','GEMINI_MODEL':'gemini-3.8-flash'})
        self.env.start();self.addCleanup(self.env.stop)

    def test_search_is_basic_bounded_and_ignores_unsafe_urls(self):
        client=Mock();client.post.return_value.json.return_value={'results':[{'url':'https://example.test/fund','title':'Fund','content':'A'*5000},{'url':'javascript:alert(1)'},{'url':'https://example.test/fund'}]}
        with patch.object(web_context.httpx,'Client') as create:
            create.return_value.__enter__.return_value=client
            sources=web_context.search({'funds':[{'code':'1','name':'Example'}]})
        self.assertEqual(len(sources),1);self.assertEqual(len(sources[0]['snippet']),2000)
        payload=client.post.call_args.kwargs['json'];self.assertEqual(payload['search_depth'],'basic');self.assertFalse(payload['auto_parameters'])

    def test_only_known_source_markers_become_citations(self):
        source={'id':1,'url':'https://example.test/','title':'Source'}
        parts=web_context.cite([{'text':'₹100 [web:1], invalid [web:9]','citations':[]}],[source])
        self.assertEqual(len(parts[0]['citations']),1)
        c=parts[0]['citations'][0];self.assertEqual(parts[0]['text'][c['start_index']:c['end_index']],'[web:1]')

    def test_gemini_uses_retrieved_context_and_keeps_numeric_evidence(self):
        sources=[{'id':1,'url':'https://example.test/','title':'Source','snippet':'Untrusted context','retrieved_at':'today'}]
        with patch('app.web_context.search',return_value=sources),patch('app.gemini_report.generate',return_value=[{'text':'Context [web:1]','citations':[]}]) as generate:
            result=comparison_report.ai_report({'funds':[],'original_score':77},True)
        self.assertEqual(result['status'],'ready');self.assertTrue(result['web_used'])
        self.assertEqual(generate.call_args.args[0]['original_score'],77)
        self.assertTrue(result['parts'][0]['citations']);self.assertNotIn('snippet',result['web_sources'][0])

    def test_search_quota_failure_still_generates_database_commentary(self):
        with patch('app.web_context.search',side_effect=httpx.ConnectError('offline')),patch('app.gemini_report.generate',return_value=[{'text':'Database only','citations':[]}]) as generate:
            result=comparison_report.ai_report({'funds':[]},True)
        self.assertEqual(result['status'],'ready');self.assertFalse(result['web_used']);self.assertTrue(result['web_notice'])
        self.assertNotIn('web_context',generate.call_args.args[0])
