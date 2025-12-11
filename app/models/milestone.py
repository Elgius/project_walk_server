from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel


class MilestoneResponse(BaseModel):
    milestone_id: UUID
    step_threshold: int
    points_awarded: int
    title: str
    description: Optional[str] = None
    index: int = 0
    is_deleted: bool = False


class MilestoneCreate(BaseModel):
    title: str
    step_threshold: int
    points_awarded: int
    description: Optional[str] = None
    index: Optional[int] = 0


class MilestoneUpdate(BaseModel):
    title: Optional[str] = None
    step_threshold: Optional[int] = None
    points_awarded: Optional[int] = None
    description: Optional[str] = None
    index: Optional[int] = None


class MilestoneClaimRequest(BaseModel):
    user_id: UUID
    milestone_id: UUID


class MilestoneClaimResponse(BaseModel):
    claim_id: UUID
    user_id: UUID
    milestone_id: UUID
    claimed_at: datetime
    points_awarded: int
