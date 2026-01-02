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
                "application/json": {
                    "example": {
                        "web_server": "ok",
                        "database": "ok"
                    }
                }
            },
        }
    }
)
async def health_check() -> T.Dict[str, str]:
    """
    The function `health_check` returns a dictionary with the health condition of the system

    :return: A dictionary with the key "web_server", "web_server" and value "ok" is being returned.
    """
    return {
        "web_server": "ok",
        "database": "ok" if check_db() else "ko"
    }