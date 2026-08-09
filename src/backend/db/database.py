from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

from backend.core.config import settings


# Create connection between FastAPI and database
engine = create_engine(
    settings.DATABASE_URL
)


# Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Parent class for all database models
Base = declarative_base()


# Dependency used by FastAPI routes
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Create all database tables
def create_tables():
    Base.metadata.create_all(bind=engine)