import logging
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload

from src.database import get_db
from src.models.unit import Unit
from src.models.satellite import Satellite
from src.schemas.unit import (
    UnitRiched,
    UnitBase,
    UnitPaginatedResponse,
    UnitUploadPayload,
)


from src.logger_config import setup_logging

router = APIRouter()


@router.get("/unit/{id}/parameters", response_model=UnitRiched)
def get_given_unit(id: int, db: Session = Depends(get_db)):
    logging.info("Fetching unit with id={id} including parameters")

    unit = (
        db.query(Unit)
        .options(joinedload(Unit.parameters))
        .filter(Unit.id == id)
        .first()
    )

    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")

    return unit


@router.get("/satellite/{id}/units", response_model=UnitPaginatedResponse)
def get_units_given_satellite(
    id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):

    satellite = db.query(Satellite).filter(Satellite.id == id).first()
    if not satellite:
        raise HTTPException(status_code=404, detail="Satellite not found")

    offset = (page - 1) * page_size
    total = db.query(Unit).filter(Unit.satellite_id == id).count()
    units = (
        db.query(Unit)
        .filter(Unit.satellite_id == id)
        .offset(offset)
        .limit(page_size)
        .all()
    )

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": units,
    }


@router.post(
    "/satellite/{satellite_id}/units",
    response_model=UnitBase,
    status_code=status.HTTP_201_CREATED,
)
def create_unit(
    satellite_id: int, unit: UnitUploadPayload, db: Session = Depends(get_db)
):

    existing_unit = db.query(Unit).filter(Unit.name == unit.name).first()
    if existing_unit:
        logging.warning("Unit creation failed: name '%s' already exists", unit.name)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unit with name '{unit.name}' already exists",
        )

    db_unit = Unit(
        name=unit.name, description=unit.description, satellite_id=satellite_id
    )
    db.add(db_unit)
    db.commit()
    db.refresh(db_unit)

    return db_unit


@router.put("/units/{unit_id}", response_model=UnitBase)
def update_unit(unit_id: int, unit: UnitUploadPayload, db: Session = Depends(get_db)):
    logging.info("Updating unit id={unit_id}")

    db_unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not db_unit:
        logging.warning("Update failed: unit id=%s not found", unit_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit with id {unit_id} not found",
        )

    if unit.name != db_unit.name:
        existing_unit = db.query(Unit).filter(Unit.name == unit.name).first()
        if existing_unit:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unit with name '{unit.name}' already exists",
            )

    db_unit.name = unit.name
    db_unit.description = unit.description
    db.commit()
    db.refresh(db_unit)

    return db_unit


@router.delete("/units/{unit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_unit(unit_id: int, db: Session = Depends(get_db)):
    logging.info(f"Deleting unit id={unit_id}")

    db_unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not db_unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit with id {unit_id} not found",
        )

    db.delete(db_unit)
    db.commit()

    return None
