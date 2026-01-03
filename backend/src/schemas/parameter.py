from pydantic import BaseModel


class ParameterBase(BaseModel):
    id: int
    name: str
    unit_id: int
    unit_of_measurement: str
    parameter_type: str


class ParameterUploadPayload(BaseModel):
    name: str
    unit_of_measurement: str
    parameter_type: str
