import unittest
from contextlib import nullcontext
from datetime import datetime, timedelta
from unittest.mock import patch
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Job, SyncState
from app import sync_jobs

class SyncJobTests(unittest.TestCase):
    def setUp(self):
        self.engine=create_engine('sqlite://')
        Job.__table__.create(self.engine);SyncState.__table__.create(self.engine)
        self.sessions=sessionmaker(self.engine)
        self.addCleanup(self.engine.dispose)

    def test_failure_retains_last_success_and_records_attempt(self):
        old=datetime(2026,1,1)
        with self.sessions() as db:
            db.add(Job(name='ter',last_success=old));db.commit()
        with patch.object(sync_jobs,'Session',self.sessions),patch.object(sync_jobs,'job_lock',return_value=nullcontext(True)),patch.object(sync_jobs,'_execute',side_effect=ValueError('offline')):
            with self.assertRaisesRegex(ValueError,'offline'): sync_jobs.run_sync_job('ter')
        with self.sessions() as db:
            job=db.get(Job,'ter')
            self.assertEqual(job.last_success,old)
            self.assertEqual(job.last_error,'offline')
            self.assertIsNotNone(job.started_at)
            self.assertGreaterEqual(job.finished_at,job.started_at)

    def test_busy_job_does_not_run_or_change_checkpoints(self):
        with patch.object(sync_jobs,'job_lock',return_value=nullcontext(False)),patch.object(sync_jobs,'_execute') as execute:
            self.assertEqual(sync_jobs.run_sync_job('ter')['status'],'busy')
        execute.assert_not_called()

    def test_targeted_refresh_does_not_postpone_universe_refresh(self):
        with patch.object(sync_jobs,'Session',self.sessions),patch.object(sync_jobs,'job_lock',return_value=nullcontext(True)),patch.object(sync_jobs,'_execute',return_value={'loaded':2}):
            sync_jobs.run_sync_job('ter',amc='Example Mutual Fund')
        with self.sessions() as db:
            self.assertIsNone(db.get(Job,'ter'))
            self.assertIsNotNone(db.get(Job,'ter:examplemutualfund').last_success)

    def test_score_refresh_detects_inputs_changed_during_scoring(self):
        now=datetime(2026,10,4,12)
        with self.sessions() as db:
            db.add_all([Job(name='active_equity_scores',started_at=now-timedelta(minutes=10),last_success=now),Job(name='history',last_success=now-timedelta(minutes=5))]);db.commit()
            self.assertTrue(sync_jobs.is_due(db,'active_equity_scores',now))

    def test_partial_sync_is_not_reported_as_success(self):
        with patch.object(sync_jobs,'Session',self.sessions),patch.object(sync_jobs,'job_lock',return_value=nullcontext(True)),patch.object(sync_jobs,'_execute',return_value={'errors':['missing source']}):
            self.assertEqual(sync_jobs.run_sync_job('portfolios')['status'],'partial')
        with self.sessions() as db:
            self.assertIsNone(db.get(Job,'portfolios').last_success)
            self.assertFalse(sync_jobs.is_due(db,'portfolios'))

    def test_history_respects_existing_provider_cooldown(self):
        now=datetime.utcnow()
        with self.sessions() as db:
            db.add(SyncState(name='history',next_request=now+timedelta(hours=2),failures=2));db.commit()
            self.assertFalse(sync_jobs.is_due(db,'history',now))
