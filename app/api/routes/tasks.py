from fastapi import APIRouter, Depends
from app.api.deps import get_task_service, get_current_user, get_task_filters, get_pagination_params

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("")
async def create_task(
    title: str,
    project_id: int,
    user=Depends(get_current_user),
    service=Depends(get_task_service)
):
    return await service.create_task(title, project_id, user["sub"])


@router.get("/project/{project_id}")
async def get_tasks_by_project(
    project_id: int,
    user=Depends(get_current_user),
    service=Depends(get_task_service)
):
    return await service.get_tasks_by_project(project_id, user["sub"])


@router.get("")
async def list_tasks(
    project_id: int,
    user=Depends(get_current_user),
    filters=Depends(get_task_filters),
    pagination=Depends(get_pagination_params),
    service=Depends(get_task_service)
):
    data = await service.list_tasks(
        project_id,
        user["sub"],
        filters,
        pagination
    )

    return {
        "success": True,
        "data": data
    }