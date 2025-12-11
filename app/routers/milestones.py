from uuid import UUID
from fastapi import APIRouter, HTTPException
from rich.console import Console

from app.models.common import APIResponse
from app.models.milestone import MilestoneClaimRequest, MilestoneCreate, MilestoneUpdate
from app.services import milestone_service

console = Console()
router = APIRouter(prefix="/milestones", tags=["milestones"])


@router.get("/")
async def get_all_milestones() -> APIResponse:
    console.log("[bold blue]GET /milestones[/] - Fetching all milestones")
    result = await milestone_service.get_all_milestones()
    console.log(f"[green]Successfully retrieved {len(result) if result else 0} milestones[/]")
    return APIResponse(success=True, data=result)


@router.get("/{milestone_id}")
async def get_milestone(milestone_id: UUID) -> APIResponse:
    console.log(f"[bold blue]GET /milestones/{milestone_id}[/] - Fetching milestone")
    result = await milestone_service.get_milestone(milestone_id)
    if not result:
        console.log(f"[bold red]Milestone not found:[/] {milestone_id}")
        raise HTTPException(status_code=404, detail="Milestone not found")
    console.log(f"[green]Successfully retrieved milestone:[/] {milestone_id}")
    return APIResponse(success=True, data=result)


@router.post("/")
async def create_milestone(milestone: MilestoneCreate) -> APIResponse:
    console.log(f"[bold blue]POST /milestones[/] - Creating milestone: {milestone.title}")
    result = await milestone_service.create_milestone(milestone)
    console.log(f"[green]Successfully created milestone:[/] {result.milestone_id}")
    return APIResponse(success=True, data=result)


@router.patch("/{milestone_id}")
async def update_milestone(milestone_id: UUID, milestone: MilestoneUpdate) -> APIResponse:
    console.log(f"[bold blue]PATCH /milestones/{milestone_id}[/] - Updating milestone with data: {milestone.model_dump(exclude_unset=True)}")
    result = await milestone_service.update_milestone(milestone_id, milestone)
    if not result:
        console.log(f"[bold red]Milestone not found for update:[/] {milestone_id}")
        raise HTTPException(status_code=404, detail="Milestone not found")
    console.log(f"[green]Successfully updated milestone:[/] {milestone_id}")
    return APIResponse(success=True, data=result)


@router.delete("/{milestone_id}")
async def delete_milestone(milestone_id: UUID) -> APIResponse:
    console.log(f"[bold blue]DELETE /milestones/{milestone_id}[/] - Soft deleting milestone")
    success = await milestone_service.delete_milestone(milestone_id)
    if not success:
        console.log(f"[bold red]Milestone not found for deletion:[/] {milestone_id}")
        raise HTTPException(status_code=404, detail="Milestone not found")
    console.log(f"[green]Successfully soft deleted milestone:[/] {milestone_id}")
    return APIResponse(success=True, data={"deleted": True})


@router.post("/claim")
async def claim_milestone(request: MilestoneClaimRequest) -> APIResponse:
    console.log(f"[bold blue]POST /milestones/claim[/] - User {request.user_id} claiming milestone {request.milestone_id}")
    result = await milestone_service.claim_milestone(request.user_id, request.milestone_id)
    if not result:
        console.log(f"[bold red]Claim failed:[/] user={request.user_id}, milestone={request.milestone_id}")
        raise HTTPException(status_code=400, detail="Claim failed - milestone not found or already claimed")
    console.log(f"[green]Successfully claimed milestone:[/] claim_id={result.claim_id}")
    return APIResponse(success=True, data=result)
