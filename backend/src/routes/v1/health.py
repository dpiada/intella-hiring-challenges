from fastapi import APIRouter
import typing as T

router = APIRouter()


@router.get(
    "/health",
    responses={
        200: {
            "description": "Healthcheck ok",
            "content": {"application/json": {"example": {"status": "ok"}}},
        }
    },
)
async def health_check() -> T.Dict[str, str]:
    """
    Retrieve an health check of web server.


    Returns:
        Dict with ok

    Example:
        GET /heath
    """
    return {"status": "ok"}
