###########################################
#
#   Зависимости (DI) для сущности отзывы
#
###########################################

from uuid import UUID
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import (
    Depends,
    HTTPException,
    status,
)

from app.core.database import get_async_db
from app.dependencies.user import get_current_user
from app.models.user import UserORM
from app.models.review import ReviewORM
from app.models.product import ProductORM
from app.schemas.review import ReviewCreate


async def check_review(
        review_id: UUID,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> ReviewORM:
    """
    Функция для проверки существования отзыва по review_id
    """
    review_stmt = select(ReviewORM).where(ReviewORM.id == review_id, ReviewORM.is_active)
    result = await session.scalars(review_stmt)
    review_data = result.first()

    if review_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reviw not found",
        )
    
    return review_data


async def check_review_by_user(
        review_id: UUID,
        user: Annotated[UserORM, Depends(get_current_user)],
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> ReviewORM:
    """
    Функция для проверки существования отзыва по review_id и user_id
    """
    review_stmt = select(ReviewORM).where(
        ReviewORM.id == review_id,
        ReviewORM.user_id == user.id,
        ReviewORM.is_active
    )
    result = await session.scalars(review_stmt)
    review_data = result.first()

    if review_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reviw by user_id not found",
        )
    
    return review_data


async def check_product_by_review(
        review_data: ReviewCreate,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> ProductORM:
    """
    Функция для проверки существования продукта по product_id
    """
    product_stmt = select(ProductORM).where(ProductORM.id == review_data.product_id, ProductORM.is_active)
    result = await session.scalars(product_stmt)
    product_data = result.first()

    if product_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    
    return product_data
