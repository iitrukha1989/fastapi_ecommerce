#########################################
#
#       Описание общих модели и Mixin-ов
#
#########################################

from datetime import datetime

from sqlalchemy import (
    DateTime,
    Boolean,
    Text,
    func,
)
from sqlalchemy.orm import (
    mapped_column,
    Mapped,
)


class CommonMixin:
    """
    Модель/Mixin (не таблица/не доменная модель) CommonMixin для общих свойств
    """
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=func.now())

    description: Mapped[str | None] = mapped_column(Text, nullable=True)
