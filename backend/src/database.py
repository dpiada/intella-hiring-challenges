from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://admin:example@postgres:5432/test"
)

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

Base = declarative_base()

def init_db():
    """
    Create all tables in the database.
    Call this once when setting up your application.
    """
    from src.models import status, satellite, telemetry_data, unit, parameter
    
    Base.metadata.create_all(bind=engine)
