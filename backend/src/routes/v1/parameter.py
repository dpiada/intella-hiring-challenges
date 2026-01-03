import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from src.database import get_db
from src.models.parameter import Parameter
from src.models.unit import Unit
from src.schemas.parameter import ParameterBase, ParameterUploadPayload
from src.logger_config import setup_logging

router = APIRouter()


@router.post(
    "/units/{unit_id}/parameters",
    response_model=ParameterBase,
    status_code=status.HTTP_201_CREATED,
)
def create_parameter(
    unit_id: int, parameter: ParameterUploadPayload, db: Session = Depends(get_db)
):
    logging.info(f"Creating parameter {parameter.name} for unit_id={unit_id}")

    unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit with id {unit_id} not found",
        )

    existing_parameter = (
        db.query(Parameter).filter(Parameter.name == parameter.name).first()
    )
    if existing_parameter:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Parameter with name '{parameter.name}' already exists",
        )

    db_parameter = Parameter(
        name=parameter.name,
        unit_of_measurement=parameter.unit_of_measurement,
        parameter_type=parameter.parameter_type,
        unit_id=unit_id,
    )
    db.add(db_parameter)
    db.commit()
    db.refresh(db_parameter)

    logging.info(f"Parameter {db_parameter.name} created with id={db_parameter.id}")
    return db_parameter


@router.get("/parameters/{parameter_id}", response_model=ParameterBase)
def get_parameter(parameter_id: int, db: Session = Depends(get_db)):
    logging.info(f"Fetching parameter with id={parameter_id}")

    parameter = db.query(Parameter).filter(Parameter.id == parameter_id).first()
    if not parameter:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Parameter with id {parameter_id} not found",
        )
    return parameter


@router.get("/satellites/{satellite_id}/parameters", response_model=List[ParameterBase])
def get_parameters_by_satellite(satellite_id: int, db: Session = Depends(get_db)):
    logging.info(f"Fetching parameters for satellite_id={satellite_id}")

    parameters = (
        db.query(Parameter).join(Unit).filter(Unit.satellite_id == satellite_id).all()
    )
    return parameters


@router.put("/units/{unit_id}/parameters/{parameter_id}", response_model=ParameterBase)
def update_parameter(
    parameter_id: int,
    unit_id: int,
    parameter: ParameterUploadPayload,
    db: Session = Depends(get_db),
):
    logging.info("Updating parameter id={parameter_id}")

    db_parameter = db.query(Parameter).filter(Parameter.id == parameter_id).first()
    if not db_parameter:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Parameter with id {parameter_id} not found",
        )

    if unit_id != db_parameter.unit_id:
        unit = db.query(Unit).filter(Unit.id == unit_id).first()
        if not unit:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Unit with id {unit_id} not found",
            )

    if parameter.name != db_parameter.name:
        existing_parameter = (
            db.query(Parameter).filter(Parameter.name == parameter.name).first()
        )
        if existing_parameter:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Parameter with name '{parameter.name}' already exists",
            )

    db_parameter.name = parameter.name
    db_parameter.unit_of_measurement = parameter.unit_of_measurement
    db_parameter.parameter_type = parameter.parameter_type
    db_parameter.unit_id = unit_id
    db.commit()
    db.refresh(db_parameter)

    return db_parameter


@router.delete("/parameters/{parameter_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_parameter(parameter_id: int, db: Session = Depends(get_db)):
    logging.info(f"Deleting parameter with id={parameter_id}")

    db_parameter = db.query(Parameter).filter(Parameter.id == parameter_id).first()
    if not db_parameter:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Parameter with id {parameter_id} not found",
        )

    db.delete(db_parameter)
    db.commit()
    return None
