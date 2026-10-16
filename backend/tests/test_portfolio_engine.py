import unittest
from datetime import date
from io import BytesIO
from zipfile import ZipFile
from openpyxl import Workbook
from app.portfolio_engine import base_scheme_name, calculate_portfolio, parse_market_caps, parse_portfolio_xlsx, portfolio_history, portfolio_overlap
from app.portfolio_sync import bajaj_links,boi_links,bandhan_links,equity_workbook_links,hdfc_links,icici_links,invesco_links,jio_links,latest_links,mirae_links,motilal_links,one360_links,portfolio_sources,portfolio_tables,quant_links,quant_scheme_name,sbi_links,tata_links,workbook_links


class PortfolioEngineTests(unittest.TestCase):
    def test_jio_public_month_selector_and_etf_heading(self):
        import httpx,json
        requests=[]
        def respond(request):
            if request.method=='GET':
                if str(request.url).endswith('.js'): return httpx.Response(200,text='(0,v.createServerReference)("abc123",v.callServer,void 0,v.findSourceMapURL,"getDisclosureL3Data")')
                return httpx.Response(200,text='<script src="/_next/static/chunks/statutory-disclosure/page-new.js"></script>')
            body=json.loads(request.content);requests.append(body)
            self.assertEqual(request.headers['Next-Action'],'abc123')
            rows=[dict(title='JioBlackRock Mutual Fund-Monthly-Portfolio-31-03-2026',year='FI2025-2026',month='March',file={'ext':'.xlsx','url':'https://example.com/all.xlsx'}),dict(title='JioBlackRock Example Fund',year='FI2025-2026',month='March',file={'ext':'.xlsx','url':'https://example.com/individual.xlsx'})] if body[1]['month']=='March' else []
            return httpx.Response(200,text='0:{"a":"$@1"}\n1:'+json.dumps({'data':rows},separators=(',',':'))+'\n')
        with httpx.Client(transport=httpx.MockTransport(respond)) as client:
            self.assertEqual(jio_links(client,2,now=date(2026,5,1)),['https://example.com/all.xlsx'])
        self.assertEqual([r[1] for r in requests],[{'year':'FI2026-2027','month':'April'},{'year':'FI2025-2026','month':'March'}])
        workbook=Workbook();sheet=workbook.active;sheet.title='NIFTYJBLK'
        sheet.append(['JioBlackRock Nifty 50 ETF']);sheet.append(['Monthly Portfolio Statement as on August 31, 2026'])
        sheet.append(['Name of Instrument','ISIN','Industry','% to Net Assets']);sheet.append(['Company','INE000000001','Banks',100])
        content=BytesIO();workbook.save(content)
        parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'JioBlackRock Nifty 50 ETF');self.assertEqual(parsed['as_of'],date(2026,8,31))

    def test_monthly_links_keep_compact_numeric_and_unknown_dates(self):
        page='"Abakkus_MONTHLY_PORTFOLIO_31_08_2026.xlsx" "/uploads/Monthly_Portfolio_Jun26_30_Jun_hash.xls" "/uploads/Monthly_Portfolio_31_08_2026_hash.xlsx" "/uploads/Monthly_Portfolio_current.xlsx" "/uploads/Monthly_Portfolio_Overlap_31_08_2026.xlsx"'
        links=workbook_links('https://example.com/',page,1)
        self.assertEqual(links,['https://example.com/uploads/Monthly_Portfolio_31_08_2026_hash.xlsx','https://example.com/uploads/Monthly_Portfolio_current.xlsx'])
        self.assertIn('https://example.com/Monthly%20Portfolio%20Sept2025.xlsx',workbook_links('https://example.com/','<a href="Monthly%20Portfolio%20Sept2025.xlsx">x</a>',1))
    def test_focused_mandate_counts_stocks_excluding_cash(self):
        from app.portfolio_engine import mandate_result
        stocks=[{'name':str(i),'market_cap':'Large Cap'} for i in range(30)]
        self.assertEqual(mandate_result('Focused Fund',{},1,stocks+[{'name':'Triparty Repo'}])['status'],'aligned')
        self.assertEqual(mandate_result('Focused Fund',{},1,stocks+[{'name':'Other equity','market_cap':'Mid Cap'}])['status'],'outside')
        self.assertEqual(mandate_result('Focused Fund',{},1,stocks+[{'name':'Unclassified company'}])['status'],'insufficient_data')
    def test_management_heading_and_trailing_subtotals_are_excluded(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append(['(Investment Manager for Example Mutual Fund)']);sheet.append(['Example Focused Fund'])
        sheet.append(['An open ended equity scheme']);sheet.append(['MONTHLY PORTFOLIO STATEMENT AS ON AUGUST 31, 2026'])
        sheet.append(['Name of Instrument','ISIN','Industry','% to NAV'])
        for name,isin,weight in [('A Ltd','INE000000001',90),('EQUITY & EQUITY RELATED TOTAL',None,90),('Cash',None,10),('PORTFOLIO TOTAL',None,100),('NET ASSETS',None,100),('Footnote',None,100)]: sheet.append([name,isin,'Banks',weight])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'Example Focused Fund')
        self.assertEqual(base_scheme_name('Axis ELSS - Tax Saver Fund'),base_scheme_name('AXIS ELSS TAX SAVER FUND'))
        self.assertEqual(parsed['as_of'],date(2026,8,31))
        from app.portfolio_engine import _day
        self.assertEqual(_day(['Portfolio as on 31st August 2026']),date(2026,8,31))
        self.assertEqual(len(parsed['holdings']),2)
        self.assertAlmostEqual(sum(h['weight'] for h in parsed['holdings']),1)
    def test_tata_hedging_notionals_are_separate_from_assets(self):
        workbook=Workbook();sheet=workbook.active;sheet.append(['Tata Example Fund']);sheet.append(['Portfolio as on 31-Aug-2026'])
        sheet.append(['Name of Instrument','ISIN','Industry','% to NAV'])
        for name,isin,w in [('A Ltd','INE000000001',80),('A Ltd^','INE000000001',-50),('Debt^^','INE000000002',10),('IRS - SW202604170000011','IRSSWAP11372',30),('Repo',None,20),('Net Current Assets',None,-10),('NET ASSETS',None,100)]: sheet.append([name,isin,'Banks',w])
        sheet.append(['^ Hedging positions through futures as on 31-Aug-2026'])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertAlmostEqual(sum(h['weight'] for h in parsed['holdings']),1)
        self.assertEqual(len(parsed['derivative_exposures']),2)
        self.assertIn('Debt^^',[h['name'] for h in parsed['holdings']])
    def test_monthly_statement_title_contains_scheme_and_reporting_period(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append(['MONTHLY PORTFOLIO STATEMENT OF ZERODHA EXAMPLE ETF FOR AUGUST 2026'])
        sheet.append(['Name of Instrument','ISIN','Industry','% to NAV']);sheet.append(['Company','INE000000001','Banks',1]);sheet.cell(3,4).number_format='0.00%'
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'ZERODHA EXAMPLE ETF');self.assertEqual(parsed['as_of'],date(2026,8,31))
    def test_boi_and_bajaj_public_download_selectors(self):
        import httpx,json
        requests=[]
        def respond(request):
            requests.append(request)
            if 'boimf' in str(request.url):
                return httpx.Response(200,json={'d':json.dumps({'Documents':[{'FolderUrl':'https://www.boimf.in/monthly-portfolio-31-August-2026.xlsx'}]})})
            if request.method=='GET': return httpx.Response(200,text='var bajajDownloads = {"ajaxUrl":"https://www.bajajamc.com/ajax","nonce":"public"}; Monthly Portfolio</span><select data-section-id="757">')
            from urllib.parse import parse_qs
            values=parse_qs(request.content.decode())
            if values['action']==['bajaj_get_downloads']: data={'html':'<a href="https://example.com/Monthly-Portfolio-31-Aug-2026.xlsx">x</a>'}
            elif values['filter_for']==['years']: data={'options':[{'value':'2026-27'}]}
            else: data={'options':[{'value':'April'},{'value':'August'}]}
            return httpx.Response(200,json={'success':True,'data':data})
        with httpx.Client(transport=httpx.MockTransport(respond)) as client:
            self.assertEqual(boi_links(client,1),['https://www.boimf.in/monthly-portfolio-31-August-2026.xlsx'])
            self.assertEqual(bajaj_links(client,1),['https://example.com/Monthly-Portfolio-31-Aug-2026.xlsx'])
        self.assertIn('month=August',requests[-1].content.decode())
    def test_zerodha_hedges_do_not_remove_net_payables(self):
        workbook=Workbook();sheet=workbook.active;sheet.append(['MONTHLY PORTFOLIO STATEMENT OF ZERODHA ARBITRAGE FUND FOR AUGUST 2026'])
        sheet.append(['Name of Instrument','ISIN','Industry','% to NAV'])
        for name,isin,w in [('Company','INE000000001',80),('Futures',None,None),('Company 29/09/2026',None,-80),('Repo',None,30),('Net Receivable / Payable',None,-10),('GRAND TOTAL (AUM)',None,100)]:sheet.append([name,isin,'Banks',w])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertAlmostEqual(sum(h['weight'] for h in parsed['holdings']),1)
        self.assertEqual(len(parsed['derivative_exposures']),1)
        self.assertIn('Net Receivable / Payable',[h['name'] for h in parsed['holdings']])
    def test_fund_heading_and_separate_industry_and_rating_columns(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append(['quant Mutual Fund']);sheet.append(['quant Example Fund'])
        sheet.append(['An open ended equity scheme investing in listed companies'])
        sheet.append(['Portfolio as on 31-Aug-2026'])
        sheet.append(['ISIN','Name of Instrument','RATING','INDUSTRY','% to NAV'])
        sheet.append(['INE000000001','Company','AA+','Banks',100])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'quant Example Fund')
        self.assertEqual(parsed['holdings'][0]['sector'],'Banks')
        self.assertEqual(parsed['holdings'][0]['rating'],'AA+')
    def test_bandhan_futures_are_not_assets_and_cash_is_not_double_counted(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append(['Bandhan Example Fund']);sheet.append(['Portfolio as on 31-Aug-2026'])
        sheet.append(['Name of Instrument','ISIN','Industry / Rating','% to NAV'])
        for name,weight in [('Example Ltd',.80),('Example September Future',-.5),('Cash Margin - CCIL',.01),('Cash Margin - Derivatives',.2),('Net Receivables/Payables',-.01),('Net Current Assets',.19),('(5) Total outstanding exposure in derivatives',.5),('GRAND TOTAL',1)]:
            sheet.append([name,'INE000000001' if name=='Example Ltd' else None,'Banks',weight]);sheet.cell(sheet.max_row,4).number_format='0.00%'
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertAlmostEqual(sum(h['weight'] for h in parsed['holdings']),1)
        self.assertEqual(len(parsed['derivative_exposures']),1)
        self.assertAlmostEqual(parsed['derivative_exposures'][0]['weight'],-.5)
        sheet.cell(1,1).value='Bandhan Silver ETF FOF';sheet.title='IDF320'
        content=BytesIO();workbook.save(content)
        self.assertEqual(parse_portfolio_xlsx(content.getvalue())[0]['scheme_name'],'Bandhan Silver ETF FOF')
    def test_native_percent_units_and_liabilities(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append(['Example Fund']);sheet.append(['Portfolio as on 31-Aug-2026'])
        sheet.append(['Name of Instrument','ISIN','Industry / Rating','% to NAV'])
        for name,weight in [('Equity & Equity Related Instruments',.9),('Example Ltd',.9),('Sub Total',.9),('Triparty Repo',.2),('Net Current Assets',-.1)]:
            sheet.append([name,'INE000000001' if name=='Example Ltd' else None,'Banks',weight]);sheet.cell(sheet.max_row,4).number_format='0.00%'
        sheet.append(['GRAND TOTAL',None,None,1])
        sheet.append(['Derivative disclosure duplicate',None,'Banks',.9])
        content=BytesIO();workbook.save(content)
        parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(len(parsed['holdings']),3)
        self.assertAlmostEqual(sum(h['weight'] for h in parsed['holdings']),1)
        self.assertAlmostEqual(parsed['holdings'][0]['weight'],.9)
    def test_calculates_concentration_sectors_caps_and_mandate(self):
        holdings=[
            {'name':'A','isin':'INE000000001','sector':'Banks','weight':.40},
            {'name':'B','isin':'INE000000002','sector':'Banks','weight':.30},
            {'name':'C','isin':'INE000000003','sector':'Software','weight':.20},
            {'name':'Cash','isin':None,'sector':'Cash','weight':.10},
        ]
        result=calculate_portfolio(holdings,{'INE000000001':'Large Cap','INE000000002':'Large Cap','INE000000003':'Mid Cap'},'Equity Scheme - Large Cap Fund')
        self.assertAlmostEqual(result['top_5'],1)
        self.assertAlmostEqual(result['top_sector']['weight'],.7)
        self.assertNotIn('Cash',[row['name'] for row in result['sectors']])
        self.assertAlmostEqual(result['market_cap']['large'],.7)
        self.assertEqual(result['mandate']['status'],'outside')

    def test_calculates_portfolio_change_and_overlap(self):
        first=calculate_portfolio([{'name':'A','isin':'INE000000001','sector':'Banks','weight':.6},{'name':'B','isin':'INE000000002','sector':'Software','weight':.4}],{'INE000000001':'Large Cap','INE000000002':'Mid Cap'},'Large Cap Fund')
        second=calculate_portfolio([{'name':'A','isin':'INE000000001','sector':'Banks','weight':.4},{'name':'C','isin':'INE000000003','sector':'Auto','weight':.6}],{'INE000000001':'Large Cap','INE000000003':'Small Cap'},'Large Cap Fund')
        first['as_of']='2026-07-31';second['as_of']='2026-08-31'
        history=portfolio_history([second,first])
        self.assertAlmostEqual(portfolio_overlap(first['holdings'],second['holdings']),.4)
        self.assertAlmostEqual(history['holding_turnover_proxy'],.6)
        self.assertAlmostEqual(history['sector_drift'],.6)
        self.assertEqual(history['snapshots'],2)
        invalid=dict(first,holdings=[{'name':'Bad subtotal','weight':2}])
        self.assertEqual(portfolio_history([first,second,invalid])['excluded_invalid_snapshots'],1)

    def test_parses_portfolio_and_market_cap_workbooks(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append([None,'Example Large Cap Fund']);sheet.append([None,'Portfolio as on 31-AUG-2026'])
        sheet.append([None,'Name of Instrument','ISIN','Industry / Rating','% to NAV'])
        sheet.append([None,'Example Ltd','INE000000001','Banks',8.5])
        sheet.append([None,'Subtotal',None,None,100])
        sheet.append([None,'Sub Total',None,None,100])
        sheet.append([None,'Grand Total',None,None,100])
        content=BytesIO();workbook.save(content)
        parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['as_of'],date(2026,8,31));self.assertEqual(len(parsed['holdings']),1);self.assertAlmostEqual(parsed['holdings'][0]['weight'],.085)

        workbook=Workbook();sheet=workbook.active;sheet.title='HDFCEQ'
        sheet.append(['HDFC Flexi Cap Fund (An open ended equity scheme investing across market caps)']);sheet.append(['Portfolio as on 31-Aug-2026'])
        sheet.append([]);sheet.append(['ISIN','Name Of the Instrument','Industry /Rating','% to NAV']);sheet.append(['INE000000001','Example Ltd','Banks',8.5])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'HDFC Flexi Cap Fund')
        bundle=BytesIO()
        with ZipFile(bundle,'w') as archive: archive.writestr('portfolio.xlsx',content.getvalue())
        self.assertEqual(portfolio_tables(bundle.getvalue())[0]['scheme_name'],'HDFC Flexi Cap Fund')

        workbook=Workbook();sheet=workbook.active
        for code,name in ((1,'First Fund'),(2,'Second Fund')):
            sheet.append([f'SCHEME CODE{code}STARTS']);sheet.append([f'SCHEME: {name}']);sheet.append(['AS OF 31/08/2026'])
            sheet.append(['Name of the Instrument','Rating/Industry','% to NAV','ISIN']);sheet.append(['Example Ltd','Banks',5,'INE000000001']);sheet.append([f'SCHEME CODE{code}ENDS'])
        content=BytesIO();workbook.save(content)
        parsed=parse_portfolio_xlsx(content.getvalue())
        self.assertEqual([row['scheme_name'] for row in parsed],['First Fund','Second Fund']);self.assertAlmostEqual(parsed[0]['holdings'][0]['weight'],.05)

        workbook=Workbook();sheet=workbook.active
        sheet.append(['Company','ISIN','Categorization as per SEBI circular'])
        sheet.append(['Example Ltd','INE000000001','Large Cap'])
        content=BytesIO();workbook.save(content)
        self.assertEqual(parse_market_caps(content.getvalue())['INE000000001'],'Large Cap')

        workbook=Workbook();sheet=workbook.active
        sheet.append([None,'ICICI Prudential Mutual Fund']);sheet.append([None,'ICICI Prudential Small Cap Fund'])
        sheet.append([None,'Portfolio as on Aug 31, 2026'])
        sheet.append([None,'Company/Issuer/Instrument Name','ISIN','Coupon','Industry/Rating','Quantity','Exposure','% to Nav'])
        sheet.append([None,'Example Ltd','INE000000001','','Banks',100,10,.085])
        content=BytesIO();workbook.save(content)
        parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'ICICI Prudential Small Cap Fund');self.assertEqual(parsed['as_of'],date(2026,8,31));self.assertAlmostEqual(parsed['holdings'][0]['weight'],.085)

        workbook=Workbook();sheet=workbook.active
        sheet.append([None,None,'SCHEME NAME :','SBI Large Cap Fund']);sheet.append([None,None,'PORTFOLIO STATEMENT AS ON :',date(2026,8,31)])
        sheet.append([None,None,'Name of the Instrument / Issuer','ISIN','Rating / Industry','Quantity','Market value','% to AUM'])
        sheet.append([None,None,'Example Ltd','INE000000001','Banks',100,10,8.5])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'SBI Large Cap Fund');self.assertEqual(parsed['as_of'],date(2026,8,31));self.assertEqual(parsed['holdings'][0]['sector'],'Banks')

        workbook=Workbook();sheet=workbook.active
        sheet.append(['Index','Tata Large Cap Fund']);sheet.append([None,'Scheme Risk-O-Meter']);sheet.append([None,'Portfolio as on 31-08-26'])
        sheet.append([None,'NAME OF THE INSTRUMENT','INDUSTRY','ISIN CODE','% to NAV']);sheet.append([None,'Example Ltd','Banks','INE000000001',8.5])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['scheme_name'],'Tata Large Cap Fund');self.assertEqual(parsed['as_of'],date(2026,8,31));self.assertEqual(parsed['holdings'][0]['sector'],'Banks')

        workbook=Workbook();sheet=workbook.active
        sheet.append(['Commodity Fund']);sheet.append(['Portfolio as on August 31, 2026'])
        sheet.append(['Name of the Instrument','ISIN','Industry / Rating','% to Net Assets']);sheet.append(['Silver 999 Bar',None,'Commodities',100.03])
        content=BytesIO();workbook.save(content);parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertIsNone(parsed['holdings'][0]['isin']);self.assertAlmostEqual(parsed['holdings'][0]['weight'],1.0003)

    def test_source_discovery_and_plan_name_matching(self):
        page='<a href="/2026/Fund_August_31_2026.xlsx">a</a><a href="/2026/Fund_July_31_2026.xlsx">b</a>'
        day,links=latest_links(page)
        self.assertEqual(day,date(2026,8,31));self.assertEqual(len(links),1)
        self.assertEqual(base_scheme_name('Example Fund - Direct Plan - Growth'),base_scheme_name('Example Fund'))
        self.assertEqual(base_scheme_name('Bank Of India Manufacturing and Infrastructure Fund'),base_scheme_name('BANK OF INDIA MANUFACTURING & INFRASTRUCTURE FUND'))
        self.assertEqual(base_scheme_name('Example Fund - An Open Ended Equity Scheme investing in stocks'),base_scheme_name('Example Fund'))
        directory=r'{\"mf_name\":\"Example Mutual Fund\",\"amc_monthly_portfolio_disclosure\":\"https://example.com/portfolio\"}'
        self.assertEqual(portfolio_sources(directory),[('Example Mutual Fund','https://example.com/portfolio')])
        links=workbook_links('https://example.com/portfolio','<a href="monthly-31-Jul-26.xlsx">old</a><a href="monthly-31-Aug-26.xlsx">new</a>')
        self.assertEqual(links,['https://example.com/monthly-31-Jul-26.xlsx','https://example.com/monthly-31-Aug-26.xlsx'])
        class Fund: name='HDFC Flexi Cap Fund'
        Fund.amc='HDFC Mutual Fund'
        self.assertEqual(hdfc_links([Fund()],1,date(2026,9,27)),['https://files.hdfcfund.com/s3fs-public/2026-09/Monthly%20HDFC%20Flexi%20Cap%20Fund%20-%2031%20August%202026.xlsx'])
        many=['https://example.com/debt-'+str(i)+'.xlsx' for i in range(30)]+['https://example.com/hdfc-flexicap.xlsx']
        self.assertEqual(equity_workbook_links(many,[Fund()]),['https://example.com/hdfc-flexicap.xlsx'])
        self.assertEqual(mirae_links({'Data':[{'PublishDate':'/Date(1)/','URL':'/old.xlsx'},{'PublishDate':'/Date(2)/','URL':'/new.xlsx'}]}),['https://www.miraeassetmf.co.in/new.xlsx','https://www.miraeassetmf.co.in/old.xlsx'])
        one360=r'{\"fileName\":\"Aug\",\"fileUrl\":\"https://example.com/IN_MF_MONTHLY_PORTFOLIO_Aug2026.xls\"},{\"fileName\":\"Jul\",\"fileUrl\":\"https://example.com/IN_MF_MONTHLY_PORTFOLIO_July2026.xls\"}'
        self.assertEqual(one360_links(one360,1),['https://example.com/IN_MF_MONTHLY_PORTFOLIO_Aug2026.xls'])
        self.assertEqual(one360_links(r'{"fileName":"Sep","fileUrl":"https://example.com/IN_MF_MONTHLY_PORTFOLIO_Sept2025.xls"}',1),['https://example.com/IN_MF_MONTHLY_PORTFOLIO_Sept2025.xls'])

        class Response:
            def __init__(self,data): self.data=data
            def raise_for_status(self): pass
            def json(self): return self.data
        class Client:
            def get(self,*args,**kwargs): return Response({'success':{'data':[{'title':{'code':'OTHERS'},'subCategory':[{'id':'monthly','title':{'text':'Monthly Portfolio Disclosures'}}]}]}})
            def post(self,*args,**kwargs): return Response({'success':{'data':{'files':[{'url':'/old.zip','applicableMonth':1},{'url':'/latest.zip','applicableMonth':2}]}}})
        self.assertEqual(icici_links(Client()),['https://www.icicipruamc.com/blob/latest.zip'])

        class WorkbookResponse(Response):
            text='<a href="https://example.com/all-schemes-monthly-portfolio.xlsx">all</a>'
        class SBIClient:
            def post(self,*args,**kwargs): return WorkbookResponse(None)
        self.assertEqual(sbi_links(SBIClient()),['https://example.com/all-schemes-monthly-portfolio.xlsx'])

        class TataResponse(Response):
            text='"https://example.com/Monthly%20Portfolio%20as%20on%2031st%20July%202026.xlsx" "https://example.com/Monthly%20Portfolio%20as%20on%2031st%20August%202026.xlsx"'
        class TataClient:
            def get(self,*args,**kwargs): return TataResponse(None)
        self.assertEqual(tata_links(TataClient()),['https://example.com/Monthly%20Portfolio%20as%20on%2031st%20August%202026.xlsx'])

        class MotilalResponse(Response):
            def __init__(self,text='',data=None): self.text=text;self.data=data
        class MotilalClient:
            def get(self,url,*args,**kwargs):
                if url.endswith('query-index.json'): return MotilalResponse(data={'data':[{'path':'/mutual-funds/example'}]})
                return MotilalResponse('<strong>Date As On:</strong> 31 Aug 2026 <strong>portfolioUrl:</strong> /portfolio.xlsx')
        day,links=motilal_links(MotilalClient())
        self.assertEqual(day,date(2026,8,31));self.assertEqual(links,['https://www.motilaloswalmf.com/portfolio.xlsx'])

        class ArchiveClient:
            def get(self,*args,**kwargs): return Response([{'Name':'Fund','JulUrl':'https://example.com/jul.xlsx','AugUrl':'https://example.com/aug.xlsx'}])
            def post(self,url,*args,**kwargs):
                if 'bandhan' in url: return Response({'data':[{'acf_fields':{'fund_files':[{'file':{'url':'https://example.com/bandhan.xlsx'}}]}}]})
                return Response({'d':'<a href="/Admin/disclouser/quant_Fund_31_Aug_2026.xlsx">x</a>'})
        self.assertEqual(invesco_links(ArchiveClient(),1,date(2026,9,27)),['https://example.com/aug.xlsx'])
        self.assertEqual(quant_links(ArchiveClient(),1,date(2026,9,27)),['https://quantmutual.com/Admin/disclouser/quant_Fund_31_Aug_2026.xlsx'])
        self.assertEqual(quant_scheme_name('https://quantmutual.com/Admin/disclouser/quant_Large_and_Mid_Cap_Fund_31_Aug_2026.xlsx'),'quant Large Mid Cap Fund')
        self.assertEqual(bandhan_links(ArchiveClient()),['https://example.com/bandhan.xlsx'])


if __name__=='__main__': unittest.main()
