from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
from src.schemas.status import StatusBase
from src.schemas.unit import UnitBase


class SatelliteBase(BaseModel):
    id: int
    name: str
    launch_date: Optional[datetime] = None
    status: StatusBase
    units: List[UnitBase] = []

    class Config:
        orm_mode = True


class SatellitesPaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[SatelliteBase]
