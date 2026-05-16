from app.models.user import User
from app.repositories.user import UserRepository
from app.core.security import create_access_token, hash_password, verify_password

class AuthService:

    def __init__(self, repo: UserRepository) -> None:
        self.repo = repo

    async def register(self, email, password):
        hashed_password = hash_password(password)
        user = User(email=email, password=hashed_password)
        await user = self.repo.create(user)
        return user


    async def login(self, email, password):
        user = await self.repo.get_by_email(email)
        
        if not user:
            return None

        if not verify_password(password, user.password):
            return None

        token = create_access_token(
            {
                "sub": str(user.id)
            }
        )
        return {"access_token": token}