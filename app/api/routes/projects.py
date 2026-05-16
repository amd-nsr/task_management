from fastapi import APIRouter, Depends
from app.api.deps import get_project_service, get_current_user, get_pagination_params

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("")
async def create_project(
    name: str,
    description: str,
    user=Depends(get_current_user),
    service=Depends(get_project_service)
):
    return await service.create_project(name, description, user["sub"])


@router.get("")
async def list_projects(
    user=Depends(get_current_user),
    pagination=Depends(get_pagination_params),
    service=Depends(get_project_service)
):
    data = await service.get_user_projects(user["sub"], pagination)

    return {
        "success": True,
        "data": data
    }


@router.get("/{project_id}")
async def get_project(
    project_id: int,
    user=Depends(get_current_user),
    service=Depends(get_project_service)
):
    return await service.get_project(project_id, user["sub"])