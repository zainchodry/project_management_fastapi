from sqlalchemy import Column, Integer, ForeignKey, Enum, UniqueConstraint
from app.database import Base
from app.models.enums import ProjectRole


class ProjectMember(Base):
    __tablename__ = "project_members"
    __table_args__ = (
        UniqueConstraint("project_id", "user_id", name="unique_project_user"),
    )

    id = Column(Integer, primary_key=True)

    project_id = Column(Integer, ForeignKey("projects.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    role = Column(Enum(ProjectRole), default=ProjectRole.MEMBER)