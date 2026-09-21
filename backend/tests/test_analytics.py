import unittest
from datetime import date
from app.analytics import calculate
class AnalyticsTests(unittest.TestCase):
    def test_short_history_is_not_five_year_return(self):
        result=calculate([(date(2025,1,1),100),(date(2026,1,1),110)])
        self.assertIsNone(result["return_5y"])
        self.assertAlmostEqual(result["return_1y"],.10,places=3)
    def test_drawdown(self):
        result=calculate([(date(2024,1,1),100),(date(2024,2,1),80),(date(2024,3,1),110)])
        self.assertAlmostEqual(result["max_drawdown"],-.2)
if __name__=="__main__": unittest.main()

