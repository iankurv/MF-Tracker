import unittest
from app.active_equity import category_label

class CategoryTests(unittest.TestCase):
    def test_equity_parent_variants_share_one_label(self):
        self.assertEqual(category_label('Open Ended Schemes(Equity Scheme - Flexi Cap Fund)'),'Flexi Cap Fund')
        self.assertEqual(category_label('Open Ended Schemes(Equity Schemes - Flexi Cap Fund)'),'Flexi Cap Fund')

    def test_other_categories_use_specific_portion(self):
        self.assertEqual(category_label('Open Ended Schemes(Debt Scheme - Corporate Bond Fund)'),'Corporate Bond Fund')

if __name__=='__main__': unittest.main()
