import unittest
from datetime import date
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session
from app.models import Fund,Score,Benchmark,BenchmarkNav,BenchmarkMapping
from app.queries import latest_scores
from app.benchmark_api import mapped_benchmarks
from app.score_sync import percentile

class QueryTests(unittest.TestCase):
    def test_latest_scores_preserve_null_and_version_boundaries(self):
        engine=create_engine('sqlite://')
        Fund.__table__.create(engine);Score.__table__.create(engine)
        with Session(engine) as db:
            db.add_all([Score(code='a',version='v',as_of=date(2026,1,1),value=99),Score(code='a',version='v',as_of=date(2026,2,1),value=None),Score(code='a',version='other',as_of=date(2026,3,1),value=100)]);db.commit()
            self.assertIsNone(latest_scores(db,'v',['a'])['a'].value)
            self.assertEqual(latest_scores(db,'v',[]),{})
        engine.dispose()

    def test_shared_benchmarks_load_in_three_queries(self):
        engine=create_engine('sqlite://')
        for model in (Fund,Benchmark,BenchmarkNav,BenchmarkMapping):model.__table__.create(engine)
        with Session(engine) as db:
            db.add_all([Benchmark(id=1,name='Old'),Benchmark(id=2,name='Current'),BenchmarkNav(benchmark_id=2,day=date(2026,1,1),value=100)])
            for code in ('a','b'):
                db.add_all([BenchmarkMapping(code=code,effective_date=date(2025,1,1),benchmark_id=1),BenchmarkMapping(code=code,effective_date=date(2026,1,1),benchmark_id=2)])
            db.commit()
            queries=[]
            event.listen(engine,'before_cursor_execute',lambda *args:queries.append(args[2]))
            rows=mapped_benchmarks(db,['a','b','missing'])
            self.assertEqual(len(queries),3)
            self.assertEqual(rows['a']['name'],'Current')
            self.assertIs(rows['a'],rows['b'])
            self.assertNotIn('missing',rows)
        engine.dispose()

    def test_percentile_optimization_preserves_ties_and_missing_values(self):
        rows=[{'code':str(i),'value':v} for i,v in enumerate([1,2,2,3,5,5,5,7,8,9,None])]
        values=sorted(row['value'] for row in rows if row['value'] is not None)
        for higher in (True,False):
            expected={}
            for row in rows:
                if row['value'] is None:continue
                rank=(sum(v<row['value'] for v in values)+(sum(v==row['value'] for v in values)-1)/2)/(len(values)-1)*100
                expected[row['code']]=rank if higher else 100-rank
            self.assertEqual(percentile(rows,'value',higher),expected)
