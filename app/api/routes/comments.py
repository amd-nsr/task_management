from fastapi import APIRouter, Depends
from app.api.deps import get_comment_service, get_current_user


router = APIRouter(prefix="/comments", tags=["comments"])


@router.post("")
async def add_comment(
    content: str,
    task_id: int,
    user=Depends(get_current_user),
    service=Depends(get_comment_service)
):
    return await service.add_comment(content, task_id, user["sub"])


@router.get("/task/{task_id}")
async def get_comments(
    task_id: int,
    service=Depends(get_comment_service)
):
    return await service.get_comments(task_id)