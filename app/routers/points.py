from uuid import UUID
from fastapi import APIRouter

from app.models.common import APIResponse
from app.models.points import PointsAddRequest
from app.services import points_service

router = APIRouter(prefix="/points", tags=["points"])


@router.get("/{user_id}")
async def get_points(user_id: UUID) -> APIResponse:
    result = await points_service.get_points(user_id)
    return APIResponse(success=True, data=result)


@router.post("/add")
async def add_points(request: PointsAddRequest) -> APIResponse:
    result = await points_service.add_points(request.user_id, request.points)
    return APIResponse(success=True, data=result)
