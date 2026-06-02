from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check() -> dict:
    """Health check endpoint for monitoring and Cloud Run readiness probes."""
    return {"status": "ok"}
