import unittest
from app.ingestion import parse_amfi

class AmfiHistoryTests(unittest.TestCase):
    def test_history_nav_name_header(self):
        text="""Scheme Code;NAV Name;Plan;Option;ISIN;ISIN2;Net Asset Value;Date
Open Ended Schemes ( Equity Scheme - Large Cap Fund )
Example Mutual Fund
123;Example Direct Growth;Direct;Growth;;;12.34;18-Sep-2026
"""
        rows,errors=parse_amfi(text)
        self.assertEqual(errors,[])
        self.assertEqual((rows[0]['code'],rows[0]['name'],rows[0]['segment']),('123','Example Direct Growth','Equity'))

    def test_zero_nav_keeps_scheme_metadata_without_storing_a_value(self):
        text="""Scheme Code;NAV Name;Plan;Option;ISIN;ISIN2;Net Asset Value;Date
123;Unavailable segregated portfolio;;;;;0;18-Sep-2026
124;Available fund;;;;;12.34;18-Sep-2026
"""
        rows,errors=parse_amfi(text)
        self.assertEqual(errors,[])
        self.assertEqual([row['code'] for row in rows],['123','124'])
        self.assertIsNone(rows[0]['value'])

    def test_na_nav_keeps_scheme_metadata_without_rejecting_report(self):
        text="""Scheme Code;NAV Name;Plan;Option;ISIN;ISIN2;Net Asset Value;Date
123;Temporarily unavailable;;;;;N.A.;18-Sep-2026
"""
        rows,errors=parse_amfi(text)
        self.assertEqual(errors,[])
        self.assertIsNone(rows[0]['value'])

if __name__=="__main__": unittest.main()
