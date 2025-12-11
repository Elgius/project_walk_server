from uuid import UUID
from typing import Optional

from app.db import get_supabase_client
from app.models.business import (
    BusinessProfileResponse,
    BusinessProfileUpdate,
    BusinessCreateRequest,
)
from app.models.user import UserResponse


async def create_business(data: BusinessCreateRequest) -> dict:
    """Create a business user and profile in a single transaction"""
    client = get_supabase_client()

    # Create the user with type='business'
    user_data = {"user_type": "business"}
    if data.display_name is not None:
        user_data["display_name"] = data.display_name

    user_response = client.table("users").insert(user_data).execute()
    user = UserResponse(**user_response.data[0])

    # Create the business profile
    profile_data = {
        "user_id": str(user.user_id),
        "business_name": data.business_name,
    }
    if data.description is not None:
        profile_data["description"] = data.description
    if data.logo_url is not None:
        profile_data["logo_url"] = data.logo_url
    if data.address is not None:
        profile_data["address"] = data.address
    if data.phone is not None:
        profile_data["phone"] = data.phone
    if data.email is not None:
        profile_data["email"] = data.email

    profile_response = client.table("business_profiles").insert(profile_data).execute()
    profile = BusinessProfileResponse(**profile_response.data[0])

    return {"user": user, "profile": profile}


async def get_business_profile(user_id: UUID) -> Optional[BusinessProfileResponse]:
    """Get a business profile by user_id"""
    client = get_supabase_client()

    # First check if the user exists and is active
    user_response = (
        client.table("users")
        .select("*")
        .eq("user_id", str(user_id))
        .eq("is_active", True)
        .eq("user_type", "business")
        .single()
        .execute()
    )

    if not user_response.data:
        return None

    # Get the business profile
    profile_response = (
        client.table("business_profiles")
        .select("*")
        .eq("user_id", str(user_id))
        .single()
        .execute()
    )

    if not profile_response.data:
        return None

    return BusinessProfileResponse(**profile_response.data)


async def get_all_business_profiles(
    limit: int = 50, offset: int = 0
) -> list[BusinessProfileResponse]:
    """Get all active business profiles"""
    client = get_supabase_client()

    # Get active business users
    users_response = (
        client.table("users")
        .select("user_id")
        .eq("user_type", "business")
        .eq("is_active", True)
        .execute()
    )

    if not users_response.data:
        return []

    user_ids = [str(u["user_id"]) for u in users_response.data]

    # Get their profiles
    profiles_response = (
        client.table("business_profiles")
        .select("*")
        .in_("user_id", user_ids)
        .order("created_at", desc=True)
        .range(offset, offset + limit - 1)
        .execute()
    )

    return [BusinessProfileResponse(**p) for p in profiles_response.data]


async def update_business_profile(
    user_id: UUID, data: BusinessProfileUpdate
) -> Optional[BusinessProfileResponse]:
    """Update a business profile"""
    client = get_supabase_client()

    # Verify user exists and is active business
    user_response = (
        client.table("users")
        .select("*")
        .eq("user_id", str(user_id))
        .eq("is_active", True)
        .eq("user_type", "business")
        .single()
        .execute()
    )

    if not user_response.data:
        return None

    update_data = data.model_dump(exclude_unset=True)
    if not update_data:
        return await get_business_profile(user_id)

    update_data["updated_at"] = "now()"

    response = (
        client.table("business_profiles")
        .update(update_data)
        .eq("user_id", str(user_id))
        .execute()
    )

    if not response.data:
        return None

    return BusinessProfileResponse(**response.data[0])


async def soft_delete_business(user_id: UUID) -> bool:
    """Soft delete a business by setting is_active to False"""
    client = get_supabase_client()

    response = (
        client.table("users")
        .update({"is_active": False})
        .eq("user_id", str(user_id))
        .eq("user_type", "business")
        .eq("is_active", True)
        .execute()
    )

    return len(response.data) > 0
