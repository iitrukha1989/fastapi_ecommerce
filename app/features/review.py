#####################################
#
#  Утилиты для сущности отзывы
#
#####################################

from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import (
    select,
    func,
)

from app.models.review import ReviewORM


async def upate_product_rating(
        product_id: UUID,
        session: AsyncSession
) -> float:
    """
    Функция для пересчета среднего рейтинга товара по product_id
    """
    rating_stmt = select(
        func.avg(ReviewORM.grade)
    ).where(
        ReviewORM.product_id == product_id,
        ReviewORM.is_active
    )
    result = await session.execute(rating_stmt)
    rating = result.scalar()

    return rating
