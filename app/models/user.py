from sqlalchemy import Column, Integer, String, Boolean, Enum, DateTime
from datetime import datetime
from app.database import Base
from app.models.enums import UserRole


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    # identity
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    # role
    role = Column(Enum(UserRole), default=UserRole.MEMBER)

    # status
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)

    # audit
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)