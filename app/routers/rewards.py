from fastapi import APIRouter

from app.models.common import APIResponse
from app.models.reward import RewardRedeemRequest
from app.services import reward_service
from app.utils.logger import log_endpoint_call

router = APIRouter(prefix="/rewards", tags=["rewards"])


@router.get("/")
async def get_all_rewards() -> APIResponse:
    log_endpoint_call("GET", "/rewards/")
    result = await reward_service.get_all_rewards()
    return APIResponse(success=True, data=result)


@router.post("/redeem")
async def redeem_reward(request: RewardRedeemRequest) -> APIResponse:
    log_endpoint_call("POST", "/rewards/redeem", str(request.user_id))
    result = await reward_service.redeem_reward(request.user_id, request.reward_id)
    return APIResponse(success=True, data=result)
