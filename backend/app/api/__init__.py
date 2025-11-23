from fastapi import APIRouter

from app.api.routes import incidents_router

api_router = APIRouter(prefix="/api")
api_router.include_router(incidents_router)
