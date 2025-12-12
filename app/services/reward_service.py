from uuid import UUID
from typing import Optional

from app.db import get_supabase_client
from app.models.reward import RewardResponse, RewardCreate, RewardUpdate, RedemptionResponse


async def get_all_rewards() -> list[RewardResponse]:
    client = get_supabase_client()
    response = (
        client.table("rewards")
        .select("*")
        .eq("is_deleted", False)
        .execute()
    )

    return [RewardResponse(**reward) for reward in response.data]


async def get_reward(reward_id: UUID) -> Optional[RewardResponse]:
    client = get_supabase_client()
    response = (
        client.table("rewards")
        .select("*")
        .eq("reward_id", str(reward_id))
        .eq("is_deleted", False)
        .single()
        .execute()
    )

    if not response.data:
        return None

    return RewardResponse(**response.data)


async def create_reward(reward_data: RewardCreate) -> RewardResponse:
    client = get_supabase_client()
    data = reward_data.model_dump()

    response = client.table("rewards").insert(data).execute()

    return RewardResponse(**response.data[0])


async def update_reward(reward_id: UUID, reward_data: RewardUpdate) -> Optional[RewardResponse]:
    client = get_supabase_client()

    update_data = reward_data.model_dump(exclude_unset=True)
    if not update_data:
        return await get_reward(reward_id)

    response = (
        client.table("rewards")
        .update(update_data)
        .eq("reward_id", str(reward_id))
        .eq("is_deleted", False)
        .execute()
    )

    if not response.data:
        return None

    return RewardResponse(**response.data[0])


async def delete_reward(reward_id: UUID) -> bool:
    client = get_supabase_client()
    response = (
        client.table("rewards")
        .update({"is_deleted": True})
        .eq("reward_id", str(reward_id))
        .eq("is_deleted", False)
        .execute()
    )

    return len(response.data) > 0


async def redeem_reward(user_id: UUID, reward_id: UUID) -> Optional[RedemptionResponse]:
    client = get_supabase_client()

    reward = await get_reward(reward_id)
    if not reward or not reward.is_active:
        return None

    user_response = client.table("users").select("points").eq("user_id", str(user_id)).single().execute()
    if not user_response.data:
        return None

    user_points = user_response.data["points"]
    if user_points < reward.required_points:
        return None

    new_points = user_points - reward.required_points
    client.table("users").update({"points": new_points}).eq("user_id", str(user_id)).execute()

    redemption_response = (
        client.table("redemptions")
        .insert({"user_id": str(user_id), "reward_id": str(reward_id)})
        .execute()
    )

    return RedemptionResponse(**redemption_response.data[0])


# Business reward management functions

async def get_business_rewards(business_id: UUID) -> list[RewardResponse]:
    """Get all rewards created by a specific business"""
    client = get_supabase_client()
    response = (
        client.table("rewards")
        .select("*")
        .eq("business_id", str(business_id))
        .eq("is_deleted", False)
        .execute()
    )

    return [RewardResponse(**reward) for reward in response.data]


async def create_business_reward(business_id: UUID, reward_data: RewardCreate) -> RewardResponse:
    """Create a reward for a specific business"""
    client = get_supabase_client()
    data = reward_data.model_dump()
    data["business_id"] = str(business_id)

    response = client.table("rewards").insert(data).execute()

    return RewardResponse(**response.data[0])


async def update_business_reward(
    business_id: UUID, reward_id: UUID, reward_data: RewardUpdate
) -> Optional[RewardResponse]:
    """Update a reward owned by a specific business"""
    client = get_supabase_client()

    update_data = reward_data.model_dump(exclude_unset=True)
    if not update_data:
        # If no updates, return current reward
        response = (
            client.table("rewards")
            .select("*")
            .eq("reward_id", str(reward_id))
            .eq("business_id", str(business_id))
            .eq("is_deleted", False)
            .single()
            .execute()
        )
        if not response.data:
            return None
        return RewardResponse(**response.data)

    response = (
        client.table("rewards")
        .update(update_data)
        .eq("reward_id", str(reward_id))
        .eq("business_id", str(business_id))
        .eq("is_deleted", False)
        .execute()
    )

    if not response.data:
        return None

    return RewardResponse(**response.data[0])


async def delete_business_reward(business_id: UUID, reward_id: UUID) -> bool:
    """Soft delete a reward owned by a specific business"""
    client = get_supabase_client()
    response = (
        client.table("rewards")
        .update({"is_deleted": True})
        .eq("reward_id", str(reward_id))
        .eq("business_id", str(business_id))
        .eq("is_deleted", False)
        .execute()
    )

    return len(response.data) > 0
