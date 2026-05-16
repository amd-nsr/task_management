from sqlalchemy import select, func
from app.models.project import Project
from app.models.membership import Membership

from .base import BaseRepository


class ProjectRepository(BaseRepository):

    async def get_by_id(self, project_id: int):
        result = await self.db.execute(
            select(Project).where(Project.id == project_id)
        )
        return result.scalars().first()

    async def create(self, project: Project):
        self.db.add(project)
        await self.db.commit()
        await self.db.refresh(project)
        return project


    async def list_projects(self, user_id: int, limit: int, offset: int):

        base_query = (
            select(Project)
            .join(Membership)
            .where(Membership.user_id == user_id)
        )

        total_result = await self.db.execute(
            select(func.count()).select_from(base_query.subquery())
        )
        total = total_result.scalar()

        result = await self.db.execute(
            base_query.offset(offset).limit(limit)
        )

        items = result.scalars().all()

        return items, total