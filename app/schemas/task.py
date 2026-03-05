from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from app.models.enums import TaskStatus, TaskPriority


# ----------------------------
# Base
# ----------------------------
class TaskBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    priority: TaskPriority = TaskPriority.MEDIUM


# ----------------------------
# Create
# ----------------------------
class TaskCreate(TaskBase):
    project_id: int
    assignee_ids: List[int] = []


# ----------------------------
# Update
# ----------------------------
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[datetime] = None


# ----------------------------
# Assignee Info
# ----------------------------
class TaskAssigneeInfo(BaseModel):
    user_id: int

    class Config:
        from_attributes = True


# ----------------------------
# Response
# ----------------------------
class TaskOut(TaskBase):
    id: int
    project_id: int
    status: TaskStatus
    created_by: int
    created_at: datetime
    updated_at: datetime | None = None

    class Config:
        from_attributes = True


# ----------------------------
# Detailed
# ----------------------------
class TaskDetail(TaskOut):
    assignees: List[TaskAssigneeInfo] = []