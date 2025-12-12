from uuid import UUID
from fastapi import APIRouter, HTTPException
from rich.console import Console

from app.models.common import APIResponse
from app.models.user import UserCreate, UserUpdate
from app.services import user_service
from app.utils.logger import log_endpoint_call

console = Console()
router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users(limit: int = 50, offset: int = 0) -> APIResponse:
    log_endpoint_call("GET", "/users/")
    result = await user_service.get_all_users(limit=limit, offset=offset)
    console.log(f"[green]Successfully retrieved {len(result) if result else 0} users[/]")
    return APIResponse(success=True, data=result)


@router.get("/{user_id}")
async def get_user(user_id: UUID) -> APIResponse:
    log_endpoint_call("GET", f"/users/{user_id}", str(user_id))
    result = await user_service.get_user(user_id)
    if not result:
        console.log(f"[bold red]User not found:[/] {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    console.log(f"[green]Successfully retrieved user:[/] {user_id}")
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
        console.log(f"[bold red]User not found for update:[/] {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    console.log(f"[green]Successfully updated user:[/] {user_id}")
    return APIResponse(success=True, data=result)


@router.delete("/{user_id}")
async def delete_user(user_id: UUID) -> APIResponse:
    log_endpoint_call("DELETE", f"/users/{user_id}", str(user_id))
    success = await user_service.delete_user(user_id)
    if not success:
        console.log(f"[bold red]User not found for deletion:[/] {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    console.log(f"[green]Successfully deleted user:[/] {user_id}")
    return APIResponse(success=True, data={"deleted": True})
