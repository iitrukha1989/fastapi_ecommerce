#######################################
#
#   Маршруты для сущности пользователи
#
#######################################

from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import (
    APIRouter,
    Depends,
    status,
)

from app.models.user import UserORM
from app.core.database import get_async_db
from app.mappers.user import map_user_data_to_model
from app.core.auth import (
    create_access_token,
    create_refresh_token,
)
from app.dependencies.user import (
    check_user_email,
    check_user_form,
    check_refresh_token,
)
from app.schemas.user import (
    UserData,
    UserCreate,
    RefreshTokenRequest,
)

router = APIRouter(
    prefix="/users",
    tags=["users"],
)

# ---------------------- POST METHODS -----------------------

@router.post("/", response_model=UserData, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    check_email: Annotated[bool, Depends(check_user_email)],
) -> UserData:
    """
    Асинхронная функция-обработчик для создания пользователя
    """
    try:
        user_model = map_user_data_to_model(user_data)

        session.add(user_model)
        await session.commit()

        return UserData.model_validate(user_model)
    
    except Exception as err:
        print(err)
        await session.rollback()


@router.post("/token", status_code=status.HTTP_201_CREATED)
async def login(
    session: Annotated[AsyncSession, Depends(get_async_db)],
    user: Annotated[UserORM, Depends(check_user_form)],
):
    """
    Асинхронная функция-обработчик для аутентифицирует пользователя и возвращает JWT токена с email, role и id.
    """
    try:
        data = {
            "sub": user.email,
            "role": user.role,
            "id": str(user.id),
        }
        access_token = create_access_token(data=data)        
        refresh_token = create_refresh_token(data=data)

        return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer",}

    except Exception as err:
        print(err)
        await session.rollback()


@router.post("/refresh-token", status_code=status.HTTP_201_CREATED)
async def refresh_token(
    body: RefreshTokenRequest,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    user: Annotated[UserORM, Depends(check_refresh_token)],
):
    """
    Асинхронная функция-обработчик для обнолвения refresh token
    """
    try:
        data={
            "sub": user.email,
            "role": user.role,
            "id": str(user.id),
        }
        new_refresh_token = create_refresh_token(data=data)

        return {"refresh_token": new_refresh_token, "token_type": "bearer",}
    
    except Exception as err:
        print(err)
        await session.rollback()


@router.post("/access-token", status_code=status.HTTP_201_CREATED)
async def access_token(
    body: RefreshTokenRequest,
    session: Annotated[AsyncSession, Depends(get_async_db)],
    user: Annotated[UserORM, Depends(check_refresh_token)],
):
    """
    Асинхронная функция-обработчик для обнолвения access token
    """
    try:
        data={
            "sub": user.email,
            "role": user.role,
            "id": str(user.id),
        }
        new_access_token = create_access_token(data=data)

        return {"accesss_token": new_access_token, "token_type": "bearer",}

    except Exception as err:
        print(err)
        await session.rollback()
