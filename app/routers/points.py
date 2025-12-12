from uuid import UUID
from fastapi import APIRouter

from app.models.common import APIResponse
from app.models.points import PointsAddRequest
from app.services import points_service
from app.utils.logger import log_endpoint_call

router = APIRouter(prefix="/points", tags=["points"])


@router.get("/{user_id}")
async def get_points(user_id: UUID) -> APIResponse:
    log_endpoint_call("GET", f"/points/{user_id}", str(user_id))
    result = await points_service.get_points(user_id)
    return APIResponse(success=True, data=result)


@router.post("/add")
async def add_points(request: PointsAddRequest) -> APIResponse:
    log_endpoint_call("POST", "/points/add", str(request.user_id))
    result = await points_service.add_points(request.user_id, request.points)
    return APIResponse(success=True, data=result)
