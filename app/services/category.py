#############################################
#
#    Бизнес-логика для сущности категории
#
#############################################

from uuid import UUID

from sqlalchemy import (
    select,
    update,
)

from app.models.category import CategoryORM
from app.schemas.category import CategoryCreate


def services_get_categories(
    skip: int | None = None,
    limit: int | None = None,
):
    """
    Функция для формирования предварительной строки запроса по получению категорий
    """
    categories_stmt = select(CategoryORM).where(CategoryORM.is_active)
    
    if skip and limit:
        categories_stmt = categories_stmt.offset(skip).limit(limit)

    categories_stmt = categories_stmt.order_by(CategoryORM.name, CategoryORM.id)

    return categories_stmt


def services_update_category(
        category_id: UUID,
        category_data: CategoryCreate,
):
    """
    Функция для формирования предварительной строки запроса по обновлению категорий
    """
    category_stmt = update(CategoryORM).where(
        CategoryORM.id == category_id,
    ).values(
        **category_data.model_dump(exclude_unset=True)
    )

    return category_stmt
