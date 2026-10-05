import unittest
from unittest.mock import Mock, patch
from app import scheduled_sync

class SchedulerTests(unittest.TestCase):
    def setUp(self):
        scheduled_sync.stopping.clear()
        scheduled_sync.research_due.clear()

    def test_successful_nav_refresh_signals_research_without_waiting(self):
        with patch.object(scheduled_sync, 'run_sync_job', return_value={'status':'completed'}), patch.object(scheduled_sync, 'run_daily_research') as research, patch.object(scheduled_sync.stopping, 'wait', side_effect=StopIteration):
            with self.assertRaises(StopIteration): scheduled_sync.source_loop('current')
        research.assert_not_called()
        self.assertTrue(scheduled_sync.research_due.is_set())

    def test_research_checks_due_jobs_on_timer_without_a_nav_signal(self):
        event=Mock();event.wait.side_effect=[False,StopIteration]
        with patch.object(scheduled_sync,'research_due',event),patch.object(scheduled_sync,'run_daily_research') as research:
            with self.assertRaises(StopIteration): scheduled_sync.research_loop()
        research.assert_called_once()
        event.wait.assert_called_with(300)

    def test_research_failure_does_not_skip_other_sources(self):
        calls=[]
        def run(name, **kwargs):
            calls.append(name)
            if name=='benchmarks_5y': raise ValueError('source unavailable')
            return {'status':'not_due'}
        with patch.object(scheduled_sync,'run_sync_job',side_effect=run):
            scheduled_sync.run_daily_research()
        self.assertEqual(calls,['benchmarks_5y','portfolios','ter','active_equity_scores','amc_audits'])
