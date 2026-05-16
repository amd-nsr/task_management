from fastapi import APIRouter, Depends
from app.api.deps import get_current_user, get_user_service
from app.models.user import User
from app.services.user import UserService


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/{user_id}")
async def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    return await service.get_user(user_id)
