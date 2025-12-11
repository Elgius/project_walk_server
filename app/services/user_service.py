from uuid import UUID
from typing import Optional

from app.db import get_supabase_client
from app.models.user import UserResponse, UserUpdate


async def get_user(user_id: UUID) -> Optional[UserResponse]:
    client = get_supabase_client()
    response = client.table("users").select("*").eq("user_id", str(user_id)).single().execute()

    if not response.data:
        return None

    return UserResponse(**response.data)


async def get_all_users(limit: int = 50, offset: int = 0) -> list[UserResponse]:
    client = get_supabase_client()
    response = (
        client.table("users")
        .select("*")
        .order("created_at", desc=True)
        .range(offset, offset + limit - 1)
        .execute()
    )

    return [UserResponse(**user) for user in response.data]


async def create_user(display_name: Optional[str] = None) -> UserResponse:
    client = get_supabase_client()
    data = {}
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
    client = get_supabase_client()
    response = (
        client.table("users")
        .delete()
        .eq("user_id", str(user_id))
        .execute()
    )

    return len(response.data) > 0
