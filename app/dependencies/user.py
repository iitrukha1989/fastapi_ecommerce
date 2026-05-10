################################################
#
#   Зависимости (DI) для сущности пользователя
#
################################################

from typing import Annotated

import jwt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import (
    Depends,
    HTTPException,
    status,
)

from app.core.setting import settings
from app.core.auth import oauth2_scheme
from app.core.auth import verify_password
from app.core.database import get_async_db
from app.models.user import UserORM
from app.constants.user import UserType
from app.schemas.user import (
    UserCreate,
    RefreshTokenRequest,
)


async def check_user_email(
        user_data: UserCreate,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> bool:
    """
    Функция для проверки существования пользователя по почте
    """
    user_stmt = select(UserORM).where(UserORM.email == user_data.email)
    result = await session.scalars(user_stmt)
    user = result.first()

    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    
    return True


async def check_user_form(
    session: Annotated[AsyncSession, Depends(get_async_db)],
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> UserORM:
    """
    Функция для проверки существования пользователя по email из form data
    """
    user_stmt = select(UserORM).where(UserORM.email == form_data.username, UserORM.is_active)
    user_data = await session.scalars(user_stmt)
    user = user_data.first()

    if user is None or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


async def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)],
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> UserORM:
    """
    Проверяет Access JWT токен и возвращает пользователя из базы.
    """
    try:
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm],
        )
        email = payload.get("sub")
        token_type = payload.get("token_type")

        if email is None or token_type != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
    
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_stmt = select(UserORM).where(UserORM.email == email, UserORM.is_active)
    user_data = await session.scalars(user_stmt)
    user = user_data.first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


async def check_refresh_token(
        body: RefreshTokenRequest,
        session: Annotated[AsyncSession, Depends(get_async_db)],
) -> UserORM:
    """
    Проверяет Refresh JWT токен и возвращает пользователя из базы.
    """
    try:
        payload = jwt.decode(
            body.refresh_token,
            settings.secret_key,
            algorithms=[settings.algorithm],
        )

        email = payload.get("sub")
        token_type = payload.get("token_type")

        if email is None or token_type != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate refresh token",
                headers={"WWW-Authenticate": "Bearer"},
            )

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_stmt = select(UserORM).where(UserORM.email == email, UserORM.is_active)
    user_data = await session.scalars(user_stmt)
    user = user_data.first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


def get_current_buyer(
        user: Annotated[UserORM, Depends(get_current_user)],
) -> UserORM:
    """
    Проверяет, что пользователь имеет роль 'buyer'.
    """
    if user.role != UserType.BUYER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only buyer can perform this action",
        )
    
    return user


def get_current_seller(
        user: Annotated[UserORM, Depends(get_current_user)],
) -> UserORM:
    """
    Проверяет, что пользователь имеет роль 'seller'.
    """
    if user.role != UserType.SELLER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only sellers can perform this action",
        )
    
    return user


def get_current_admin(
        user: Annotated[UserORM, Depends(get_current_user)],
) -> UserORM:
    """
    Проверяет, что пользователь имеет роль 'admin'.
    """
    if user.role != UserType.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can perform this action",
        )
    
    return user
