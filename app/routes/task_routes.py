from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.task import TaskCreate, TaskOut, TaskUpdate
from app.models.task import Task
from app.models.task_assignee import TaskAssignee
from app.models.project_member import ProjectMember
from app.utils.jwt_handler import get_current_user
from app.models.user import User

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def check_project_membership(db: Session, project_id: int, user_id: int):
    member = (
        db.query(ProjectMember)
        .filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id,
        )
        .first()
    )
    if not member:
        raise HTTPException(status_code=403, detail="Not project member")


# -----------------------------
# Create Task
# -----------------------------
@router.post("/", response_model=TaskOut)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    check_project_membership(db, data.project_id, current_user.id)

    task = Task(
        title=data.title,
        description=data.description,
        project_id=data.project_id,
        priority=data.priority,
        due_date=data.due_date,
        created_by=current_user.id,
    )
    db.add(task)
    db.commit()
    db.refresh(task)

    for uid in data.assignee_ids:
        db.add(TaskAssignee(task_id=task.id, user_id=uid))

    db.commit()
    return task


# -----------------------------
# Update Task
# -----------------------------
@router.patch("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    check_project_membership(db, task.project_id, current_user.id)

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task