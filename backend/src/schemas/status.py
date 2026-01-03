from pydantic import BaseModel


class StatusBase(BaseModel):
    id: int
    value: str
