from app.core.exceptions import NotFoundException

class UserService:

    def __init__(self, user_repo):
        self.user_repo = user_repo

    async def get_user(self, user_id: int):
        user = await self.user_repo.get_by_id(user_id)

        if not user:
            raise NotFoundException("User not found")

        return user
