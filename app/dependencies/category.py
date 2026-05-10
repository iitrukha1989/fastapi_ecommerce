###########################################
#
#   Зависимости (DI) для сущности категории
#
###########################################

from uuid import UUID
from typing import Annotated

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import (
    Depends,
    HTTPException,
    status,
)

from app.core.database import get_async_db
from app.models.product import ProductORM
from app.models.category import CategoryORM
from app.schemas.category import CategoryCreate


async def check_category(
        category_id: UUID,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> CategoryORM:
    """
    Функция для проверки существования категории по category_id
    """
    category_stmt = select(CategoryORM).where(CategoryORM.id == category_id, CategoryORM.is_active)
    result = await session.scalars(category_stmt)
    category_data = result.first()

    if category_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    return category_data


async def check_create_category_parent(
        category_data: CategoryCreate,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> CategoryORM:
    """
    Функция для проверки существования категории по parent_id
    """
    if category_data.parent_id:
        category_stmt = select(CategoryORM).where(CategoryORM.id == category_data.parent_id, CategoryORM.is_active)
        result = await session.scalars(category_stmt)
        category = result.first()
        
        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Parent category not found",
            )

        return category
    

async def check_update_category_parent(
        category_id: UUID,
        category_data: CategoryCreate,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> CategoryORM:
    """
    Функция для проверки существования категории по parent_id + проверка category_id != parent_id
    """
    if category_data.parent_id == category_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category cannot be its own parent",
        )
    
    category_stmt = select(CategoryORM).where(CategoryORM.id == category_id, CategoryORM.is_active)
    result = await session.scalars(category_stmt)
    category = result.first()
    
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Сategory not found",
        )
    
    return category


async def check_before_delete_product(
        category_id: UUID,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> True:
    """
    Функция для проверки существования продукта по category_id
    """
    products_stmt = select(ProductORM).where(ProductORM.category_id == category_id, ProductORM.is_active)
    result = await session.scalars(products_stmt)
    product_data = result.first()

    if product_data:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Deleting with is_active products",
        )

    return True
