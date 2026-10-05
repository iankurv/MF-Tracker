from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text, JSON, ForeignKey, Boolean, Index
from app.db import Base
class SyncState(Base):
    __tablename__ = "sync_state"
    name = Column(String, primary_key=True)
    next_request = Column(DateTime)
    failures = Column(Integer, nullable=False, default=0)
class Fund(Base):
    __tablename__ = "funds"
    code = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    amc = Column(String)
    category = Column(String)
    segment = Column(String)
    plan = Column(String)
    option = Column(String)
    history_checked = Column(DateTime)
    retry_after = Column(DateTime)
    metrics = Column(JSON)
    active = Column(Boolean, nullable=False, default=False)
class ExcludedFund(Base):
    __tablename__ = "excluded_funds"
    code = Column(String, primary_key=True)
    reason = Column(Text, nullable=False)
    excluded_at = Column(DateTime, default=datetime.utcnow, nullable=False)
class Raw(Base):
    __tablename__ = "raw"
    id = Column(Integer, primary_key=True)
    source = Column(String)
    digest = Column(String, unique=True)
    payload = Column(Text)
    fetched_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String)
    errors = Column(JSON)
class Nav(Base):
    __tablename__ = "nav"
    code = Column(String, ForeignKey("funds.code"), primary_key=True)
    day = Column(Date, primary_key=True)
    value = Column(Float, nullable=False)
    raw_id = Column(Integer, ForeignKey("raw.id"))
class Job(Base):
    __tablename__ = "jobs"
    name = Column(String, primary_key=True)
    last_success = Column(DateTime)
    last_error = Column(Text)
    started_at = Column(DateTime)
    finished_at = Column(DateTime)
class Benchmark(Base):
    __tablename__ = "benchmarks"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    source = Column(String)
class BenchmarkNav(Base):
    __tablename__ = "benchmark_nav"
    benchmark_id = Column(Integer, ForeignKey("benchmarks.id"), primary_key=True)
    day = Column(Date, primary_key=True)
    value = Column(Float)
class BenchmarkMapping(Base):
    __tablename__ = "benchmark_mappings"
    code = Column(String, ForeignKey("funds.code"), primary_key=True)
    effective_date = Column(Date, primary_key=True)
    benchmark_id = Column(Integer, ForeignKey("benchmarks.id"))
class Disclosure(Base):
    __tablename__ = "disclosures"
    __table_args__ = (Index('ix_disclosures_code_kind_day', 'code', 'kind', 'day', 'id'),)
    id = Column(Integer, primary_key=True)
    code = Column(String, ForeignKey("funds.code"))
    day = Column(Date)
    source = Column(String)
    kind = Column(String)
    data = Column(JSON)
class Score(Base):
    __tablename__ = "scores"
    __table_args__ = (Index('ix_scores_version_code_as_of', 'version', 'code', 'as_of'),)
    code = Column(String, ForeignKey("funds.code"), primary_key=True)
    version = Column(String, primary_key=True)
    as_of = Column(Date, primary_key=True)
    value = Column(Float)
    coverage = Column(Float)
    components = Column(JSON)
class PortfolioScenario(Base):
    __tablename__ = "portfolio_scenarios"
    id = Column(String, primary_key=True)
    revision = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    config = Column(JSON, nullable=False)
    result = Column(JSON, nullable=False)
