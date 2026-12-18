from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.base_schemas import Pagination
from app.src.speciality.schemas import CreateSpecialty, ShowSpecialty, UpdateSpecialty
from app.src.speciality.service import SpecialtyService

specialty_router = APIRouter(prefix="/specialties", tags=["specialties"])


@specialty_router.post("", response_model=ShowSpecialty, status_code=201)
async def create_specialty(
    body: CreateSpecialty, specialty_service: Annotated[SpecialtyService, Depends(SpecialtyService)]
):
    return await specialty_service._create_specialty(body)


@specialty_router.get("/{code}", response_model=ShowSpecialty, status_code=200)
async def get_specialty_by_code(code: str, specialty_service: Annotated[SpecialtyService, Depends(SpecialtyService)]):
    return await specialty_service._get_specialty_by_code(code)


@specialty_router.get("", response_model=list[ShowSpecialty], status_code=200)
async def get_specialties(
    specialty_service: Annotated[SpecialtyService, Depends(SpecialtyService)],
    pagination: Annotated[Pagination, Depends()],
    general_search_value: str | None = None,
):
    return await specialty_service._get_specialties(pagination, general_search_value=general_search_value)


@specialty_router.delete("/{code}", response_model=bool, status_code=200)
async def delete_specialty(code: str, specialty_service: Annotated[SpecialtyService, Depends(SpecialtyService)]):
    return await specialty_service._delete_specialty(code)


@specialty_router.put("/{code}", response_model=ShowSpecialty, status_code=200)
async def update_specialty(
    code: str, body: UpdateSpecialty, specialty_service: Annotated[SpecialtyService, Depends(SpecialtyService)]
):
    return await specialty_service._update_specialty(code, body)
