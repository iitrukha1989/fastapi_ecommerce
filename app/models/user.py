####################################################
#
#       Описание модели для сущности пользователи
#
####################################################

from typing import TYPE_CHECKING
from uuid import (
    UUID,
    uuid4,
)

from sqlalchemy.dialects.postgresql import UUID as SA_UUID
from sqlalchemy import (
    String,
    Enum,
)
from sqlalchemy.orm import (
    relationship,
    mapped_column,
    Mapped,
)

from app.core.database import Base
from app.constants.user import UserType
from app.models.common import CommonMixin

if TYPE_CHECKING:
    from app.models.product import ProductORM
    from app.models.review import ReviewORM


class UserORM(CommonMixin, Base):
    """
    Модель/таблица для сущности пользователи
    """
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(SA_UUID(as_uuid=True), primary_key=True, default=uuid4)

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[UserType] = mapped_column(Enum(UserType), default=UserType.BUYER)

    products: Mapped[list["ProductORM"]] = relationship("ProductORM",back_populates="user")
    reviews: Mapped[list["ReviewORM"]] = relationship("ReviewORM", back_populates="user")
