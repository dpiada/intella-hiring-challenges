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

router = APIRouter()


@router.get("/unit/{id}/parameters", response_model=UnitRiched)
def get_given_satellite(id: int, db: Session = Depends(get_db)):
    """
    Retrieve detailed information about a specific unit with its parameters.

    This endpoint returns comprehensive unit data including all associated
    parameters using eager loading for optimal performance.

    Args:
        id: The unique identifier of the unit.
        db: Database session dependency.

    Returns:
        UnitRiched: The unit object with all related parameters loaded.

    Raises:
        HTTPException: 404 error if the unit with the specified ID
                    does not exist.

    Example:
        GET /unit/1/parameters
    """
    unit = (
        db.query(Unit)
        .options(joinedload(Unit.parameters))
        .filter(Unit.id == id)
        .first()
    )

    if not unit:
        raise HTTPException(status_code=404, detail="Satellite not found")

    return unit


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


@router.post(
    "/satellites/{satellite_id}/units",
    response_model=UnitBase,
    status_code=status.HTTP_201_CREATED,
)
def create_unit(
    satellite_id: int, unit: UnitUploadPayload, db: Session = Depends(get_db)
):
    """
    Create a new unit for a specific satellite.

    Args:
        satellite_id: The ID of the satellite to associate the unit with.
        unit: The unit data containing name and optional description.
        db: Database session dependency.

    Returns:
        The newly created unit.

    Raises:
        HTTPException: 400 if a unit with the same name already exists.
    """
    existing_unit = db.query(Unit).filter(Unit.name == unit.name).first()
    if existing_unit:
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
    """
    Update an existing unit.

    Args:
        unit_id: The ID of the unit to update.
        unit: The updated unit data.
        db: Database session dependency.

    Returns:
        The updated unit.

    Raises:
        HTTPException: 404 if the unit is not found.
        HTTPException: 400 if the new name conflicts with an existing unit.
    """
    db_unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not db_unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit with id {unit_id} not found",
        )

    # Check if new name conflicts with another unit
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
    """
    Delete a unit by ID.

    Args:
        unit_id: The ID of the unit to delete.
        db: Database session dependency.

    Returns:
        None

    Raises:
        HTTPException: 404 if the unit is not found.
    """
    db_unit = db.query(Unit).filter(Unit.id == unit_id).first()
    if not db_unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit with id {unit_id} not found",
        )

    db.delete(db_unit)
    db.commit()
    return None
