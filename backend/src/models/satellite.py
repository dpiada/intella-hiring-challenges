from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from src.database import Base


class Satellite(Base):
    __tablename__ = "satellite"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    launch_date = Column(DateTime)
    status_id = Column(Integer, ForeignKey("status.id"), nullable=False)

    status = relationship("Status", back_populates="satellites")
    units = relationship(
        "Unit", back_populates="satellite", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Satellite id={self.id}, name={self.name}, status={self.status}>"
