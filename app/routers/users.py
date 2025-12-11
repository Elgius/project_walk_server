from uuid import UUID
from fastapi import APIRouter, HTTPException
from rich.console import Console

from app.models.common import APIResponse
from app.models.user import UserCreate, UserUpdate
from app.services import user_service

console = Console()
router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users(limit: int = 50, offset: int = 0) -> APIResponse:
    console.log(f"[bold blue]GET /users[/] - Fetching users (limit={limit}, offset={offset})")
    result = await user_service.get_all_users(limit=limit, offset=offset)
    console.log(f"[green]Successfully retrieved {len(result) if result else 0} users[/]")
    return APIResponse(success=True, data=result)


@router.get("/{user_id}")
async def get_user(user_id: UUID) -> APIResponse:
    console.log(f"[bold blue]GET /users/{user_id}[/] - Fetching user")
    result = await user_service.get_user(user_id)
    if not result:
        console.log(f"[bold red]User not found:[/] {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    console.log(f"[green]Successfully retrieved user:[/] {user_id}")
    return APIResponse(success=True, data=result)


@router.post("/")
async def create_user(user: UserCreate) -> APIResponse:
    console.log(f"[bold blue]POST /users[/] - Creating user with display_name: {user.display_name}")
    result = await user_service.create_user(user.display_name)
    console.log(f"[green]Successfully created user:[/] {result}")
    return APIResponse(success=True, data=result)


@router.patch("/{user_id}")
async def update_user(user_id: UUID, user: UserUpdate) -> APIResponse:
    console.log(f"[bold blue]PATCH /users/{user_id}[/] - Updating user with data: {user.model_dump(exclude_unset=True)}")
    result = await user_service.update_user(user_id, user)
    if not result:
        console.log(f"[bold red]User not found for update:[/] {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    console.log(f"[green]Successfully updated user:[/] {user_id}")
    return APIResponse(success=True, data=result)


@router.delete("/{user_id}")
async def delete_user(user_id: UUID) -> APIResponse:
    console.log(f"[bold blue]DELETE /users/{user_id}[/] - Deleting user")
    success = await user_service.delete_user(user_id)
    if not success:
        console.log(f"[bold red]User not found for deletion:[/] {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    console.log(f"[green]Successfully deleted user:[/] {user_id}")
    return APIResponse(success=True, data={"deleted": True})
