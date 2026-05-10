#############################################
#
#    Бизнес-логика для сущности товары
#
#############################################

from uuid import UUID

from sqlalchemy import (
    select,
    update,
)

from app.models.product import ProductORM
from app.models.review import ReviewORM
from app.schemas.product import ProductCreate


def services_get_products(
    skip: int | None = None,
    limit: int | None = None,
):
    """
    Функция для формирования предварительной строки запроса по получению товаров
    """
    products_stmt = select(ProductORM).where(ProductORM.is_active)
    
    if skip and limit:
        products_stmt = products_stmt.offset(skip).limit(limit)

    products_stmt = products_stmt.order_by(ProductORM.name, ProductORM.id)

    return products_stmt


def services_get_products_by_category(
        category_id: UUID,
):
    """
    Функция для формирования предварительной строки запроса по получению товаров по category_id
    """
    products_stmt = select(ProductORM).where(
        ProductORM.category_id == category_id,
        ProductORM.is_active
    ).order_by(
        ProductORM.name,
        ProductORM.id,
    )
    
    return products_stmt

def services_get_reviews_by_product(
        product_id: UUID,
):
    """
    Функция для формирования предварительной строки запроса по получению отзывов по product_id
    """
    reviews_stmt = select(ReviewORM).where(
        ReviewORM.product_id == product_id,
        ReviewORM.is_active,
    ).order_by(
        ReviewORM.id
    )

    return reviews_stmt


def services_update_product(
        product_id: UUID,
        product_data: ProductCreate,
):
    """
    Функция для формирования предварительной строки запроса по обновлению товаров
    """
    product_stmt = update(ProductORM).where(
        ProductORM.id == product_id
    ).values(
        **product_data.model_dump(exclude_unset=True)
    )

    return product_stmt
