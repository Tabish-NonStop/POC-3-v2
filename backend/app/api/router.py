from fastapi import APIRouter

from app.api.routes.health import router as health_router
from app.api.routes.events import router as events_router
from app.api.routes.dashboard import router as dashboard_router

api_router = APIRouter()

api_router.include_router(health_router, prefix="/health", tags=["Health"])
api_router.include_router(events_router, prefix="/events", tags=["Events"])
api_router.include_router(dashboard_router, prefix="/dashboard", tags=["Dashboard"])