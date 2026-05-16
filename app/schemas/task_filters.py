from pydantic import BaseModel
from typing import Optional


class TaskFilter(BaseModel):
    status: Optional[str] = None
    assigned_to: Optional[int] = None
