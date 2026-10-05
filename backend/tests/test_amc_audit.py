import unittest
from unittest.mock import patch
import json
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Job,Fund,Raw
from app.amc_audit import retry_requested_audits,main

class AMCAuditTests(unittest.TestCase):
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
