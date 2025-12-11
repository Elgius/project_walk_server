from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel


class UserCreate(BaseModel):
    display_name: Optional[str] = None


class UserUpdate(BaseModel):
    display_name: Optional[str] = None
    points: Optional[int] = None


class UserResponse(BaseModel):
    user_id: UUID
    display_name: Optional[str] = None
    points: int = 0
    created_at: datetime
