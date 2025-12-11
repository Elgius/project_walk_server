from uuid import UUID
from fastapi import APIRouter, HTTPException

from app.models.common import APIResponse
from app.models.business import BusinessCreateRequest, BusinessProfileUpdate
from app.services import business_service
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
