from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from src.database import get_db
from src.models.unit import Unit
from src.schemas.unit import UnitRiched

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
