import logging
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from sqlalchemy.sql import func

from src.database import get_db
from src.models.satellite import Satellite
from src.models.status import Status, StatusValue
from src.schemas.satellite import (
    SatellitesPaginatedResponse,
    SatelliteBase,
    SatelliteUpdatePayload,
)

from src.logger_config import setup_logging

router = APIRouter()


@router.get("/status-summary")
def get_satellite_status_summary(db: Session = Depends(get_db)):
    logging.info("Fetching satellite status summary")

    results = (
        db.query(Status.value, func.count(Satellite.id).label("count"))
        .outerjoin(Satellite, Status.id == Satellite.status_id)
        .group_by(Status.value)
        .all()
    )

    summary = {
        "total": len(results),
        "value": {value: count for value, count in results},
    }
    return summary


@router.get("/satellites", response_model=SatellitesPaginatedResponse)
def list_satellites(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    logging.info(f"Listing satellites: page={page}, page_size={page_size}")

    offset = (page - 1) * page_size
    total = db.query(Satellite).count()
    satellites = db.query(Satellite).offset(offset).limit(page_size).all()

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": satellites,
    }


@router.get("/satellite/{id}", response_model=SatelliteBase)
def get_given_satellite(id: int, db: Session = Depends(get_db)):
    logging.info(f"Fetching satellite with id={id}")

    satellite = (
        db.query(Satellite)
        .options(joinedload(Satellite.status), joinedload(Satellite.units))
        .filter(Satellite.id == id)
        .first()
    )

    if not satellite:
        raise HTTPException(status_code=404, detail="Satellite not found")

    return satellite


@router.put("/satellite/{satellite_id}", response_model=SatelliteBase)
def update_satellite(
    satellite_id: int,
    parameter: SatelliteUpdatePayload,
    db: Session = Depends(get_db),
):
    logging.info(f"Updating satellite id={id}")

    satellite = db.query(Satellite).filter(Satellite.id == satellite_id).first()
    if not satellite:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Satellite with id {satellite_id} not found",
        )

    if parameter.name is not None:
        if parameter.name != satellite.name:
            existing_satellite = (
                db.query(Satellite).filter(Satellite.name == parameter.name).first()
            )
            if existing_satellite:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Satellite with name '{parameter.name}' already exists",
                )
        satellite.name = parameter.name

    if parameter.launch_date is not None:
        satellite.launch_date = parameter.launch_date

    db.commit()
    db.refresh(satellite)
    return satellite


@router.post("/satellite/{satellite_id}/deactivate", response_model=SatelliteBase)
def deactivate_satellite(satellite_id: int, db: Session = Depends(get_db)):
    logging.info(f"Deactivating satellite id={satellite_id}")

    satellite = db.query(Satellite).filter(Satellite.id == satellite_id).first()
    if not satellite:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Satellite with id {satellite_id} not found",
        )

    deactivated_status = (
        db.query(Status).filter(Status.value == StatusValue.DEACTIVATED.value).first()
    )
    if not deactivated_status:
        logging.error("DEACTIVATED status not found in database")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="DEACTIVATED status not found in database",
        )

    if satellite.status_id == deactivated_status.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Satellite '{satellite.name}' is already deactivated",
        )

    satellite.status_id = deactivated_status.id
    db.commit()
    db.refresh(satellite)
    return satellite


@router.post("/satellite/{satellite_id}/activate", response_model=SatelliteBase)
def activate_satellite(satellite_id: int, db: Session = Depends(get_db)):
    logging.info(f"Activating satellite id={satellite_id}")

    satellite = db.query(Satellite).filter(Satellite.id == satellite_id).first()
    if not satellite:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Satellite with id {satellite_id} not found",
        )

    reachable_status = (
        db.query(Status).filter(Status.value == StatusValue.REACHABLE.value).first()
    )
    if not reachable_status:
        logging.error("REACHABLE status not found in database")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="REACHABLE status not found in database",
        )

    if satellite.status_id == reachable_status.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Satellite '{satellite.name}' is already active",
        )

    satellite.status_id = reachable_status.id
    db.commit()
    db.refresh(satellite)
    return satellite
