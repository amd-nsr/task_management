from app.repositories.membership import MembershipRepository
from app.repositories.task import TaskRepository
from app.schemas.pagination import PaginationParams
from app.schemas.task_filters import TaskFilter

from app.models.task import Task

class TaskService:

    def __init__(self, task_repo:TaskRepository, membership_repo:MembershipRepository):
        self.task_repo = task_repo
        self.membership_repo = membership_repo

    async def create_task(self, title, project_id, user_id):

        is_member = await self.membership_repo.is_member(user_id, project_id)

        if not is_member:
            raise Exception("Not allowed")

        task = Task(
            title=title,
            project_id=project_id,
            assigned_to=user_id
        )

        return await self.task_repo.create(task)


    async def list_tasks(self, project_id, user_id, filters: TaskFilter, pagination: PaginationParams):

        is_member = await self.membership_repo.is_member(user_id, project_id)

        if not is_member:
            raise NotAllowedException()

        items, total = await self.task_repo.list_tasks(
            project_id,
            filters,
            pagination.limit,
            pagination.offset
        )

        return {
            "items": items,
            "total": total,
            "limit": pagination.limit,
            "offset": pagination.offset
        }