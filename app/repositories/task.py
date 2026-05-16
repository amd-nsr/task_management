from sqlalchemy import select, func
from app.models.task import Task

from .base import BaseRepository


class TaskRepository(BaseRepository):

    async def get_by_project(self, project_id: int):
        result = await self.db.execute(
            select(Task).where(Task.project_id == project_id)
        )
        return result.scalars().all()

    async def create(self, task: Task):
        self.db.add(task)
        await self.db.commit()
        await self.db.refresh(task)
        return task


    async def list_tasks(self, project_id, filters, limit, offset):

        query = select(Task).where(Task.project_id == project_id)

        if filters.status:
            query = query.where(Task.status == filters.status)

        if filters.assigned_to:
            query = query.where(Task.assigned_to == filters.assigned_to)

        total_result = await self.db.execute(
            select(func.count()).select_from(query.subquery())
        )
        total = total_result.scalar()

        result = await self.db.execute(
            query.offset(offset).limit(limit)
        )

        items = result.scalars().all()

        return items, total