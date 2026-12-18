from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.base_schemas import Pagination
from app.src.class_session_type.schemas import (
    CreateClassSessionType,
    ShowClassSessionType,
    UpdateClassSessionType,
)
from app.src.class_session_type.service import ClassSessionTypeService

class_session_type_router = APIRouter(prefix="/class-sessions-types", tags=["class_session_types"])


@class_session_type_router.post("", response_model=ShowClassSessionType, status_code=201)
async def create_class_session_type(
    body: CreateClassSessionType, type_service: Annotated[ClassSessionTypeService, Depends(ClassSessionTypeService)]
):
    return await type_service._create_type(body)


@class_session_type_router.get("/{name}", response_model=ShowClassSessionType, status_code=200)
async def get_class_session_type_by_name(
    name: str, type_service: Annotated[ClassSessionTypeService, Depends(ClassSessionTypeService)]
):
    return await type_service._get_type_by_name(name)


@class_session_type_router.get("", response_model=list[ShowClassSessionType], status_code=200)
async def get_class_session_types(
    type_service: Annotated[ClassSessionTypeService, Depends(ClassSessionTypeService)],
    pagination: Annotated[Pagination, Depends()],
    general_search_value: str | None = None,
):
    return await type_service._get_types(pagination, general_search_value=general_search_value)


@class_session_type_router.delete("/{name}", response_model=bool, status_code=200)
async def delete_class_session_type(
    name: str, type_service: Annotated[ClassSessionTypeService, Depends(ClassSessionTypeService)]
):
    return await type_service._delete_type(name)


@class_session_type_router.put("/{name}", response_model=ShowClassSessionType, status_code=200)
async def update_class_session_type(
    name: str,
    body: UpdateClassSessionType,
    type_service: Annotated[ClassSessionTypeService, Depends(ClassSessionTypeService)],
):
    return await type_service._update_type(name, body)
