####################################################
#
#       Описание модели для сущности товары
#
####################################################

from typing import TYPE_CHECKING
from decimal import Decimal
from uuid import (
    UUID,
    uuid4,
)

from sqlalchemy.dialects.postgresql import UUID as SA_UUID
from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    Numeric,
    Integer,
    String,
    Float,
    text,
)
from sqlalchemy.orm import (
    relationship,
    mapped_column,
    Mapped,
)

from app.core.database import Base
from app.models.common import CommonMixin

if TYPE_CHECKING:
    from app.models.user import UserORM
    from app.models.category import CategoryORM
    from app.models.review import ReviewORM


class ProductORM(CommonMixin, Base):
    """
    Модель/таблица для сущности товаров
    """
    __tablename__ = "products"
    __table_args__ = (
        CheckConstraint("price > 0", name="check_price_positive"),
    )

    id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), primary_key=True, default=uuid4)
    
    name: Mapped[int] = mapped_column(String(100), nullable=False, index=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    image_url: Mapped[str | None] = mapped_column(String(200), nullable=True)
    stock: Mapped[int] = mapped_column(Integer, nullable=False)
    rating: Mapped[float] = mapped_column(Float, default=0.0, server_default=text('0'))
    
    category_id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), ForeignKey("categories.id"), nullable=False)
    user_id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    category: Mapped["CategoryORM"] = relationship("CategoryORM", back_populates="products")
    user: Mapped["UserORM"] = relationship("UserORM", back_populates="products")
    reviews: Mapped[list["ReviewORM"]] = relationship("ReviewORM", back_populates="product")
