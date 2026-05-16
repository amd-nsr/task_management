from fastapi import FastAPI

from app.core.exceptions import AppException
from app.core.handlers import app_exception_handler

from app.api.routes import auth, users, projects, tasks, comments

app = FastAPI()

app.add_exception_handler(AppException, app_exception_handler)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(projects.router)
app.include_router(tasks.router)
app.include_router(comments.router)


