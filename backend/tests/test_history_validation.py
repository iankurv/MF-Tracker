import unittest
from datetime import date
from app.history_validation import validate_history, HistoryDataError
class HistoryValidationTests(unittest.TestCase):
    def validate(self,rows):
        return validate_history({'data':rows},date(2021,9,9),date(2026,9,19))
    def test_identical_duplicates_are_deduplicated(self):
        row={'date':'18-09-2026','nav':'100'}
        self.assertEqual(len(self.validate([row,row])),1)
    def test_conflicting_duplicates_rejected(self):
        with self.assertRaises(HistoryDataError):
            self.validate([{'date':'18-09-2026','nav':'100'},{'date':'18-09-2026','nav':'101'}])
    def test_nonfinite_nav_rejected(self):
        with self.assertRaises(HistoryDataError): self.validate([{'date':'18-09-2026','nav':'NaN'}])
    def test_old_history_does_not_mark_window_complete(self):
        with self.assertRaises(HistoryDataError): self.validate([{'date':'18-09-2020','nav':'100'}])
    def test_future_date_rejected(self):
        with self.assertRaises(HistoryDataError): self.validate([{'date':'20-09-2026','nav':'100'}])
