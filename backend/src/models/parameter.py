from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.database import Base


class Parameter(Base):
    __tablename__ = "parameter"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    unit_of_measurement = Column(String(255))
    parameter_type = Column(String(255))
    unit_id = Column(Integer, ForeignKey("unit.id"), nullable=False)

    unit = relationship("Unit", back_populates="parameters")
    telemetry = relationship(
        "TelemetryData", back_populates="parameter", cascade="all, delete-orphan"
    )
