import unittest
from datetime import date
from unittest.mock import Mock, patch
from sqlalchemy import create_engine,select
from sqlalchemy.orm import sessionmaker
from app.models import Fund,Disclosure,Raw
from app.portfolio_sync import ingest_workbooks


class PortfolioImportSafetyTests(unittest.TestCase):
    def setUp(self):
        self.engine=create_engine('sqlite://');self.addCleanup(self.engine.dispose)
        for model in (Fund,Disclosure,Raw):model.__table__.create(self.engine)
        self.db=sessionmaker(self.engine)();self.addCleanup(self.db.close)
        self.fund=Fund(code='1',name='Example Fund',amc='Example Mutual Fund',category='Equity')
        self.db.add(self.fund)
        self.day=date(2026,9,30)
        self.original={'holdings':[{'name':'Original holding','sector':'Technology','weight':1.0}]}
        self.db.add(Disclosure(code='1',kind='portfolio',day=self.day,source='original',data=self.original));self.db.commit()
        self.client=Mock();self.client.get.return_value.content=b'fixture'

    def parsed(self,weight):
        return {'scheme_name':'Example Fund','as_of':self.day,'holdings':[{'name':'Updated holding','sector':'Technology','weight':weight}]}

    def ingest(self):
        return ingest_workbooks(self.db,self.client,['https://example.test/portfolio.xlsx'],[self.fund],{},'caps')

    def test_invalid_disclosure_preserves_existing_valid_snapshot(self):
        with patch('app.portfolio_sync.portfolio_tables',return_value=[self.parsed(.4)]):
            loaded,_,_,errors=self.ingest()
        self.assertEqual(loaded,set());self.assertTrue(errors)
        row=self.db.scalar(select(Disclosure))
        self.assertEqual(row.data,self.original);self.assertEqual(row.source,'original')
        self.assertIsNotNone(self.db.scalar(select(Raw)))

    def test_corrected_valid_disclosure_still_updates_snapshot(self):
        with patch('app.portfolio_sync.portfolio_tables',return_value=[self.parsed(1)]):
            loaded,_,_,errors=self.ingest()
        self.assertEqual(loaded,{'1'});self.assertFalse(errors)
        self.assertEqual(self.db.scalar(select(Disclosure)).data['holdings'][0]['name'],'Updated holding')

    def test_failed_commit_is_not_reported_as_loaded_and_preserves_snapshot(self):
        with patch('app.portfolio_sync.portfolio_tables',return_value=[self.parsed(1)]),patch.object(self.db,'commit',side_effect=RuntimeError('database unavailable')):
            loaded,_,_,errors=self.ingest()
        self.assertFalse(loaded);self.assertTrue(errors)
        self.assertEqual(self.db.scalar(select(Disclosure)).data,self.original)
