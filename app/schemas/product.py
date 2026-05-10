#############################################
#
#  Схемы/модель данных для сущности товары
#
#############################################

from uuid import UUID
from datetime import datetime
from decimal import Decimal

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
)


class ProductBase(BaseModel):
    """
    Базовая модель для товары
    """
    name: str = Field(..., min_length=3, max_length=100, description="Название товара (3-100 символов)")
    description: str | None = Field(default=None, max_length=500, description="Описание товара (до 500 символов)")
    price: Decimal = Field(..., gt=0, decimal_places=2, description="Цена товара (больше 0)")
    image_url: str | None = Field(default=None, max_length=200, description="URL изображения товара (до 200 символов)")
    stock: int = Field(..., ge=0, description="Количество товара на складе (0 или больше)")
    
    category_id: UUID = Field(..., description="ID категории, к которой относится товар")

    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True,
        from_attributes=True,
    )


class ProductCreate(ProductBase):
    """
    Модель для создания и обновления товаров
    """
    pass


class ProductData(ProductBase):
    """
    Модель для возврата товара
    """
    id: UUID = Field(..., description="Уникальный идентификатор товара")
    
    rating: float = Field(..., description="Рейтинг товара")
    is_active: bool = Field(..., description="Активность товара")


class ProductAdvancedData(ProductData):
    """
    Продвинутая/админская модель для возврата товара
    """
    user_id: UUID = Field(..., description="Уникальный идентификатор владельца товара")
    
    created_at: datetime = Field(..., description="Время создания товара")
    updated_at: datetime = Field(..., description="Время обновления товара")
    description: str | None = Field(default=None, description="Текстовое поле для описания, (может быть пустым)")
