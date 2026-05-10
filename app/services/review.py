#############################################
#
#    Бизнес-логика для сущности отзывы
#
#############################################

from uuid import UUID

from sqlalchemy import (
    select,
    update,
)

from app.models.review import ReviewORM
from app.schemas.review import ReviewCreate

def services_get_reviews(
    skip: int | None = None,
    limit: int | None = None,
):
    """
    Функция для формирования предварительной строки запроса по получению отзывов
    """
    reviews_stmt = select(ReviewORM).where(ReviewORM.is_active)

    if skip and limit:
        reviews_stmt = reviews_stmt.offset(skip).limit(limit)

    reviews_stmt = reviews_stmt.order_by(ReviewORM.id)

    return reviews_stmt


def services_update_review(
        review_id: UUID,
        review_data: ReviewCreate,
):
    """
    Функция для формирования предварительной строки запроса по обновлению отзывов
    """
    review_stmt = update(ReviewORM).where(
        ReviewORM.id == review_id,
    ).values(
        **review_data.model_dump(exclude_unset=True)
    )

    return review_stmt
