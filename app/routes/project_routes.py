from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.project import ProjectCreate, ProjectOut
from app.models.project import Project
from app.models.project_member import ProjectMember
from app.models.enums import UserRole, ProjectRole
from app.utils.jwt_handler import get_current_user, require_roles
from app.models.user import User

router = APIRouter(prefix="/projects", tags=["Projects"])


# -----------------------------
# Create Project
# -----------------------------
@router.post("/", response_model=ProjectOut)
def create_project(
    data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.ADMIN, UserRole.MANAGER)
    ),
):
    project = Project(
        name=data.name,
        description=data.description,
        created_by=current_user.id,
        start_date=data.start_date,
        end_date=data.end_date,
    )
    db.add(project)
    db.commit()
    db.refresh(project)

    # add owner as member
    member = ProjectMember(
        project_id=project.id,
        user_id=current_user.id,
        role=ProjectRole.OWNER,
    )
    db.add(member)

    # add additional members
    for uid in data.member_ids:
        db.add(
            ProjectMember(
                project_id=project.id,
                user_id=uid,
                role=ProjectRole.MEMBER,
            )
        )

    db.commit()
    return project


# -----------------------------
# List My Projects
# -----------------------------
@router.get("/", response_model=List[ProjectOut])
def list_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Project)
        .join(ProjectMember, ProjectMember.project_id == Project.id)
        .filter(ProjectMember.user_id == current_user.id)
        .all()
    )