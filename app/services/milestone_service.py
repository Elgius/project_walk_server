from uuid import UUID
from typing import Optional

from app.db import get_supabase_client
from app.models.milestone import MilestoneResponse, MilestoneCreate, MilestoneUpdate, MilestoneClaimResponse


async def get_all_milestones() -> list[MilestoneResponse]:
    client = get_supabase_client()
    response = (
        client.table("milestones")
        .select("*")
        .eq("is_deleted", False)
        .order("index")
        .execute()
    )

    return [MilestoneResponse(**milestone) for milestone in response.data]


async def get_milestone(milestone_id: UUID) -> Optional[MilestoneResponse]:
    client = get_supabase_client()
    response = (
        client.table("milestones")
        .select("*")
        .eq("milestone_id", str(milestone_id))
        .eq("is_deleted", False)
        .single()
        .execute()
    )

    if not response.data:
        return None

    return MilestoneResponse(**response.data)


async def create_milestone(milestone_data: MilestoneCreate) -> MilestoneResponse:
    client = get_supabase_client()
    data = milestone_data.model_dump()

    response = client.table("milestones").insert(data).execute()

    return MilestoneResponse(**response.data[0])


async def update_milestone(milestone_id: UUID, milestone_data: MilestoneUpdate) -> Optional[MilestoneResponse]:
    client = get_supabase_client()

    update_data = milestone_data.model_dump(exclude_unset=True)
    if not update_data:
        return await get_milestone(milestone_id)

    response = (
        client.table("milestones")
        .update(update_data)
        .eq("milestone_id", str(milestone_id))
        .eq("is_deleted", False)
        .execute()
    )

    if not response.data:
        return None

    return MilestoneResponse(**response.data[0])


async def delete_milestone(milestone_id: UUID) -> bool:
    client = get_supabase_client()
    response = (
        client.table("milestones")
        .update({"is_deleted": True})
        .eq("milestone_id", str(milestone_id))
        .eq("is_deleted", False)
        .execute()
    )

    return len(response.data) > 0


async def claim_milestone(user_id: UUID, milestone_id: UUID) -> Optional[MilestoneClaimResponse]:
    client = get_supabase_client()

    milestone = await get_milestone(milestone_id)
    if not milestone:
        return None

    existing_claim = (
        client.table("milestone_claims")
        .select("*")
        .eq("user_id", str(user_id))
        .eq("milestone_id", str(milestone_id))
        .execute()
    )

    if existing_claim.data:
        return None

    claim_response = (
        client.table("milestone_claims")
        .insert({"user_id": str(user_id), "milestone_id": str(milestone_id)})
        .execute()
    )

    client.table("users").update({
        "points": client.table("users")
        .select("points")
        .eq("user_id", str(user_id))
        .single()
        .execute()
        .data["points"] + milestone.points_awarded
    }).eq("user_id", str(user_id)).execute()

    return MilestoneClaimResponse(
        claim_id=claim_response.data[0]["claim_id"],
        user_id=user_id,
        milestone_id=milestone_id,
        claimed_at=claim_response.data[0]["claimed_at"],
        points_awarded=milestone.points_awarded
    )
