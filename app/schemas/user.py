##############################################
#
#  Схемы/модель данных для сущности пользователи
#
##############################################

from datetime import datetime
from uuid import UUID

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    EmailStr,
)

from app.constants.user import UserType


class UserBase(BaseModel):
    """
    Базовая модель для Users
    """
    email: EmailStr = Field(..., description="email пользователя")
    role: UserType = Field(default=UserType.BUYER, description="Роль пользователя (по умолчанию — покупатель)")

    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True,
        from_attributes=True,
    )


class UserCreate(UserBase):
    """
    Модель для создания и обновления Users.
    """
    password: str = Field(..., min_length=8, description="Пароль пользователя (минимум 8 символов)")


class UserData(UserBase):
    """
    Модель для возврата Users.
    """
    id : UUID = Field(..., description="Уникальный идентификатор пользователя")
    is_active: bool = Field(..., description="Активность пользователя")


class UserAdvancedData(UserData):
    """
    Продвинутая/админская модель для возврата Users.
    """
    created_at: datetime = Field(..., description="Время создания пользователя")
    updated_at: datetime = Field(..., description="Время обновления пользователя")
    description: str | None = Field(default=None, description="Текстовое поле для описания, (может быть пустым)")


class RefreshTokenRequest(BaseModel):
    refresh_token: str
