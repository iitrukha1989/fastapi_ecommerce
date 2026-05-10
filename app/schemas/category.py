##############################################
#
#  Схемы/модель данных для сущности категории
#
##############################################

from datetime import datetime
from uuid import UUID

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
)

class CategoryBase(BaseModel):
    """
    Базовая модель для категории
    """
    name: str = Field(..., min_length=3, max_length=50, description="Название категории (3-50 символов)")
    parent_id: UUID | None = Field(default=None, description="ID родительской категории, (может быть пустым)")

    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True,
        from_attributes=True,
    )


class CategoryCreate(CategoryBase):
    """
    Модель для создания и обновления категории
    """
    pass


class CategoryData(CategoryBase):
    """
    Модель для возврата категории
    """
    id : UUID = Field(..., description="Уникальный идентификатор категории")
    is_active: bool = Field(..., description="Активность категории")


class CategoryAdvancedData(CategoryData):
    """
    Продвинутая/админская модель для возврата категории
    """
    created_at: datetime = Field(..., description="Время создания товара")
    updated_at: datetime = Field(..., description="Время обновления товара")
    description: str | None = Field(default=None, description="Текстовое поле для описания, (может быть пустым)")
