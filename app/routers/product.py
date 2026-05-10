#####################################
#
#  Маршруты для сущности товары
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
from app.models.product import ProductORM
from app.models.category import CategoryORM
from app.core.database import get_async_db
from app.dependencies.user import get_current_seller
from app.dependencies.category import check_category
from app.schemas.review import ReviewData
from app.services.product import (
    services_get_products,
    services_get_products_by_category,
    services_get_reviews_by_product,
    services_update_product,
)
from app.dependencies.product import (
    check_product,
    check_seller_product,
    check_category_by_product,
)
from app.schemas.product import (
    ProductCreate,
    ProductData,
)

router = APIRouter(
    prefix="/products",
    tags=["products"],
)

# -------------- GET METHODS -------------

@router.get("/", response_model=list[ProductData], status_code=status.HTTP_200_OK)
async def get_products(
    session: Annotated[AsyncSession, Depends(get_async_db)],
    skip: int | None = None,
    limit: int | None = None,
) -> list[ProductData]:
    """
    Асинхронная функция-обработчик для получения списка всех товаров
    """
    try:
        products_stmt = services_get_products(skip, limit)
        result = await session.scalars(products_stmt)
        products_data = result.all()

        return [ProductData.model_validate(product) for product in products_data]
    
    except Exception as err:
        print(err)


@router.get("/category/{category_id}", response_model=list[ProductData], status_code=status.HTTP_200_OK)
async def get_products_by_category(
    category_id: UUID,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    category: Annotated[CategoryORM, Depends(check_category)],
) -> list[ProductData]:
    """
    Асинхронная функция-обработчик для получения списка всех товаров по category_id
    """
    try:    
        products_stmt = services_get_products_by_category(category_id)
        result = await session.scalars(products_stmt)
        products_data = result.all()

        return [ProductData.model_validate(product) for product in products_data]

    except Exception as err:
        print(err)


@router.get("/{product_id}/reviews", response_model=list[ReviewData], status_code=status.HTTP_200_OK)
async def get_reviews_by_product(
    product_id: UUID,
    product: Annotated[ProductORM, Depends(check_product)],
    session: Annotated[AsyncSession, Depends(get_async_db)],
) -> list[ReviewData]:
    """
    Асинхронная функция-обработчик для получения списка всех отзывов по product_id
    """
    try:
        reviews_stmt = services_get_reviews_by_product(product_id)
        result = await session.scalars(reviews_stmt)
        reviews_data = result.all()

        return [ReviewData.model_validate(review) for review in reviews_data]

    except Exception as err:
        print(err)


@router.get("/{product_id}", response_model=ProductData, status_code=status.HTTP_200_OK)
async def get_product(
    product: Annotated[ProductORM, Depends(check_product)],
) -> ProductData:
    """
    Асинхронная функция-обработчик для получения одного товара по product_id
    """
    try:
        return ProductData.model_validate(product)
    
    except Exception as err:
        print(err)

# -------------- POST METHODS -------------

@router.post("/", response_model=ProductData, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    category: Annotated[CategoryORM, Depends(check_category_by_product)],
    user: Annotated[UserORM, Depends(get_current_seller)],
) -> ProductData:
    """
    Асинхронная функция-обработчик для создания товара
    """
    try:
        product_model = ProductORM(
            **product_data.model_dump(),
            user_id=user.id,
            )

        session.add(product_model)
        await session.commit()
        await session.refresh(product_model)

        return ProductData.model_validate(product_model)

    except Exception as err:
        print(err)
        await session.rollback()

# -------------- PUT METHODS -------------

@router.put("/{product_id}", response_model=ProductData, status_code=status.HTTP_200_OK)
async def update_product(
    product_id: UUID,
    product_data: ProductCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    product: Annotated[ProductORM, Depends(check_seller_product)],
    category: Annotated[CategoryORM, Depends(check_category_by_product)],
    user: Annotated[UserORM, Depends(get_current_seller)],
) -> ProductData:
    """
    Асинхронная функция-обработчик для обновляет товар по product_id
    """
    try:
        product_stmt = services_update_product(product_id, product_data)
        
        await session.execute(product_stmt)
        await session.commit()
        await session.refresh(product)

        return ProductData.model_validate(product)

    except Exception as err:
        print(err)
        await session.rollback()

# -------------- DELETE METHODS -------------

@router.delete("/{product_id}", status_code=status.HTTP_200_OK)
async def delete_product(
        product_id: UUID,
        session: Annotated[AsyncSession, Depends(get_async_db)],
        product: Annotated[ProductORM, Depends(check_seller_product)],
        user: Annotated[UserORM, Depends(get_current_seller)],
) -> dict:
    """
    Асинхронная функция-обработчик для логического удаления товар по product_id
    """
    try:
        product.is_active = False
        await session.commit()

        return {
            "status_code": status.HTTP_200_OK,
            "transaction": "Product marked as inactive"
        }
        
    except Exception as err:
        print(err)
        await session.rollback()
