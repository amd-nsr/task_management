from fastapi import Depends, Header, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_token
from app.core.exceptions import AuthException

from app.db.database import get_db
from app.repositories.user import UserRepository
from app.schemas.pagination import PaginationParams
from app.schemas.task_filters import TaskFilter
from app.services.auth import AuthService


from app.repositories.project import ProjectRepository
from app.repositories.membership import MembershipRepository
from app.repositories.task import TaskRepository
from app.repositories.comment import CommentRepository

from app.services.user import UserService
from app.services.project import ProjectService
from app.services.task import TaskService
from app.services.comment import CommentService
from app.services.auth import AuthService



async def get_current_user(
    authorization: str = Header(...),
    db: AsyncSession = Depends(get_db),
):
    # 1. Extract token
    if not authorization.startswith("Bearer "):
        raise AuthException("Invalid authorization header")

    token = authorization.replace("Bearer ", "")

    # 2. Decode token
    payload = decode_token(token)

    if not payload:
        raise AuthException("Invalid or expired token")

    user_id = payload.get("sub")

    if not user_id:
        raise AuthException("Invalid token payload")

    # 3. Fetch user from DB
    repo = UserRepository(db)
    user = await repo.get_by_id(int(user_id))

    if not user:
        raise AuthException("User not found")

    return user


def get_auth_service(db: AsyncSession = Depends(get_db)):
    repo = UserRepository(db)
    return AuthService(repo)

def get_user_service(db=Depends(get_db)):
    return UserService(UserRepository(db))

def get_project_service(db=Depends(get_db)):
    return ProjectService(
        ProjectRepository(db),
        MembershipRepository(db)
    )

def get_task_service(db=Depends(get_db)):
    return TaskService(
        TaskRepository(db),
        MembershipRepository(db)
    )

def get_comment_service(db:Depends(get_db)):
    return CommentService(
        CommentRepository(db)
    )

# -----------------------------
def get_pagination_params(
    limit: int = Query(10, le=100),
    offset: int = Query(0)
):
    return PaginationParams(limit=limit, offset=offset)

def get_task_filters(
    status: str | None = None,
    assigned_to: int | None = None
):
    return TaskFilter(status=status, assigned_to=assigned_to)