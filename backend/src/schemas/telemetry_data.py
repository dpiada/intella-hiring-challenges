from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class TelemetryDataBase(BaseModel):
    parameter_id: int
    value: Optional[float] = None
    timestamp: Optional[datetime] = None
