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
    is_deleted: bool = False
    business_id: Optional[UUID] = None


class RewardCreate(BaseModel):
    title: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    required_points: int
    is_active: bool = True


class RewardUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    required_points: Optional[int] = None
    is_active: Optional[bool] = None


class RewardRedeemRequest(BaseModel):
    user_id: UUID
    reward_id: UUID


class RedemptionResponse(BaseModel):
    redemption_id: UUID
    user_id: UUID
    reward_id: UUID
    redeemed_at: datetime
