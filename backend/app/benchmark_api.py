import csv, io, math
from datetime import datetime,date
from fastapi import APIRouter,HTTPException
from pydantic import BaseModel,Field,HttpUrl
from typing import Literal
from sqlalchemy import select, func
from app.db import Session
from app.models import Benchmark,BenchmarkNav,BenchmarkMapping,Fund
from app.ingestion import archive
router=APIRouter()
class Import(BaseModel):
    name:Literal['NIFTY Midcap 150 TRI','NIFTY 500 TRI']
    source:HttpUrl
    csv:str=Field(min_length=1,max_length=2000000)
def parse(content):
    reader=csv.DictReader(io.StringIO(content.lstrip('\ufeff')))
    names={h.strip().lower():h for h in reader.fieldnames or []}
    dk=names.get('date');vk=names.get('total returns index') or names.get('tri')
    if not dk or not vk: raise ValueError('CSV requires Date and Total Returns Index (or TRI), not Price Close.')
    values={}
    for row in reader:
        day=None
        for fmt in ('%Y-%m-%d','%d-%b-%Y','%d %b %Y','%d-%m-%Y'):
            try: day=datetime.strptime(row[dk].strip(),fmt).date();break
            except ValueError: pass
        value=float(row[vk].replace(',',''))
        if day is None or day>date.today() or not math.isfinite(value) or value<=0: raise ValueError('Invalid date or TRI value')
        if day in values and values[day]!=value: raise ValueError('Conflicting duplicate date')
        values[day]=value
    if len(values)<2: raise ValueError('At least two dated values required')
    return sorted(values.items())
@router.post('/api/benchmarks/import')
def load(body:Import):
    try: rows=parse(body.csv)
    except (ValueError,KeyError,TypeError,AttributeError) as exc: raise HTTPException(422,str(exc))
    with Session() as db:
        b=db.scalar(select(Benchmark).where(Benchmark.name==body.name))
        if not b: b=Benchmark(name=body.name,source=str(body.source));db.add(b);db.flush()
        archive(db,'TRI:'+body.name+':'+str(body.source),body.csv,[])
        for day,value in rows:
            existing=db.get(BenchmarkNav,(b.id,day))
            if existing and existing.value!=value: raise HTTPException(409,f'Conflicting stored value on {day}; import rolled back')
            if not existing: db.add(BenchmarkNav(benchmark_id=b.id,day=day,value=value))
        db.commit();return {'observations':len(rows)}
@router.get('/api/benchmarks')
def listing():
    with Session() as db: return [{'id':b.id,'name':b.name} for b in db.scalars(select(Benchmark))]
@router.get('/api/benchmarks/coverage')
def coverage():
    with Session() as db:
        return {'funds':db.scalar(select(func.count()).select_from(Fund).where(Fund.active.is_(True))),
            'mapped':db.scalar(select(func.count(func.distinct(BenchmarkMapping.code))).join(Fund).where(Fund.active.is_(True))),
            'benchmarks':[{'id':b.id,'name':b.name,'observations':db.scalar(select(func.count()).select_from(BenchmarkNav).where(BenchmarkNav.benchmark_id==b.id)),'start':db.scalar(select(func.min(BenchmarkNav.day)).where(BenchmarkNav.benchmark_id==b.id)),'end':db.scalar(select(func.max(BenchmarkNav.day)).where(BenchmarkNav.benchmark_id==b.id))} for b in db.scalars(select(Benchmark).order_by(Benchmark.name))]}
def mapped_benchmark(db,code):
    mapping=db.scalar(select(BenchmarkMapping).where(BenchmarkMapping.code==code).order_by(BenchmarkMapping.effective_date.desc()).limit(1))
    if not mapping:return None
    benchmark=db.get(Benchmark,mapping.benchmark_id)
    rows=db.execute(select(BenchmarkNav.day,BenchmarkNav.value).where(BenchmarkNav.benchmark_id==benchmark.id).order_by(BenchmarkNav.day)).all()
    return {'code':'index-'+str(benchmark.id),'name':benchmark.name,'option':'Growth','plan':'Category reference','source':benchmark.source,'nav':[{'date':str(day),'value':value} for day,value in rows]}
@router.get('/api/benchmarks/{identifier}')
def detail(identifier:int):
    with Session() as db:
        b=db.get(Benchmark,identifier)
        if not b: raise HTTPException(404,'Benchmark not found')
        rows=db.execute(select(BenchmarkNav.day,BenchmarkNav.value).where(BenchmarkNav.benchmark_id==b.id).order_by(BenchmarkNav.day))
        return {'code':'index-'+str(b.id),'name':b.name,'option':'Growth','plan':'TRI','source':b.source,'nav':[{'date':str(d),'value':v} for d,v in rows]}
