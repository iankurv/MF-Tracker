import unittest
from unittest.mock import patch
import json
from datetime import datetime,timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Job,Fund,Raw
from app.amc_audit import retry_requested_audits,main
from app.sync_jobs import amc_audit_due

class AMCAuditTests(unittest.TestCase):
    def test_one_house_failure_keeps_checkpoint_and_does_not_block_next_house(self):
        engine=create_engine('sqlite://');self.addCleanup(engine.dispose)
        Job.__table__.create(engine);session=sessionmaker(engine)
        old=datetime.utcnow()-timedelta(days=30)
        with session() as db:
            db.add_all([Job(name='amc_audit_requested:A',last_success=old),Job(name='amc_audit_requested:B')]);db.commit()
        with patch('app.amc_audit.Session',session),patch('app.amc_audit.run_audit',side_effect=[ValueError('source offline'),{'sync_errors':[]}]) as run,patch.dict('os.environ',{'AMC_AUDIT_REPORT_DIR':''}):
            result=retry_requested_audits()
        self.assertEqual([c.args[0] for c in run.call_args_list],['A','B'])
        self.assertEqual(result['errors'],['A: source offline'])
        with session() as db:
            failed=db.get(Job,'amc_audit_requested:A')
            self.assertEqual(failed.last_success,old)
            self.assertFalse(amc_audit_due(failed))
            self.assertTrue(amc_audit_due(failed,datetime.utcnow()+timedelta(days=2)))
            failed.last_success=None
            self.assertFalse(amc_audit_due(failed))

    def test_batch_resumes_completed_house_and_preserves_sequential_order(self):
        engine=create_engine('sqlite://')
        for model in (Fund,Job,Raw): model.__table__.create(engine)
        session=sessionmaker(engine)
        with session() as db:
            for code,amc in [('1','quant Mutual Fund'),('2','360 ONE Mutual Fund'),('3','Other Mutual Fund')]:
                db.add(Fund(code=code,name='Example',amc=amc,active=True))
            db.add(Job(name='amc_audit_requested:quant Mutual Fund',last_success=datetime.utcnow()))
            db.add(Raw(source='AMC-AUDIT:quant Mutual Fund',payload=json.dumps({'checkpoint':True})));db.commit()
        with patch('app.amc_audit.Session',session),patch('app.amc_audit.run_audit') as run,patch('sys.argv',['audit','--all','--resume','--sync','--queue','--nav-limit','5']):
            main()
        self.assertEqual([c.args[0] for c in run.call_args_list],['360 ONE Mutual Fund','Other Mutual Fund'])
        self.assertEqual(run.call_args_list[0].args,('360 ONE Mutual Fund',True,12,True,5))
    def test_only_explicitly_queued_amc_is_retried(self):
        engine=create_engine('sqlite://')
        Job.__table__.create(engine)
        session=sessionmaker(engine)
        with session() as db:
            db.add_all([Job(name='amc_audit_requested:Invesco Mutual Fund'),Job(name='portfolio:otherfundhouse')]);db.commit()
        with patch('app.amc_audit.Session',session),patch('app.amc_audit.run_audit') as run:
            retry_requested_audits()
        run.assert_called_once_with('Invesco Mutual Fund',sync=True,months=2,nav_limit=5)
