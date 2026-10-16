import unittest
from datetime import date
from app.bandhan_factsheet import metadata,scheme_key
from app.portfolio_sync import bandhan_links

class BandhanFactsheetTests(unittest.TestCase):
    def test_metadata_units_and_full_benchmark(self):
        data=metadata('Benchmark: CRISIL-IBX Gilt Index -June\n2027\nNAV as on August 31, 2026\nDirect Plan -Growth Option ₹ 13.9047\nAUMas on August 31, 2026 ₹ 5,261.55 Crores\nAAUMas on August 31,\n₹ 5,297.89 Crores\n2026\nDirect Plan: BER 0.17%','Average Maturity (days): 261\nModified Duration (days): 249\nYield to Maturity (%) 5.84')
        self.assertEqual(data['official_benchmark'],'CRISIL-IBX Gilt Index -June 2027')
        wrapped=metadata('Date of Inception /\n13 September 2004\nAllotment\nNIFTY Composite Debt\nBenchmark: Index (60%) + Nifty 50\nArbitrage Index (TRI) (40%)\nNAV as on August 31, 2026','')
        self.assertEqual(wrapped['official_benchmark'],'NIFTY Composite Debt Index (60%) + Nifty 50 Arbitrage Index (TRI) (40%)')
        self.assertAlmostEqual(data['aum_inr']/10_000_000,5261.55)
        self.assertEqual(data['modified_duration'],{'value':249.,'unit':'days'})
        self.assertAlmostEqual(data['ytm'],.0584)
        self.assertNotIn('ter',data)
        self.assertEqual(scheme_key('Bandhan Large & Mid Cap Fund'),scheme_key('Bandhan Large and Mid Cap Fund'))
        self.assertEqual(scheme_key('Bandhan CRISIL IBX Gilt November 2026 Index Fund'),scheme_key('Bandhan CRISIL IBX Gilt Nov 2026 Index Fund'))
        self.assertEqual(scheme_key('Bandhan Gilt + SDL Index Fund'),scheme_key('Bandhan Gilt Plus SDL Index Fund'))
        self.assertEqual(scheme_key('Bandhan Bond Fund - Income Plan'),scheme_key('Bandhan Medium to Long Term Fund'))
        self.assertEqual(scheme_key('Bandhan Asset Allocation Fund of Funds - Moderate Plan'),scheme_key('Bandhan Multi-Asset Passive FOF'))
        self.assertEqual(scheme_key('Bandhan Fixed Term Plan Series 179'),scheme_key('BANDHAN FIXED TERM PLAN SERIES - 179 (3652 DAYS)'))
    def test_monthly_archive_pagination(self):
        calls=[]
        class Response:
            def raise_for_status(self): pass
            def __init__(self,payload): self.payload=payload
            def json(self): return self.payload
        class Client:
            def post(self,url,json):
                if json['type']=='FUNDING_INFORMATION_PORTFOLIO': return Response({'data':[]})
                calls.append(json['data'])
                if json['data']['month']=='September': return Response({'data':[],'max_pages':1})
                page=json['data']['page']
                return Response({'data':[{'acf_fields':{'disclosure_files':[{'url':f'https://example.com/aug-{page}.xlsx'}]}}],'max_pages':2})
        self.assertEqual(bandhan_links(Client(),1,date(2026,10,2)),['https://example.com/aug-1.xlsx','https://example.com/aug-2.xlsx'])
        self.assertEqual([c['page'] for c in calls],[1,1,2])
