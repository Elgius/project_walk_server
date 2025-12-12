from uuid import UUID
from typing import Optional

from app.db import get_supabase_client
from app.models.user import UserResponse, UserUpdate


async def get_user(user_id: UUID, include_inactive: bool = False) -> Optional[UserResponse]:
    client = get_supabase_client()
    query = client.table("users").select("*").eq("user_id", str(user_id))

    if not include_inactive:
        query = query.eq("is_active", True)

    response = query.single().execute()

    if not response.data:
        return None

    return UserResponse(**response.data)


async def get_all_users(limit: int = 50, offset: int = 0, include_inactive: bool = False) -> list[UserResponse]:
    client = get_supabase_client()
    query = client.table("users").select("*")

    if not include_inactive:
        query = query.eq("is_active", True)

    response = (
        query
        .order("created_at", desc=True)
        .range(offset, offset + limit - 1)
        .execute()
    )

    return [UserResponse(**user) for user in response.data]


async def create_user(display_name: Optional[str] = None, user_type: str = "user") -> UserResponse:
    client = get_supabase_client()
    data = {"user_type": user_type}
    if display_name is not None:
        data["display_name"] = display_name

    response = client.table("users").insert(data).execute()

    return UserResponse(**response.data[0])


async def update_user(user_id: UUID, user_data: UserUpdate) -> Optional[UserResponse]:
    client = get_supabase_client()

    update_data = user_data.model_dump(exclude_unset=True)
    if not update_data:
        return await get_user(user_id)

    response = (
        client.table("users")
        .update(update_data)
        .eq("user_id", str(user_id))
        .execute()
    )

    if not response.data:
        return None

    return UserResponse(**response.data[0])


async def delete_user(user_id: UUID) -> bool:
    """Soft delete a user by setting is_active to False"""
    client = get_supabase_client()
    response = (
        client.table("users")
        .update({"is_active": False})
        .eq("user_id", str(user_id))
        .eq("is_active", True)
        .execute()
    )

    return len(response.data) > 0
