import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
class Base(DeclarativeBase):
    pass
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///tracker.db"), pool_pre_ping=True)
Session = sessionmaker(engine)

