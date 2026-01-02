from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
from schemas.status import StatusBase, UnitBase

class SatelliteBase(BaseModel):
    id: int
    name: str
    launch_date: Optional[datetime] = None
    status: StatusBase
    units: List[UnitBase] = []

    class Config:
        orm_mode = True