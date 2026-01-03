from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.database import Base


class Unit(Base):
    __tablename__ = "unit"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    description = Column(String(255))
    satellite_id = Column(Integer, ForeignKey("satellite.id"), nullable=False)

    satellite = relationship("Satellite", back_populates="units")
    parameters = relationship(
        "Parameter", back_populates="unit", cascade="all, delete-orphan"
    )
