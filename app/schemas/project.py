from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional


# ----------------------------
# Base
# ----------------------------
class ProjectBase(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


# ----------------------------
# Create
# ----------------------------
class ProjectCreate(ProjectBase):
    member_ids: List[int] = []


# ----------------------------
# Update
# ----------------------------
class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


# ----------------------------
# Member Info
# ----------------------------
class ProjectMemberInfo(BaseModel):
    user_id: int
    role: str

    class Config:
        from_attributes = True


# ----------------------------
# Response
# ----------------------------
class ProjectOut(ProjectBase):
    id: int
    created_by: int
    created_at: datetime
    updated_at: datetime | None = None

    class Config:
        from_attributes = True


# ----------------------------
# Detailed Response
# ----------------------------
class ProjectDetail(ProjectOut):
    members: List[ProjectMemberInfo] = []