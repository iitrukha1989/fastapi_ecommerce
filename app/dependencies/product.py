###########################################
#
#   Зависимости (DI) для сущности товары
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
from app.schemas.product import ProductCreate
from app.models.user import UserORM
from app.models.product import ProductORM
from app.models.category import CategoryORM
from app.dependencies.user import get_current_seller


async def check_product(
        product_id: UUID,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> ProductORM:
    """
    Функция для проверки существования продукта по product_id
    """
    product_stmt = select(ProductORM).where(ProductORM.id == product_id, ProductORM.is_active)
    result = await session.scalars(product_stmt)
    product_data = result.first()

    if product_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    
    return product_data


async def check_category_by_product(
        product_data: ProductCreate,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> CategoryORM:
    """
    Функция для проверки существования продукта по category_id
    """
    category_stmt = select(CategoryORM).where(CategoryORM.id == product_data.category_id, CategoryORM.is_active)
    result = await session.scalars(category_stmt)
    category_data = result.first()

    if category_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )
    
    return category_data


async def check_seller_product(
        product_id: UUID,
        user: Annotated[UserORM, Depends(get_current_seller)],
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> ProductORM:
    """
    Функция для проверки существования/принадлежности продукта к user_id с ролью Seller
    """
    product_stmt = select(ProductORM).where(
        ProductORM.id == product_id,
        ProductORM.user_id == user.id,
        ProductORM.is_active
    )
    product_data = await session.scalars(product_stmt)
    product = product_data.first()

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found or not your own",
        )
    
    return product
