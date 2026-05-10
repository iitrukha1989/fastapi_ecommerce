####################################################
#
#       Описание модели для сущности категории
#
####################################################

from typing import TYPE_CHECKING
from uuid import (
    UUID,
    uuid4,
)

from sqlalchemy.dialects.postgresql import UUID as SA_UUID
from sqlalchemy import (
    ForeignKey,
    String,
)
from sqlalchemy.orm import (
    relationship,
    mapped_column,
    Mapped,
)

from app.core.database import Base
from app.models.common import CommonMixin

if TYPE_CHECKING:
    from app.models.product import ProductORM


class CategoryORM(CommonMixin, Base):
    """
    Модель/таблица для сущности категория
    """
    __tablename__ = "categories"

    id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), primary_key=True, default=uuid4)
    
    name: Mapped[int] = mapped_column(String(100), nullable=False, index=True)

    parent_id: Mapped[UUID | None] = mapped_column(SA_UUID(as_uuid=True), ForeignKey("categories.id"), nullable=True)

    products: Mapped[list["ProductORM"]] = relationship("ProductORM", back_populates="category")
    parent: Mapped["CategoryORM | None"] = relationship("CategoryORM", back_populates="children", remote_side="CategoryORM.id")
    children: Mapped[list["CategoryORM"]] = relationship("CategoryORM", back_populates="parent")
