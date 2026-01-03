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

router = APIRouter()


@router.get("/status-summary")
def get_satellite_status_summary(db: Session = Depends(get_db)):
    """
    Get operational status summary for all satellites.

    Provides a count of satellites grouped by their operational status
    (REACHABLE, UNREACHABLE, UNKNOWN, DEACTIVATED).

    Args:
        db: Database session dependency.

    Returns:
        A dictionary containing counts of satellites by status and total count.
        Example: {
            "total": 3,
            "value": {
                "ACTIVE": 12,
                "INACTIVE": 0,
                "DECOMMISSIONED": 3
            }
        }

    """
    # Get count by status
    results = (
        db.query(Status.value, func.count(Satellite.id).label("count"))
        .outerjoin(Satellite, Status.id == Satellite.status_id)
        .group_by(Status.value)
        .all()
    )
    return {"total": len(results), "value": {value: count for value, count in results}}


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


@router.put("/satellite/{satellite_id}", response_model=SatelliteBase)
def update_satellite(
    satellite_id: int,
    parameter: SatelliteUpdatePayload,
    db: Session = Depends(get_db),
):
    """
    Update satellite information.

    Allows updating the satellite's name, launch date, and/or status.
    Only provided fields will be updated.

    Args:
        satellite_id: The ID of the satellite to update.
        name: Optional new name for the satellite.
        launch_date: Optional new launch date.
        db: Database session dependency.

    Returns:
        The updated satellite.

    Raises:
        HTTPException: 404 if the satellite or status is not found.
        HTTPException: 400 if the new name conflicts or status value is invalid.
    """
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
    """
    Deactivate a satellite by changing its status to DEACTIVATED.

    This endpoint does not delete the satellite from the database, it only
    marks it as deactivated by updating its status.

    Args:
        satellite_id: The ID of the satellite to deactivate.
        db: Database session dependency.

    Returns:
        The deactivated satellite with updated status.

    Raises:
        HTTPException: 404 if the satellite is not found.
        HTTPException: 400 if the satellite is already deactivated.
    """
    satellite = db.query(Satellite).filter(Satellite.id == satellite_id).first()
    if not satellite:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Satellite with id {satellite_id} not found",
        )

    # Get DEACTIVATED status
    deactivated_status = (
        db.query(Status).filter(Status.value == StatusValue.DEACTIVATED.value).first()
    )
    if not deactivated_status:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="DEACTIVATED status not found in database",
        )

    # Check if already deactivated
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
    """
    Activate an existing satellite by changing its status to REACHABLE.

    This endpoint is used to activate satellites that already exist in the database.
    It's not possible to create a satellite from scratch through this API.

    Args:
        satellite_id: The ID of the satellite to activate.
        db: Database session dependency.

    Returns:
        The activated satellite with updated status.

    Raises:
        HTTPException: 404 if the satellite is not found.
        HTTPException: 400 if the satellite is already active.
    """
    satellite = db.query(Satellite).filter(Satellite.id == satellite_id).first()
    if not satellite:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Satellite with id {satellite_id} not found",
        )

    # Get REACHABLE status
    reachable_status = (
        db.query(Status).filter(Status.value == StatusValue.REACHABLE.value).first()
    )
    if not reachable_status:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="REACHABLE status not found in database",
        )

    # Check if already active
    if satellite.status_id == reachable_status.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Satellite '{satellite.name}' is already active",
        )

    satellite.status_id = reachable_status.id
    db.commit()
    db.refresh(satellite)
    return satellite
