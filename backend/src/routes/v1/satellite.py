from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session, joinedload

from src.database import get_db
from src.models.satellite import Satellite
from src.models.unit import Unit  
from src.schemas.satellite import SatellitesPaginatedResponse, SatelliteBase
from src.schemas.unit import UnitPaginatedResponse

router = APIRouter()

@router.get("/satellites", response_model=SatellitesPaginatedResponse)
def list_satellites(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    offset = (page - 1) * page_size

    total = db.query(Satellite).count()
    satellites = (
        db.query(Satellite)
        .offset(offset)
        .limit(page_size)
        .all()
    )

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": satellites,
    }


@router.get("/satellite/{id}", response_model=SatelliteBase)
def get_given_satellite(id: int, db: Session = Depends(get_db)):
    satellite = (
        db.query(Satellite)
        .options(joinedload(Satellite.status), joinedload(Satellite.units))
        .filter(Satellite.id == id)
        .first()
    )
    
    if not satellite:
        raise HTTPException(status_code=404, detail="Satellite not found")
    
    return satellite


@router.get("/satellite/{id}/units", response_model=UnitPaginatedResponse)
def get_units_given_satellite(
    id: int, 
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    satellite = (
        db.query(Satellite)
        .filter(Satellite.id == id)
        .first()
    )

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

