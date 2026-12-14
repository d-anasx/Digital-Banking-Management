from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

# create database engine
engine = create_engine(settings.DATABASE_URL)

# create session factory
sessionLocal = sessionmaker(
    bind = engine,
    autoflush=False,
    autocommit = False 
)

# base class for all database models

class Base(declarative_base):
    pass

# database dependency

def get_db():
    db = sessionLocal()
    
    try :
        yield db
    finally:
        db.close()

