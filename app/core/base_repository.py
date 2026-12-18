from typing import TypeVar

from sqlalchemy import Text, cast, or_, select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.base_schemas import Pagination
from app.db.models.base import Base

# Тип модели для аннотации функций
ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository:
    """Базовый класс слоя репозиториев, нужен для базовых crud-операций"""

    model = None
    full_search_fields = ()

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_entities(self, pagination: Pagination | None = None) -> list[ModelType]:
        """Метод получения всех записей"""
        stmt = select(self.model)
        if pagination:
            stmt = stmt.offset(pagination.offset).limit(pagination.limit)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_entity_by_filter(self, **kwargs) -> ModelType | None:
        """Метод для получения одной записи по заданному фильтру"""
        stmt = select(self.model).filter_by(**kwargs)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_entities_by_filter(
        self, general_search_value: str | None = None, pagination: Pagination | None = None, **kwargs
    ) -> list[ModelType]:
        """
        Метод для получения множества записей по заданному фильтру
        Параметр general_search_value: поиск записей, у которых хотя бы одно из полей содержит заданное значение
        """
        stmt = select(self.model).filter_by(**kwargs)

        # Если передан параметр general_search_value, то добавляем фильтр для поиска по всем полям модели
        # Сработает, если только для конкртеной модели определён атрибут full_search_fields,
        # который содержит список полей модели, по которым нужно искать
        query = general_search_value.strip() if general_search_value is not None else ""
        if query and self.full_search_fields:
            stmt = stmt.where(
                or_(
                    *(
                        cast(getattr(self.model, field_name), Text).icontains(query, autoescape=True)
                        for field_name in self.full_search_fields
                    )
                )
            )

        if pagination:
            stmt = stmt.offset(pagination.offset).limit(pagination.limit)
        result = await self.session.execute(stmt)
        return list(result.scalars().all()) or []

    async def create_entity(self, entity: ModelType) -> ModelType:
        """Метод для создания записи"""
        self.session.add(entity)
        await self.session.commit()
        await self.session.refresh(entity)  # Актуализируем данные о записи
        return entity

    async def delete_entity(self, entity: ModelType) -> bool:
        """Метод для удаления записи"""
        try:
            await self.session.delete(entity)
            await self.session.commit()
            return True
        except SQLAlchemyError as e:
            self.session.rollback()  # Откатываем сессию при ошибке
            raise e

    async def update_entity(self, entity: ModelType) -> ModelType:
        """Метод для обновления данных"""
        try:
            await self.session.commit()
            await self.session.refresh(entity)
            return entity
        except SQLAlchemyError as e:
            self.session.rollback()
            raise e
