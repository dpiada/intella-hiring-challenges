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
    """
    Retrieve a paginated list of all satellites.

    Args:
        page: The page number to retrieve (minimum: 1, default: 1).
        page_size: Number of items per page (minimum: 1, maximum: 100, default: 10).
        db: Database session dependency.

    Returns:
        SatellitesPaginatedResponse: A dictionary containing:
            - total: Total number of satellites in the database.
            - page: Current page number.
            - page_size: Number of items per page.
            - items: List of satellite objects for the current page.

    Example:
        GET /satellites?page=2&page_size=20
    """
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
    """
    Retrieve detailed information about a specific satellite.

    This endpoint returns comprehensive satellite data including its status
    and associated units using eager loading for optimal performance.

    Args:
        id: The unique identifier of the satellite.
        db: Database session dependency.

    Returns:
        SatelliteBase: The satellite object with related status and units.

    Raises:
        HTTPException: 404 error if the satellite with the specified ID
                      does not exist.

    Example:
        GET /satellite/1
    """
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
    db: Session = Depends(get_db),
):
    """
    Retrieve a paginated list of units associated with a specific satellite.

    Args:
        id: The unique identifier of the satellite.
        page: The page number to retrieve (minimum: 1, default: 1).
        page_size: Number of items per page (minimum: 1, maximum: 100, default: 10).
        db: Database session dependency.

    Returns:
        UnitPaginatedResponse: A dictionary containing:
            - total: Total number of units for the specified satellite.
            - page: Current page number.
            - page_size: Number of items per page.
            - items: List of unit objects for the current page.

    Raises:
        HTTPException: 404 error if the satellite with the specified ID
                      does not exist.

    Example:
        GET /satellite/1/units?page=1&page_size=15
    """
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
