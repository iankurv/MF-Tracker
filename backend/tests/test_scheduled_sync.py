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

class BootstrapLifecycleTests(unittest.TestCase):
    def setUp(self):
        from sqlalchemy import create_engine
        from sqlalchemy.orm import sessionmaker
        from app.models import Job
        self.engine=create_engine('sqlite://')
        Job.__table__.create(self.engine)
        self.sessions=sessionmaker(self.engine)
        self.addCleanup(self.engine.dispose)
        scheduled_sync.stopping.clear();scheduled_sync.bootstrap_attempted.clear()

    def complete(self,name):
        from datetime import datetime
        from app.models import Job
        with self.sessions() as db:
            db.add(Job(name=name,last_success=datetime.utcnow()));db.commit()

    def test_completed_startup_loads_never_run_or_wait_again(self):
        self.complete('bootstrap_1m');self.complete('bootstrap_5y')
        with patch.object(scheduled_sync,'Session',self.sessions),patch.object(scheduled_sync,'run_sync_job') as run,patch.object(scheduled_sync.stopping,'wait') as wait:
            scheduled_sync.bootstrap_loop()
        run.assert_not_called();wait.assert_not_called()
        self.assertTrue(scheduled_sync.bootstrap_attempted.is_set())

    def test_pending_load_still_retries_after_failure(self):
        self.complete('bootstrap_1m')
        with patch.object(scheduled_sync,'Session',self.sessions),patch.object(scheduled_sync,'run_sync_job',side_effect=ValueError('source unavailable')) as run,patch.object(scheduled_sync.stopping,'wait',side_effect=StopIteration) as wait:
            with self.assertRaises(StopIteration):scheduled_sync.bootstrap_loop()
        run.assert_called_once_with('bootstrap_5y',due_only=True)
        wait.assert_called_once_with(3600)
        self.assertTrue(scheduled_sync.bootstrap_attempted.is_set())

    def test_new_install_completes_both_loads_then_exits(self):
        def run(name,**kwargs):
            self.complete(name)
            return {'status':'completed'}
        with patch.object(scheduled_sync,'Session',self.sessions),patch.object(scheduled_sync,'run_sync_job',side_effect=run) as execute,patch.object(scheduled_sync.stopping,'wait') as wait:
            scheduled_sync.bootstrap_loop()
        self.assertEqual([c.args[0] for c in execute.call_args_list],['bootstrap_1m','bootstrap_5y'])
        wait.assert_not_called()

    def test_checkpoint_read_failure_recovers_without_disabling_history(self):
        self.complete('bootstrap_1m');self.complete('bootstrap_5y')
        with patch.object(scheduled_sync,'Session',side_effect=[RuntimeError('database temporarily unavailable'),self.sessions()]),patch.object(scheduled_sync,'run_sync_job') as run,patch.object(scheduled_sync.stopping,'wait') as wait:
            scheduled_sync.bootstrap_loop()
        wait.assert_called_once_with(30)
        run.assert_not_called()
        self.assertTrue(scheduled_sync.bootstrap_attempted.is_set())
