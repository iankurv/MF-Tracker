import unittest
from datetime import date
from io import BytesIO
from openpyxl import Workbook
from app.portfolio_engine import base_scheme_name, calculate_portfolio, parse_market_caps, parse_portfolio_xlsx
from app.portfolio_sync import latest_links,portfolio_sources,workbook_links


class PortfolioEngineTests(unittest.TestCase):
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
        self.assertAlmostEqual(result['market_cap']['large'],.7)
        self.assertEqual(result['mandate']['status'],'outside')

    def test_parses_portfolio_and_market_cap_workbooks(self):
        workbook=Workbook();sheet=workbook.active
        sheet.append([None,'Example Large Cap Fund']);sheet.append([None,'Portfolio as on 31-AUG-2026'])
        sheet.append([None,'Name of Instrument','ISIN','Industry / Rating','% to NAV'])
        sheet.append([None,'Example Ltd','INE000000001','Banks',8.5])
        content=BytesIO();workbook.save(content)
        parsed=parse_portfolio_xlsx(content.getvalue())[0]
        self.assertEqual(parsed['as_of'],date(2026,8,31));self.assertAlmostEqual(parsed['holdings'][0]['weight'],.085)

        workbook=Workbook();sheet=workbook.active
        sheet.append(['Company','ISIN','Categorization as per SEBI circular'])
        sheet.append(['Example Ltd','INE000000001','Large Cap'])
        content=BytesIO();workbook.save(content)
        self.assertEqual(parse_market_caps(content.getvalue())['INE000000001'],'Large Cap')

    def test_source_discovery_and_plan_name_matching(self):
        page='<a href="/2026/Fund_August_31_2026.xlsx">a</a><a href="/2026/Fund_July_31_2026.xlsx">b</a>'
        day,links=latest_links(page)
        self.assertEqual(day,date(2026,8,31));self.assertEqual(len(links),1)
        self.assertEqual(base_scheme_name('Example Fund - Direct Plan - Growth'),base_scheme_name('Example Fund'))
        directory=r'{\"mf_name\":\"Example Mutual Fund\",\"amc_monthly_portfolio_disclosure\":\"https://example.com/portfolio\"}'
        self.assertEqual(portfolio_sources(directory),[('Example Mutual Fund','https://example.com/portfolio')])
        links=workbook_links('https://example.com/portfolio','<a href="monthly-31-Aug-25.xlsx">old</a><a href="monthly-31-Aug-26.xlsx">new</a>')
        self.assertEqual(links,['https://example.com/monthly-31-Aug-26.xlsx'])


if __name__=='__main__': unittest.main()
