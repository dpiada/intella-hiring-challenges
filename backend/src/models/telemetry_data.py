from sqlalchemy import Column, Integer, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.database import Base


class TelemetryData(Base):
    __tablename__ = "telemetry_data"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    parameter_id = Column(Integer, ForeignKey("parameter.id"), nullable=False)
    value = Column(Float, nullable=True)
    timestamp = Column(DateTime(timezone=False), server_default=func.now())

    parameter = relationship("Parameter", back_populates="telemetry")
