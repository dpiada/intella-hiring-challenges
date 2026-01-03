from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from src.database import get_db
from src.models.telemetry_data import TelemetryData
from src.models.parameter import Parameter
from src.schemas.telemetry_data import (
    TelemetryDataBasePaginatedResponse,
    TelemetryDataBase,
)

from typing import List, Optional
from datetime import datetime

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
    """
    Retrieve a paginated and filtered list of telemetry data.

    This endpoint supports multiple filtering options to query telemetry data
    by parameters, units, and time ranges. Results are ordered by parameter_id
    in descending order.

    Args:
        parameter_ids: Optional list of parameter IDs to filter by. If provided,
                      only telemetry data matching these parameter IDs will be returned.
        unit: Optional unit ID to filter by. Filters telemetry data by the unit
             associated with the parameter.
        start_time: Optional start datetime (inclusive). Filters telemetry data
                   with timestamps greater than or equal to this value.
        end_time: Optional end datetime (inclusive). Filters telemetry data
                 with timestamps less than or equal to this value.
        page: The page number to retrieve (minimum: 1, default: 1).
        page_size: Number of items per page (minimum: 1, maximum: 100, default: 10).
        db: Database session dependency.

    Returns:
        TelemetryDataBasePaginatedResponse: A dictionary containing:
            - total: Total number of telemetry records matching the filters.
            - page: Current page number.
            - page_size: Number of items per page.
            - items: List of telemetry data objects for the current page,
                    ordered by parameter_id in descending order.

    Example:
        GET /telemetry?parameter_ids=1&parameter_ids=2&unit=5&start_time=2024-01-01T00:00:00&end_time=2024-01-31T23:59:59&page=1&page_size=50
    """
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
