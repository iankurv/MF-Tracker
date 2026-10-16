"""Opt-in PostgreSQL checks: only run against a disposable verification database."""
import os
import unittest
from unittest.mock import Mock, patch
from sqlalchemy import create_engine, select, delete
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker
from app import sync_jobs
from app.models import Job, Fund, Nav, SyncState, Disclosure

URL=os.getenv('SYNC_TEST_DATABASE_URL')

@unittest.skipUnless(URL,'Set SYNC_TEST_DATABASE_URL to a disposable verification database')
class PostgresJobsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not make_url(URL).database.startswith('mf_optimization_check_'):
            raise ValueError('Use an isolated mf_optimization_check_ database, never the application database')
        cls.engine=create_engine(URL)
        cls.sessions=sessionmaker(cls.engine)

    @classmethod
    def tearDownClass(cls):cls.engine.dispose()

    def setUp(self):
        with self.sessions() as db:
            db.execute(delete(Job).where(Job.name=='current'))
            db.execute(delete(SyncState).where(SyncState.name=='current'))
            db.commit()

    def test_locks_exclude_duplicate_and_conflicting_research_jobs_and_release(self):
        with patch.object(sync_jobs,'engine',self.engine):
            with sync_jobs.job_lock('ter') as acquired:
                self.assertTrue(acquired)
                with sync_jobs.job_lock('ter') as duplicate:self.assertFalse(duplicate)
                with sync_jobs.job_lock('portfolios') as research:self.assertFalse(research)
                with sync_jobs.job_lock('current') as current:self.assertTrue(current)
            with sync_jobs.job_lock('portfolios') as research:self.assertTrue(research)
            with self.assertRaises(ValueError):
                with sync_jobs.job_lock('ter'):raise ValueError('crash')
            with sync_jobs.job_lock('ter') as released:self.assertTrue(released)

    def test_independent_nav_job_imports_and_refreshes_metrics(self):
        from app import nav_sync
        response=Mock()
        response.text='Scheme Code;NAV Name;Plan;Option;ISIN;ISIN2;Net Asset Value;Date\n123;Example Direct Growth;Direct;Growth;;;12.34;18-Sep-2026\n123;Example Direct Growth;Direct;Growth;;;12.35;19-Sep-2026\n'
        client=Mock();client.get.return_value=response
        with patch.object(sync_jobs,'engine',self.engine),patch.object(sync_jobs,'Session',self.sessions),patch.object(nav_sync,'Session',self.sessions):
            result=sync_jobs.run_sync_job('current',client=client)
            self.assertEqual(result['status'],'completed')
            self.assertEqual(sync_jobs.run_sync_job('current',client=client)['status'],'not_due')
        client.get.assert_called_once()
        with self.sessions() as db:
            fund=db.get(Fund,'123')
            self.assertTrue(fund.active)
            self.assertEqual(fund.metrics['as_of'],'2026-09-19')
            self.assertEqual(len(db.scalars(select(Nav).where(Nav.code=='123')).all()),2)
            self.assertIsNotNone(db.get(Job,'current').finished_at)

    def test_daily_ter_updates_within_month_and_preserves_previous_observation(self):
        from datetime import datetime, timedelta
        from app import score_sync
        today=datetime.utcnow().date()
        # Use a known earlier day in the same published month, even on the first.
        month=(today.replace(day=1)-timedelta(days=1)).replace(day=1)
        newer=month+timedelta(days=1)
        with self.sessions() as db:
            db.add(Fund(code='ter-fixture',name='Example Fund',amc='Example Mutual Fund',plan='Direct',option='IDCW',active=True))
            db.flush()
            db.add(Disclosure(code='ter-fixture',kind='ter',day=month,source=score_sync.TER_PAGE,data={'ter':.01}))
            db.commit()
        row={'Scheme_Name':'Example Fund','TER_Date':str(newer),'D_TER':'0.8','D_BER':'0.7','D_BrokerageCost':'0','D_TransactionCost':'0','D_StatutoryLevies':'0.1','NSDLSchemeCode':'fixture'}
        client=Mock()
        with patch.object(sync_jobs,'engine',self.engine),patch.object(sync_jobs,'Session',self.sessions),patch.object(score_sync.httpx,'Client',return_value=client),patch.object(score_sync,'parse_amcs',return_value={'examplemutualfund':'1'}),patch.object(score_sync,'latest_month',return_value=month.strftime('%m-%Y')),patch.object(score_sync,'category_ids',return_value={'':'1'}),patch.object(score_sync,'ter_rows',return_value=[row]):
            result=sync_jobs.run_sync_job('ter',due_only=True)
        self.assertEqual(result['status'],'completed')
        self.assertEqual(result['result']['loaded'],1)
        with self.sessions() as db:
            rows=db.scalars(select(Disclosure).where(Disclosure.code=='ter-fixture').order_by(Disclosure.day)).all()
            self.assertEqual([r.day for r in rows],[month,newer])
            self.assertEqual([r.data['ter'] for r in rows],[.01,.008])
