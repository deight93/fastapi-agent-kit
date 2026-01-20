from app.schemas.healthcheck import HealthcheckResponse


class HealthcheckService:
    async def check(self) -> HealthcheckResponse:
        return HealthcheckResponse(status="ok")
