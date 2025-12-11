from uuid import UUID
from fastapi import APIRouter, HTTPException

from app.models.common import APIResponse
from app.models.user import UserCreate, UserUpdate
from app.services import user_service
from app.utils.logger import log_endpoint_call

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users(limit: int = 50, offset: int = 0) -> APIResponse:
    log_endpoint_call("GET", "/users/")
    result = await user_service.get_all_users(limit=limit, offset=offset)
    return APIResponse(success=True, data=result)


@router.get("/{user_id}")
async def get_user(user_id: UUID) -> APIResponse:
    log_endpoint_call("GET", f"/users/{user_id}", str(user_id))
    result = await user_service.get_user(user_id)
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return APIResponse(success=True, data=result)


@router.post("/")
async def create_user(user: UserCreate) -> APIResponse:
    log_endpoint_call("POST", "/users/")
    result = await user_service.create_user(user.display_name, user.user_type)
    return APIResponse(success=True, data=result)


@router.patch("/{user_id}")
async def update_user(user_id: UUID, user: UserUpdate) -> APIResponse:
    log_endpoint_call("PATCH", f"/users/{user_id}", str(user_id))
    result = await user_service.update_user(user_id, user)
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return APIResponse(success=True, data=result)


@router.delete("/{user_id}")
async def delete_user(user_id: UUID) -> APIResponse:
    log_endpoint_call("DELETE", f"/users/{user_id}", str(user_id))
    success = await user_service.delete_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return APIResponse(success=True, data={"deleted": True})
