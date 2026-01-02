from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from src.database import get_db
from src.models.unit import Unit  
from src.schemas.unit import UnitRiched

router = APIRouter()

@router.get("/unit/{id}/parameters", response_model=UnitRiched)
def get_given_satellite(id: int, db: Session = Depends(get_db)):
    unit = (
        db.query(Unit)
        .options(joinedload(Unit.parameters))
        .filter(Unit.id == id)
        .first()
    )
    
    if not unit:
        raise HTTPException(status_code=404, detail="Satellite not found")
    
    return unit



