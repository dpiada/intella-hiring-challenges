import enum
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from src.database import Base


class StatusValue(enum.Enum):
    REACHABLE = "REACHABLE"
    UNREACHABLE = "UNREACHABLE"
    UNKNOWN = "UNKNOWN"
    DEACTIVATED = "DEACTIVATED"


class Status(Base):
    __tablename__ = "status"

    id = Column(Integer, primary_key=True, index=True)
    value = Column(String(255), nullable=False, unique=True)

    satellites = relationship("Satellite", back_populates="status")

    def __repr__(self):
        return f"<Status_id={self.id}, value={self.value}"
