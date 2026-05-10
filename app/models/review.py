####################################################
#
#       Описание модели для сущности отзывы
#
####################################################

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import (
    UUID,
    uuid4,
)

from sqlalchemy.dialects.postgresql import UUID as SA_UUID
from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    DateTime,
    Integer,
    Text,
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
    from app.models.product import ProductORM


class ReviewORM(CommonMixin, Base):
    """
    Модель/таблица для сущности отзывы
    """
    __tablename__ = "reviews"
    __table_args__ = (
        CheckConstraint("grade > 0 AND grade < 6", name="check_grade_between"),
    )

    id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), primary_key=True, default=uuid4)
    comment: Mapped[str | None] = mapped_column(Text, nullable=True)
    comment_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    grade: Mapped[int] = mapped_column(Integer, nullable=False)

    product_id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    user_id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    product: Mapped["ProductORM"] = relationship("ProductORM", back_populates="reviews")
    user: Mapped["UserORM"] = relationship("UserORM", back_populates="reviews")
