from fastapi import APIRouter, Depends

from app.schemas.healthcheck import HealthcheckResponse
from app.services.healthcheck_service import HealthcheckService

router = APIRouter(
    prefix="/healthcheck",
    tags=["healthcheck"],
)


@router.get("/", response_model=HealthcheckResponse)
async def get_healthcheck(
    service: HealthcheckService = Depends(),
) -> HealthcheckResponse:
    return await service.check()
