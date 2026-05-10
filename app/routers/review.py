#####################################
#
#  Маршруты для сущности отзывы
#
#####################################

from uuid import UUID
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import (
    APIRouter,
    Depends,
    status,
)

from app.models.user import UserORM
from app.models.review import ReviewORM
from app.models.product import ProductORM
from app.core.database import get_async_db
from app.features.review import upate_product_rating
from app.services.review import (
    services_get_reviews,
    services_update_review,
)
from app.dependencies.user import (
    get_current_buyer,
    get_current_admin,
)
from app.dependencies.review import (
    check_review,
    check_review_by_user,
    check_product_by_review,
)
from app.schemas.review import (
    ReviewCreate,
    ReviewData,
)

router = APIRouter(
    prefix="/reviews",
    tags=["reviews"],
)

# -------------- GET METHODS -------------

@router.get("/", response_model=list[ReviewData], status_code=status.HTTP_200_OK)
async def get_reviews(
    session: Annotated[AsyncSession, Depends(get_async_db)],
    skip: int | None = None,
    limit: int | None = None,
) -> list[ReviewData]:
    """
    Асинхронная функция-обработчик для получения списка всех отзывов
    """
    try:
        reviews_stmt = services_get_reviews(skip, limit)
        result = await session.scalars(reviews_stmt)
        reviews_data = result.all()

        return [ReviewData.model_validate(review) for review in reviews_data]
    
    except Exception as err:
        print(err)


@router.get("/{review_id}", response_model=ReviewData, status_code=status.HTTP_200_OK)
async def get_review(
    review: Annotated[ReviewORM, Depends(check_review)],
) -> ReviewData:
    """
    Асинхронная функция-обработчик для получения одного отзыва по review_id
    """
    try:
        return ReviewData.model_validate(review)
    
    except Exception as err:
        print(err)

# -------------- POST METHODS -------------

@router.post("/", response_model=ReviewData, status_code=status.HTTP_201_CREATED)
async def create_review(
    review_data: ReviewCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    user: Annotated[UserORM, Depends(get_current_buyer)],
    product: Annotated[ProductORM, Depends(check_product_by_review)],
) -> ReviewData:
    """
    Асинхронная функция-обработчик для создания отзыва + пересчета рейтинга для товара
    """
    try:
        review_model = ReviewORM(
            **review_data.model_dump(),
            user_id=user.id,
        )

        session.add(review_model)
        await session.flush()
        await session.refresh(review_model)

        product.rating = await upate_product_rating(product.id, session)
        await session.commit()

        return ReviewData.model_validate(review_model)
    
    except Exception as err:
        print(err)
        await session.rollback()


# -------------- PUT METHODS -------------

@router.put("/{review_id}", response_model=ReviewData, status_code=status.HTTP_200_OK)
async def update_review(
    review_id: UUID,
    review_data: ReviewCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    product: Annotated[ProductORM, Depends(check_product_by_review)],
    review: Annotated[ReviewORM, Depends(check_review_by_user)],
    user: Annotated[UserORM, Depends(get_current_buyer)],
) -> ReviewData:
    """
    Асинхронная функция-обработчик для обновления отзыва + пересчета рейтинга для товара
    """   
    try:
        review_stmt = services_update_review(review_id, review_data)

        await session.execute(review_stmt)
        await session.flush()
        product.rating = await upate_product_rating(product.id, session)
        
        await session.commit()
        await session.refresh(review)

        return ReviewData.model_validate(review)

    except Exception as err:
        print(err)
        await session.rollback()

# -------------- DELETE METHODS -------------

@router.delete("/{review_id}", status_code=status.HTTP_200_OK)
async def delete_review(
    review_id: UUID,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    product: Annotated[ProductORM, Depends(check_product_by_review)],
    review: Annotated[ReviewORM, Depends(check_review_by_user)],
    user: Annotated[UserORM, Depends(get_current_admin)],
) -> dict:
    """
    Асинхронная функция-обработчик для логического удаления отзыва по review_id
    """
    try:
        review.is_active = False
        await session.flush()
        product.rating = await upate_product_rating(product.id, session)
        await session.commit()

        return {
            "status_code": status.HTTP_200_OK,
            "transaction": "Review marked as inactive"
        }

    except Exception as err:
        print(err)
        await session.rollback()
