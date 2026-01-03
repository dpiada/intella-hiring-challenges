from fastapi import APIRouter

from src.database import check_db
import typing as T

router = APIRouter()


@router.get(
    "/health",
    responses={
        200: {
            "description": "Healthcheck ok",
            "content": {
                "application/json": {"example": {"web_server": "ok", "database": "ok"}}
            },
        }
    },
)
async def health_check() -> T.Dict[str, str]:
    """
    Retrieve an health check of web server and the availability of database.


    Returns:
        Dict with web_server ok and database ok or ko

    Example:
        GET /heath
    """
    return {
        "web_server": "ok", 
        "database": "ok" if check_db() else "ko"
        }
