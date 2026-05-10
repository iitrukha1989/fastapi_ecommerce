#############################################
#
#  Схемы/модель данных для сущности отзывы
#
#############################################

from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
)


class ReviewBase(BaseModel):
    """
    Базовая модель для отзывов
    """
    comment: str | None = Field(default=None, description="Текстовое поле для отзыва, необязательное (может быть пустым)")
    grade: int = Field(..., ge=1, le=5, description="Оценка, числовое поле (от 1 до 5)")

    product_id: UUID = Field(..., description="ID продукта, к которой относится отзыв")

    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True,
        from_attributes=True,
    )


class ReviewCreate(ReviewBase):
    """
    Модель для создания и обновления отзыва.
    """
    pass


class ReviewData(ReviewBase):
    """
    Модель для возврата отзыва
    """
    id: UUID = Field(..., description="Уникальный идентификатор отзыва")

    comment_date: datetime = Field(..., description="Поле даты и времени для отзыва")
    is_active: bool = Field(..., description="Активность отзыва")


class ReviewAdvancedData(ReviewData):
    """
    Продвинутая/админская модель для возврата отзыва
    """
    user_id: UUID = Field(..., description="Уникальный идентификатор владельца отзыва")

    created_at: datetime = Field(..., description="Время создания отзыва")
    updated_at: datetime = Field(..., description="Время обновления отзыва")
    description: str | None = Field(default=None, description="Текстовое поле для описания, (может быть пустым)")
