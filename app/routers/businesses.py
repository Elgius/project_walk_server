from uuid import UUID
from fastapi import APIRouter, HTTPException

from app.models.common import APIResponse
from app.models.business import BusinessCreateRequest, BusinessProfileUpdate
from app.models.reward import RewardCreate, RewardUpdate
from app.services import business_service, reward_service
from app.utils.logger import log_endpoint_call

router = APIRouter(prefix="/businesses", tags=["businesses"])


@router.post("/")
async def create_business(data: BusinessCreateRequest) -> APIResponse:
    log_endpoint_call("POST", "/businesses/")
    result = await business_service.create_business(data)
    return APIResponse(success=True, data=result)


@router.get("/")
async def list_businesses(limit: int = 50, offset: int = 0) -> APIResponse:
    log_endpoint_call("GET", "/businesses/")
    result = await business_service.get_all_business_profiles(limit=limit, offset=offset)
    return APIResponse(success=True, data=result)


@router.get("/{user_id}")
async def get_business(user_id: UUID) -> APIResponse:
    log_endpoint_call("GET", f"/businesses/{user_id}", str(user_id))
    result = await business_service.get_business_profile(user_id)
    if not result:
        raise HTTPException(status_code=404, detail="Business not found")
    return APIResponse(success=True, data=result)


@router.patch("/{user_id}")
async def update_business(user_id: UUID, data: BusinessProfileUpdate) -> APIResponse:
    log_endpoint_call("PATCH", f"/businesses/{user_id}", str(user_id))
    result = await business_service.update_business_profile(user_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Business not found")
    return APIResponse(success=True, data=result)


@router.delete("/{user_id}")
async def delete_business(user_id: UUID) -> APIResponse:
    log_endpoint_call("DELETE", f"/businesses/{user_id}", str(user_id))
    success = await business_service.soft_delete_business(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Business not found")
    return APIResponse(success=True, data={"deleted": True})


# Business Reward/Coupon Management Endpoints

@router.get("/{user_id}/rewards")
async def get_business_rewards(user_id: UUID) -> APIResponse:
    """Get all rewards/coupons created by this business"""
    log_endpoint_call("GET", f"/businesses/{user_id}/rewards", str(user_id))
    # Verify business exists
    business = await business_service.get_business_profile(user_id)
    if not business:
        raise HTTPException(status_code=404, detail="Business not found")

    result = await reward_service.get_business_rewards(user_id)
    return APIResponse(success=True, data=result)


@router.post("/{user_id}/rewards")
async def create_business_reward(user_id: UUID, data: RewardCreate) -> APIResponse:
    """Create a new reward/coupon for this business"""
    log_endpoint_call("POST", f"/businesses/{user_id}/rewards", str(user_id))
    # Verify business exists
    business = await business_service.get_business_profile(user_id)
    if not business:
        raise HTTPException(status_code=404, detail="Business not found")

    result = await reward_service.create_business_reward(user_id, data)
    return APIResponse(success=True, data=result)


@router.patch("/{user_id}/rewards/{reward_id}")
async def update_business_reward(
    user_id: UUID, reward_id: UUID, data: RewardUpdate
) -> APIResponse:
    """Update a reward/coupon owned by this business"""
    log_endpoint_call("PATCH", f"/businesses/{user_id}/rewards/{reward_id}", str(user_id))
    # Verify business exists
    business = await business_service.get_business_profile(user_id)
    if not business:
        raise HTTPException(status_code=404, detail="Business not found")

    result = await reward_service.update_business_reward(user_id, reward_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Reward not found or not owned by this business")
    return APIResponse(success=True, data=result)


@router.delete("/{user_id}/rewards/{reward_id}")
async def delete_business_reward(user_id: UUID, reward_id: UUID) -> APIResponse:
    """Delete a reward/coupon owned by this business"""
    log_endpoint_call("DELETE", f"/businesses/{user_id}/rewards/{reward_id}", str(user_id))
    # Verify business exists
    business = await business_service.get_business_profile(user_id)
    if not business:
        raise HTTPException(status_code=404, detail="Business not found")

    success = await reward_service.delete_business_reward(user_id, reward_id)
    if not success:
        raise HTTPException(status_code=404, detail="Reward not found or not owned by this business")
    return APIResponse(success=True, data={"deleted": True})
