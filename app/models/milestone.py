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


class MilestoneClaimRequest(BaseModel):
    user_id: UUID
    milestone_id: UUID


class MilestoneClaimResponse(BaseModel):
    claim_id: UUID
    user_id: UUID
    milestone_id: UUID
    claimed_at: datetime
    points_awarded: int
