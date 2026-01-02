from typing import Optional
from pydantic import BaseModel

class ParameterBase(BaseModel):
    name: str
    unit_id: int
    unit_of_measurement: Optional[str] = None
    parameter_type: Optional[str] = None