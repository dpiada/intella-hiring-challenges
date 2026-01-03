from datetime import datetime
from typing import List
from pydantic import BaseModel


class TelemetryDataBase(BaseModel):
    parameter_id: int
    value: float
    timestamp: datetime


class TelemetryDataBasePaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[TelemetryDataBase]
