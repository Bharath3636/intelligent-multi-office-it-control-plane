from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.core.database import engine, Base
from app.api.employees import router as employee_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Multi-site corporate IT automation and governance platform",
    lifespan=lifespan
)


app.include_router(employee_router)


@app.get("/")
def root():

    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "corporate-it-control-plane"
    }


@app.get("/ready")
def readiness_check():

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "database": "connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@app.get("/sites", tags=["Site Management"])
def list_sites():

    return {
        "sites": [
            {"name": "Phoenix", "code": "PHX"},
            {"name": "Memphis", "code": "MEM"},
            {"name": "New York", "code": "NYC"}
        ]
    }