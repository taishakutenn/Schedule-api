from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.base_schemas import Pagination
from app.src.cabinet.schemas import CabinetsFilters, CreateCabinet, ShowCabinet, UpdateCabinet
from app.src.cabinet.service import CabinetService

cabinet_router = APIRouter(prefix="/cabinets", tags=["cabinets"])


@cabinet_router.post("", response_model=ShowCabinet, status_code=201)
async def create_cabinet(
    body: CreateCabinet,
    cabinet_service: Annotated[CabinetService, Depends(CabinetService)],
):
    return await cabinet_service._create_cabinet(body)


@cabinet_router.get("/{cabinet_id}", response_model=ShowCabinet, status_code=200)
async def get_cabinet_by_id(cabinet_id: int, cabinet_service: Annotated[CabinetService, Depends(CabinetService)]):
    return await cabinet_service._get_cabinet_by_id(cabinet_id)


@cabinet_router.get("", response_model=list[ShowCabinet], status_code=200)
async def get_cabinets(
    cabinet_service: Annotated[CabinetService, Depends(CabinetService)],
    pagination: Annotated[Pagination, Depends()],
    filters: Annotated[CabinetsFilters, Depends()],
    general_search_value: str | None = None,
):
    return await cabinet_service._get_cabinets(pagination, filters, general_search_value)


@cabinet_router.delete("/{cabinet_id}", response_model=bool, status_code=200)
async def delete_cabinet(cabinet_id: int, cabinet_service: Annotated[CabinetService, Depends(CabinetService)]):
    return await cabinet_service._delete_cabinet(cabinet_id)


@cabinet_router.put("/{cabinet_id}", response_model=ShowCabinet, status_code=200)
async def update_cabinet(
    cabinet_id: int,
    body: UpdateCabinet,
    cabinet_service: Annotated[CabinetService, Depends(CabinetService)],
):
    return await cabinet_service._update_cabinet(cabinet_id, body)
