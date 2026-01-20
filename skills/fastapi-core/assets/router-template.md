```
from fastapi import APIRouter, Depends
from app.services.{domain}_service import {Domain}Service

router = APIRouter(
    prefix="/{base_path}",
    tags=["{domain}"],
)

@router.get("/")
async def list_{domain}s(
    service: {Domain}Service = Depends(),
):
    return await service.list()
```