import unittest
from unittest.mock import Mock,patch
import httpx
from app import comparison_report,gemini_report


class GeminiReportTests(unittest.TestCase):
    def setUp(self):
        comparison_report._cache.clear();comparison_report._last_request=0
        self.env=patch.dict('os.environ',{'AI_PROVIDER':'gemini','GEMINI_API_KEY':'test-secret','GEMINI_MODEL':'gemini-3.8-flash','TAVILY_API_KEY':''})
        self.env.start();self.addCleanup(self.env.stop)

    def test_config_selects_gemini_without_web_tools(self):
        config=comparison_report.config()
        self.assertEqual(config['provider'],'gemini');self.assertTrue(config['available']);self.assertFalse(config['web_available'])

    def test_success_uses_google_header_and_omits_search_tools(self):
        client=Mock();client.post.return_value.json.return_value={'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'Report'},{'text':'Private reasoning','thought':True}]}}]}
        with patch.object(gemini_report.httpx,'Client') as create:
            create.return_value.__enter__.return_value=client
            result=comparison_report.ai_report({'funds':[]})
        self.assertEqual(result['status'],'ready');self.assertFalse(result['web_used']);self.assertEqual(result['parts'],[{'text':'Report','citations':[]}])
        call=client.post.call_args
        self.assertIn('generativelanguage.googleapis.com',call.args[0]);self.assertNotIn('test-secret',call.args[0])
        self.assertEqual(call.kwargs['headers'],{'x-goog-api-key':'test-secret'})
        self.assertNotIn('tools',call.kwargs['json'])

    def test_web_search_is_rejected_without_calling_any_provider(self):
        with patch.object(gemini_report,'generate') as generate:
            self.assertEqual(comparison_report.ai_report({},True)['status'],'unsupported')
        generate.assert_not_called()

    def test_quota_limit_returns_data_only_fallback(self):
        response=httpx.Response(429,request=httpx.Request('POST','https://generativelanguage.googleapis.com'))
        with patch.object(gemini_report,'generate',side_effect=httpx.HTTPStatusError('quota',request=response.request,response=response)):
            self.assertEqual(comparison_report.ai_report({})['status'],'unavailable')

    def test_blocked_or_truncated_output_is_not_published(self):
        client=Mock();client.post.return_value.json.return_value={'candidates':[{'finishReason':'MAX_TOKENS','content':{'parts':[{'text':'partial'}]}}]}
        with patch.object(gemini_report.httpx,'Client') as create:
            create.return_value.__enter__.return_value=client
            self.assertEqual(comparison_report.ai_report({})['status'],'unavailable')

    def test_capacity_failure_explains_provider_demand_without_exposing_error(self):
        response=httpx.Response(503,request=httpx.Request('POST','https://generativelanguage.googleapis.com'))
        with patch.object(gemini_report,'generate',side_effect=httpx.HTTPStatusError('private',request=response.request,response=response)):
            result=comparison_report.ai_report({})
        self.assertEqual(result['status'],'unavailable')
        self.assertIn('high demand',result['message'])
        self.assertNotIn('private',result['message'])
