from fastapi import APIRouter
from app.core.database import check_db_connection

router = APIRouter()

@router.get("/live")
def live():
    return {"status": "alive"}

@router.get("/ready")
def ready():
    try:
        check_db_connection()
        return {
            "status": "ready",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "not_ready",
            "database": "disconnected",
            "error": str(e)
        }