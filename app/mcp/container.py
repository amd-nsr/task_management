from contextlib import asynccontextmanager
from app.db.database import AsyncSessionLocal

from app.services.task import TaskService
from app.services.project import ProjectService
from app.services.auth import AuthService

from app.repositories.task import TaskRepository
from app.repositories.project import ProjectRepository
from app.repositories.user import UserRepository


@asynccontextmanager
async def get_container():
    async with AsyncSessionLocal as db_session:
        yield {
            "task_service": TaskService(TaskRepository(db_session)),
            "project_service": ProjectService(ProjectRepository(db_session)),
            "auth_service": AuthService(UserRepository(db_session)),
        }
