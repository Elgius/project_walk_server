from uuid import UUID
from pydantic import BaseModel


class PointsResponse(BaseModel):
    points: int


class PointsAddRequest(BaseModel):
    user_id: UUID
    points: int
