#####################################
#
#   Маршруты для сущности категории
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

from app.core.database import get_async_db
from app.models.user import UserORM
from app.models.category import CategoryORM
from app.dependencies.user import get_current_admin
from app.services.category import (
    services_get_categories,
    services_update_category,
)
from app.dependencies.category import (
    check_category,
    check_create_category_parent,
    check_update_category_parent,
    check_before_delete_product,
)
from app.schemas.category import (
    CategoryCreate,
    CategoryData,
)

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)

# ---------------------- GET METHODS -----------------------

@router.get("/", response_model=list[CategoryData], status_code=status.HTTP_200_OK)
async def get_categories(
    session: Annotated[AsyncSession, Depends(get_async_db)],
    skip: int | None = None,
    limit: int | None = None,
) -> list[CategoryData]:
    """
    Асинхронная функция-обработчик для получения списка всех категорий
    """
    try:
        categories_stmt = services_get_categories(skip, limit)
        result = await session.scalars(categories_stmt)
        categories_data = result.all()
        
        return [CategoryData.model_validate(category) for category in categories_data]

    except Exception as err:
        print(err)


@router.get("/{category_id}", response_model=CategoryData, status_code=status.HTTP_200_OK)
async def get_category(
    category: Annotated[CategoryORM, Depends(check_category)],
) -> CategoryData:
    """
    Асинхронная функция-обработчик для получения одной категории по category_id
    """
    try:
        return CategoryData.model_validate(category)

    except Exception as err:
        print(err)

# ---------------------- POST METHODS -----------------------

@router.post("/", response_model=CategoryData, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_data: CategoryCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    category: Annotated[CategoryORM, Depends(check_create_category_parent)],
    user: Annotated[UserORM, Depends(get_current_admin)],
) -> CategoryData:
    """
    Асинхронная функция-обработчик для создания категории
    """
    try:
        category_model = CategoryORM(**category_data.model_dump())
        
        session.add(category_model)
        await session.commit()
        await session.refresh(category_model)

        return CategoryData.model_validate(category_model)

    except Exception as err:
        print(err)
        await session.rollback()

# ---------------------- PUT METHODS -----------------------

@router.put("/{category_id}", response_model=CategoryData, status_code=status.HTTP_200_OK)
async def update_category(
    category_id: UUID,
    category_data: CategoryCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    parent_category: Annotated[CategoryORM, Depends(check_update_category_parent)],
    category: Annotated[CategoryORM, Depends(check_category)],
    user: Annotated[UserORM, Depends(get_current_admin)],
) -> CategoryData:
    """
    Асинхронная функция-обработчик для обновления категории
    """
    try:
        category_stmt = services_update_category(category_id, category_data)
        
        await session.execute(category_stmt)
        await session.commit()
        await session.refresh(category)

        return CategoryData.model_validate(category)

    except Exception as err:
        print(err)  
        await session.rollback() 

# ---------------------- DELETE METHODS -----------------------

@router.delete("/{category_id}", status_code=status.HTTP_200_OK)
async def delete_category(
    category_id: UUID,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    category: Annotated[CategoryORM, Depends(check_category)],
    products: Annotated[bool, Depends(check_before_delete_product)],
    user: Annotated[UserORM, Depends(get_current_admin)],
) -> dict:
    """
    Асинхронная функция-обработчик для логического удаления категории
    """
    try:

        category.is_active = False
        await session.commit()
        
        return {
            "status_code": status.HTTP_200_OK,
            "transaction": "Category marked as inactive"
        }
        
    except Exception as err:
        print(err)
        await session.rollback()
