from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.base_schemas import Pagination
from app.src.semester.schemas import CreateSemester, SemestersFilters, ShowSemester, UpdateSemester
from app.src.semester.service import SemesterService

semester_router = APIRouter(prefix="/semesters", tags=["semesters"])


@semester_router.post("", response_model=ShowSemester, status_code=201)
async def create_semester(body: CreateSemester, semester_service: Annotated[SemesterService, Depends(SemesterService)]):
    return await semester_service._create_semester(body)


@semester_router.get("/{semester_id}", response_model=ShowSemester, status_code=200)
async def get_semester_by_id(semester_id: int, semester_service: Annotated[SemesterService, Depends(SemesterService)]):
    return await semester_service._get_semester_by_id(semester_id)


@semester_router.get("", response_model=list[ShowSemester], status_code=200)
async def get_semesters(
    semester_service: Annotated[SemesterService, Depends(SemesterService)],
    pagination: Annotated[Pagination, Depends()],
    filters: Annotated[SemestersFilters, Depends()],
    general_search_value: str | None = None,
):
    return await semester_service._get_semesters(pagination, filters, general_search_value=general_search_value)


@semester_router.delete("/{semester_id}", response_model=bool, status_code=200)
async def delete_semester(semester_id: int, semester_service: Annotated[SemesterService, Depends(SemesterService)]):
    return await semester_service._delete_semester(semester_id)


@semester_router.put("/{semester_id}", response_model=ShowSemester, status_code=200)
async def update_semester(
    semester_id: int, body: UpdateSemester, semester_service: Annotated[SemesterService, Depends(SemesterService)]
):
    return await semester_service._update_semester(semester_id, body)
