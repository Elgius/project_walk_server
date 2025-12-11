from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel


class UserCreate(BaseModel):
    display_name: Optional[str] = None
    user_type: Optional[str] = "user"


class UserUpdate(BaseModel):
    display_name: Optional[str] = None
    points: Optional[int] = None
    user_type: Optional[str] = None
    is_active: Optional[bool] = None


class UserResponse(BaseModel):
    user_id: UUID
    display_name: Optional[str] = None
    points: int = 0
    user_type: str = "user"
    is_active: bool = True
    created_at: datetime
