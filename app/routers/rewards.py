from uuid import UUID
from fastapi import APIRouter, HTTPException
from rich.console import Console

from app.models.common import APIResponse
from app.models.reward import RewardCreate, RewardUpdate, RewardRedeemRequest
from app.services import reward_service

console = Console()
router = APIRouter(prefix="/rewards", tags=["rewards"])


@router.get("/")
async def get_all_rewards() -> APIResponse:
    console.log("[bold blue]GET /rewards[/] - Fetching all rewards")
    result = await reward_service.get_all_rewards()
    console.log(f"[green]Successfully retrieved {len(result) if result else 0} rewards[/]")
    return APIResponse(success=True, data=result)


@router.get("/{reward_id}")
async def get_reward(reward_id: UUID) -> APIResponse:
    console.log(f"[bold blue]GET /rewards/{reward_id}[/] - Fetching reward")
    result = await reward_service.get_reward(reward_id)
    if not result:
        console.log(f"[bold red]Reward not found:[/] {reward_id}")
        raise HTTPException(status_code=404, detail="Reward not found")
    console.log(f"[green]Successfully retrieved reward:[/] {reward_id}")
    return APIResponse(success=True, data=result)


@router.post("/")
async def create_reward(reward: RewardCreate) -> APIResponse:
    console.log(f"[bold blue]POST /rewards[/] - Creating reward: {reward.title}")
    result = await reward_service.create_reward(reward)
    console.log(f"[green]Successfully created reward:[/] {result.reward_id}")
    return APIResponse(success=True, data=result)


@router.patch("/{reward_id}")
async def update_reward(reward_id: UUID, reward: RewardUpdate) -> APIResponse:
    console.log(f"[bold blue]PATCH /rewards/{reward_id}[/] - Updating reward with data: {reward.model_dump(exclude_unset=True)}")
    result = await reward_service.update_reward(reward_id, reward)
    if not result:
        console.log(f"[bold red]Reward not found for update:[/] {reward_id}")
        raise HTTPException(status_code=404, detail="Reward not found")
    console.log(f"[green]Successfully updated reward:[/] {reward_id}")
    return APIResponse(success=True, data=result)


@router.delete("/{reward_id}")
async def delete_reward(reward_id: UUID) -> APIResponse:
    console.log(f"[bold blue]DELETE /rewards/{reward_id}[/] - Soft deleting reward")
    success = await reward_service.delete_reward(reward_id)
    if not success:
        console.log(f"[bold red]Reward not found for deletion:[/] {reward_id}")
        raise HTTPException(status_code=404, detail="Reward not found")
    console.log(f"[green]Successfully soft deleted reward:[/] {reward_id}")
    return APIResponse(success=True, data={"deleted": True})


@router.post("/redeem")
async def redeem_reward(request: RewardRedeemRequest) -> APIResponse:
    console.log(f"[bold blue]POST /rewards/redeem[/] - User {request.user_id} redeeming reward {request.reward_id}")
    result = await reward_service.redeem_reward(request.user_id, request.reward_id)
    if not result:
        console.log(f"[bold red]Redemption failed:[/] user={request.user_id}, reward={request.reward_id}")
        raise HTTPException(status_code=400, detail="Redemption failed - reward not found, inactive, or insufficient points")
    console.log(f"[green]Successfully redeemed reward:[/] redemption_id={result.redemption_id}")
    return APIResponse(success=True, data=result)
