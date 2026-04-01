from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api.router import api_router
from app.core.config import settings
from app.core.database import Base, engine

from app.models import nextflow_event  

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created")

    yield

    # Shutdown logic (optional)
    print("🛑 Shutting down application")


app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "message": f"{settings.APP_NAME} is running"
    }