from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from sqlalchemy import text
from typing import Generator


import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://admin:example@postgres:5432/test"
)

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """
    Create all tables in the database.
    Call this once when setting up your application.
    """
    from src.models import status, satellite, telemetry_data, unit, parameter
    
    Base.metadata.create_all(bind=engine)

def check_db():
    """
    Check reachability of database
    return: Boolean True is execute well otheriwise False
    """
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception as e:
        print(f"DB not reachable: {e}")
        return False
