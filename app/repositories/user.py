from sqlalchemy import select
from app.models.user import User

from .base import BaseRepository


class UserRepository(BaseRepository):

    async def get_by_id(self, id:int):

        query = select(User).where(User.id == id)
        result = await self.db.execute(query)
        
        return result.scalars().first()


    async def get_by_email(self, email: str):
        result = await self.db.execute(
            select(User).where(User.email == email)
        )
        return result.scalars().first()


    async def create(self, user: User):
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        return user
    