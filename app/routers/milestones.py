from fastapi import APIRouter

from app.models.common import APIResponse
from app.models.milestone import MilestoneClaimRequest
from app.services import milestone_service
from app.utils.logger import log_endpoint_call

router = APIRouter(prefix="/milestones", tags=["milestones"])


@router.get("/")
async def get_all_milestones() -> APIResponse:
    log_endpoint_call("GET", "/milestones/")
    result = await milestone_service.get_all_milestones()
    return APIResponse(success=True, data=result)


@router.post("/claim")
async def claim_milestone(request: MilestoneClaimRequest) -> APIResponse:
    log_endpoint_call("POST", "/milestones/claim", str(request.user_id))
    result = await milestone_service.claim_milestone(request.user_id, request.milestone_id)
    return APIResponse(success=True, data=result)
