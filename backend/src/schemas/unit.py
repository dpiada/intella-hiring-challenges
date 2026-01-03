from typing import Optional
from typing import List
from pydantic import BaseModel
from src.schemas.parameter import ParameterBase


class UnitBase(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
        orm_mode = True


class UnitRiched(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    parameters: List[ParameterBase]

    class Config:
        orm_mode = True


class UnitUploadPayload(BaseModel):
    name: str
    description: Optional[str] = None


class UnitPaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[UnitBase]
