from sqlalchemy import select
from app.models.membership import Membership

from .base import BaseRepository


class MembershipRepository(BaseRepository):

    async def is_member(self, user_id: int, project_id: int):
        result = await self.db.execute(
            select(Membership).where(
                Membership.user_id == user_id,
                Membership.project_id == project_id
            )
        )
        return result.scalars().first() is not None

    async def add_member(self, membership: Membership):
        self.db.add(membership)
        await self.db.commit()
        return membership
