import asyncio

from app.services.healthcheck_service import HealthcheckService


def test_healthcheck_service_returns_ok():
    service = HealthcheckService()

    result = asyncio.run(service.check())

    assert result.status == "ok"
