import unittest
from datetime import date
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from app.models import Fund, Nav, Raw, ExcludedFund
from app.ingestion import import_current

HEADER='Scheme Code;NAV Name;Plan;Option;ISIN;ISIN2;Net Asset Value;Date\n'
VALID='123;Example;Direct;Growth;;;12.34;18-Sep-2026\n'

class IngestionIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.engine=create_engine('sqlite://')
        for model in (Fund,Raw,Nav,ExcludedFund): model.__table__.create(self.engine)
        self.db=Session(self.engine)
        self.db.add(Fund(code='old',name='Existing',active=True));self.db.commit()
        self.addCleanup(self.engine.dispose);self.addCleanup(self.db.close)

    def test_invalid_feed_preserves_active_universe(self):
        with self.assertRaises(ValueError): import_current(self.db,'<html>Maintenance</html>')
        self.assertTrue(self.db.get(Fund,'old').active)

    def test_partial_feed_does_not_deactivate_unseen_funds(self):
        import_current(self.db,HEADER+VALID+'124;Broken;;;;;not-a-number;18-Sep-2026\n')
        self.assertTrue(self.db.get(Fund,'old').active)
        self.assertTrue(self.db.get(Fund,'123').active)
        self.assertEqual(self.db.scalar(select(Nav.value)),12.34)

    def test_clean_repeated_feed_updates_nav_without_duplicates(self):
        import_current(self.db,HEADER+VALID)
        import_current(self.db,HEADER+VALID.replace('12.34','12.35'))
        self.db.expire_all()
        self.assertFalse(self.db.get(Fund,'old').active)
        self.assertEqual(len(self.db.scalars(select(Nav)).all()),1)
        self.assertEqual(self.db.get(Nav,('123',date(2026,9,18))).value,12.35)
