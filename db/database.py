# These tools help your Python code talk to the database.
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#This gets your database URL from the settings.
from backend.core.config import Settings

#This creates a connection between your FastAPI app and the database.
#Think of the engine as a bridge between your app and the database.
engine = create_engine(
    Settings.DATABASE_URL
)

#A session is a temporary connection used to: Read data/Add data/Update data/Delete data
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

#This is the parent class for all your database models.
Base = declarative_base() 


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    Base.metadata.create_all(bind=engine)

    # This file is the "database manager" of your FastAPI project. It connects to the database, opens and closes database sessions, and creates your database tables.