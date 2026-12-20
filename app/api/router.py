from fastapi import APIRouter

from app.api.routers.categories import router as categories_router

api_router = APIRouter()
api_router.include_router(categories_router)