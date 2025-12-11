from fastapi import APIRouter

from app.models.common import APIResponse
from app.models.milestone import MilestoneClaimRequest
from app.services import milestone_service

router = APIRouter(prefix="/milestones", tags=["milestones"])


@router.get("/")
async def get_all_milestones() -> APIResponse:
    result = await milestone_service.get_all_milestones()
    return APIResponse(success=True, data=result)


@router.post("/claim")
async def claim_milestone(request: MilestoneClaimRequest) -> APIResponse:
    result = await milestone_service.claim_milestone(request.user_id, request.milestone_id)
    return APIResponse(success=True, data=result)
