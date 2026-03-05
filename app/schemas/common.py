from pydantic import BaseModel
from datetime import datetime


class TimestampSchema(BaseModel):
    created_at: datetime
    updated_at: datetime | None = None

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    message: str


class PaginationParams(BaseModel):
    page: int = 1
    size: int = 10