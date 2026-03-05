from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from app.models.enums import UserRole

class UserBase(BaseModel):
    full_name: str = Field(..., max_length=255)
    email: EmailStr


# ----------------------------
# Create
# ----------------------------
class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    role: UserRole = UserRole.MEMBER


# ----------------------------
# Update
# ----------------------------
class UserUpdate(BaseModel):
    full_name: str | None = None
    role: UserRole | None = None
    is_active: bool | None = None


# ----------------------------
# Login
# ----------------------------
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ----------------------------
# Response
# ----------------------------
class UserOut(UserBase):
    id: int
    role: UserRole
    is_active: bool
    is_verified: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ----------------------------
# Token
# ----------------------------
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"