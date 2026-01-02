import enum

from sqlalchemy import Column, Integer, String
from src.database import Base

class Values(enum.Enum):
    REACHABLE = "REACHABLE"
    UNREACHABLE = "UNREACHABLE"
    UNKNOWON = "UNKNOWO"

class Status(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    value = Column(String(255), index=True)