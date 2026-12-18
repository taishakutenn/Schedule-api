from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.base_schemas import Pagination
from app.src.teacher.schemas import CreateTeacher, ShowTeacher, UpdateTeacher
from app.src.teacher.service import TeacherService

teacher_router = APIRouter(prefix="/teachers", tags=["teachers"])


@teacher_router.post("", response_model=ShowTeacher, status_code=201)
async def create_teacher(body: CreateTeacher, teacher_service: Annotated[TeacherService, Depends(TeacherService)]):
    return await teacher_service._create_teacher(body)


@teacher_router.get("/{teacher_id}", response_model=ShowTeacher, status_code=200)
async def get_teacher_by_id(teacher_id: int, teacher_service: Annotated[TeacherService, Depends(TeacherService)]):
    return await teacher_service._get_teacher_by_id(teacher_id)


@teacher_router.get("", response_model=list[ShowTeacher], status_code=200)
async def get_teachers(
    teacher_service: Annotated[TeacherService, Depends(TeacherService)],
    pagination: Annotated[Pagination, Depends()],
    general_search_value: str | None = None,
):
    return await teacher_service._get_teachers(pagination, general_search_value=general_search_value)


@teacher_router.delete("/{teacher_id}", response_model=bool, status_code=200)
async def delete_teacher(teacher_id: int, teacher_service: Annotated[TeacherService, Depends(TeacherService)]):
    return await teacher_service._delete_teacher(teacher_id)


@teacher_router.put("/{teacher_id}", response_model=ShowTeacher, status_code=200)
async def update_teacher(
    teacher_id: int, body: UpdateTeacher, teacher_service: Annotated[TeacherService, Depends(TeacherService)]
):
    return await teacher_service._update_teacher(teacher_id, body)


@teacher_router.patch("/{teacher_id}", response_model=ShowTeacher, status_code=200)
async def clear_category(teacher_id: int, teacher_service: Annotated[TeacherService, Depends(TeacherService)]):
    return await teacher_service._clear_category(teacher_id)
