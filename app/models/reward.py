from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel


class RewardResponse(BaseModel):
    reward_id: UUID
    title: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    required_points: int
    is_active: bool = True


class RewardRedeemRequest(BaseModel):
    user_id: UUID
    reward_id: UUID


class RedemptionResponse(BaseModel):
    redemption_id: UUID
    user_id: UUID
    reward_id: UUID
    redeemed_at: datetime
