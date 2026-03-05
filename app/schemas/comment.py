from pydantic import BaseModel, Field
from datetime import datetime


# ----------------------------
# Create
# ----------------------------
class CommentCreate(BaseModel):
    task_id: int
    content: str = Field(..., min_length=1)


# ----------------------------
# Response
# ----------------------------
class CommentOut(BaseModel):
    id: int
    task_id: int
    user_id: int
    content: str
    created_at: datetime

    class Config:
        from_attributes = True