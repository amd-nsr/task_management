from fastapi import APIRouter, Depends

from app.api.deps import get_auth_service
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register(email: str, password: str, service: AuthService = Depends(get_auth_service)):
    return await service.register(email, password)


@router.post("/login")
async def login(email: str, password: str, service=Depends(get_auth_service)):
    return await service.login(email, password)

