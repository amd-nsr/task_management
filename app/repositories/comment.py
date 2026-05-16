from sqlalchemy import select
from app.models.comment import Comment

from .base import BaseRepository


class CommentRepository(BaseRepository):

    async def create(self, comment: Comment):
        self.db.add(comment)
        await self.db.commit()
        await self.db.refresh(comment)
        return comment

    async def get_by_task(self, task_id: int):
        result = await self.db.execute(
            select(Comment).where(Comment.task_id == task_id)
        )
        return result.scalars().all()
