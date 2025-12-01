from fastapi import APIRouter
from backend.apis.empresas.router import router as empresas_router

api_router = APIRouter()
api_router.include_router(empresas_router)
