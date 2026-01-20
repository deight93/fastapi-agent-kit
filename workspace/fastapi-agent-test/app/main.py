from fastapi import FastAPI

from app.routers.healthcheck import router as healthcheck_router


def create_app() -> FastAPI:
    app = FastAPI()
    app.include_router(healthcheck_router)
    return app


app = create_app()
