from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.base_schemas import Pagination
from app.src.building.schemas import CreateBuilding, ShowBuilding, UpdateBuilding
from app.src.building.service import BuildingService

building_router = APIRouter(prefix="/buildings", tags=["buildings"])


@building_router.post("", response_model=ShowBuilding, status_code=201)
async def create_building(body: CreateBuilding, building_service: Annotated[BuildingService, Depends(BuildingService)]):
    return await building_service._create_building(body)


@building_router.get("/{number}", response_model=ShowBuilding, status_code=200)
async def get_building_by_number(number: int, building_service: Annotated[BuildingService, Depends(BuildingService)]):
    return await building_service._get_building_by_number(number)


@building_router.get("", response_model=list[ShowBuilding], status_code=200)
async def get_buildings(
    building_service: Annotated[BuildingService, Depends(BuildingService)],
    pagination: Annotated[Pagination, Depends()],
    general_search_value: str | None = None,
):
    return await building_service._get_buildings(pagination, general_search_value)


@building_router.delete("/{number}", response_model=bool, status_code=200)
async def delete_building(number: int, building_service: Annotated[BuildingService, Depends(BuildingService)]):
    return await building_service._delete_building(number)


@building_router.put("/{number}", response_model=ShowBuilding, status_code=200)
async def update_building(
    number: int, body: UpdateBuilding, building_service: Annotated[BuildingService, Depends(BuildingService)]
):
    return await building_service._update_building(number, body)
