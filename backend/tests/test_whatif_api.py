import unittest
from datetime import date
from unittest.mock import patch
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi import HTTPException
from pydantic import ValidationError
from app.db import Base
from app.models import Fund, Nav
from app.whatif_api import Scenario, SaveRequest, save, load

class ScenarioTests(unittest.TestCase):
    def test_validation_and_immutable_revisions(self):
        with self.assertRaises(ValidationError): Scenario(funds=[dict(code='a',weight=99)])
        with self.assertRaises(ValidationError): Scenario(investment=float('inf'),funds=[dict(code='a',weight=100)])
        engine=create_engine('sqlite://')
        Base.metadata.create_all(engine)
        sessions=sessionmaker(engine)
        with sessions() as db:
            db.add(Fund(code='a',name='Example',amc='Example AMC',option='Growth',active=True))
            db.add_all([Nav(code='a',day=date(2024,1,1),value=100),Nav(code='a',day=date(2026,1,1),value=120)])
            db.commit()
        cfg=Scenario(funds=[dict(code='a',weight=100)])
        with patch('app.whatif_api.Session',sessions):
            first=save(SaveRequest(scenario=cfg))
            second=save(SaveRequest(scenario=cfg,id=first['id'],expected_revision=1))
            self.assertEqual(second['revision'],2)
            self.assertEqual(load(first['id'],1)['result'],first['result'])
            with self.assertRaises(HTTPException) as exc: save(SaveRequest(scenario=cfg,id=first['id'],expected_revision=1))
            self.assertEqual(exc.exception.status_code,409)
        engine.dispose()

if __name__=='__main__': unittest.main()
