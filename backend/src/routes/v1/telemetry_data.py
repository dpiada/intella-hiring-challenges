import logging
from typing import List, Optional
from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from src.database import get_db
from src.models.telemetry_data import TelemetryData
from src.models.parameter import Parameter
from src.schemas.telemetry_data import (
    TelemetryDataBasePaginatedResponse,
    TelemetryDataBase,
)


from src.logger_config import setup_logging

router = APIRouter()


@router.get("/telemetry", response_model=TelemetryDataBasePaginatedResponse)
def list_telemetry(
    parameter_ids: Optional[List[int]] = Query(None),
    unit: Optional[int] = Query(None),
    start_time: Optional[datetime] = Query(None),
    end_time: Optional[datetime] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    logging.info(
        "Fetching telemetry data: parameters={parameter_ids}, unit={unit}, start_time={start_time}, end_time={end_time}"
    )

    offset = (page - 1) * page_size
    query = db.query(TelemetryData)

    if parameter_ids:
        query = query.filter(TelemetryData.parameter_id.in_(parameter_ids))

    if unit:
        query = query.join(TelemetryData.parameter).filter(Parameter.unit == unit)

    if start_time:
        query = query.filter(TelemetryData.timestamp >= start_time)

    if end_time:
        query = query.filter(TelemetryData.timestamp <= end_time)

    total = query.count()

    telemetry_items = (
        query.order_by(TelemetryData.parameter_id.desc())
        .offset(offset)
        .limit(page_size)
        .all()
    )

    items = [
        TelemetryDataBase(
            parameter_id=item.parameter_id, value=item.value, timestamp=item.timestamp
        )
        for item in telemetry_items
    ]

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": items,
    }
