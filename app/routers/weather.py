from fastapi import APIRouter
from rich.console import Console

from app.models.common import APIResponse
from app.services import weather_service
from app.utils.logger import log_endpoint_call

console = Console()
router = APIRouter(prefix="/weather", tags=["weather"])


@router.get("/")
async def get_weather() -> APIResponse:
    log_endpoint_call("GET", "/weather/")
    result = await weather_service.get_random_weather()
    console.log(f"[green]Weather retrieved:[/] {result.condition}")
    return APIResponse(success=True, data=result)
