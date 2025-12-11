from fastapi import APIRouter

from app.models.common import APIResponse
from app.models.reward import RewardRedeemRequest
from app.services import reward_service

router = APIRouter(prefix="/rewards", tags=["rewards"])


@router.get("/")
async def get_all_rewards() -> APIResponse:
    result = await reward_service.get_all_rewards()
    return APIResponse(success=True, data=result)


@router.post("/redeem")
async def redeem_reward(request: RewardRedeemRequest) -> APIResponse:
    result = await reward_service.redeem_reward(request.user_id, request.reward_id)
    return APIResponse(success=True, data=result)
