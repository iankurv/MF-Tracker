import unittest
from datetime import datetime, timedelta
from app.sync_policy import daily_slot, retry_seconds, history_cutoff, bootstrap_cutoff, bulk_history_windows
from datetime import date
class PolicyTests(unittest.TestCase):
    def test_recent_bootstrap_window(self):
        self.assertEqual(bootstrap_cutoff(date(2026,9,19)),date(2026,8,19))
    def test_bulk_windows_are_contiguous_and_at_most_90_days(self):
        windows=list(bulk_history_windows(date(2026,9,19)))
        self.assertEqual(windows[0][0],date(2021,9,9))
        self.assertEqual(windows[-1][1],date(2026,8,18))
        self.assertTrue(all((end-start).days<=89 for start,end in windows))
        self.assertTrue(all(right[0]==left[1]+timedelta(days=1) for left,right in zip(windows,windows[1:])))
    def test_five_year_window_plus_ten_days(self):
        self.assertEqual(history_cutoff(date(2026,9,19)),date(2021,9,9))
    def test_leap_day_window(self):
        self.assertEqual(history_cutoff(date(2024,2,29)),date(2019,2,18))
    def test_daily_schedule(self):
        self.assertEqual(daily_slot(datetime(2026,9,19,18,1)),datetime(2026,9,19,18))
        self.assertEqual(daily_slot(datetime(2026,9,19,17,59)),datetime(2026,9,18,18))
    def test_long_provider_cooldown(self):
        self.assertEqual(retry_seconds("172800",1,datetime(2026,9,19)),172800)
    def test_http_date(self):
        self.assertEqual(retry_seconds("Sun, 20 Sep 2026 00:00:00 GMT",1,datetime(2026,9,19)),86400)
    def test_backoff(self):
        self.assertGreater(retry_seconds(None,3,datetime.now()),retry_seconds(None,1,datetime.now()))
