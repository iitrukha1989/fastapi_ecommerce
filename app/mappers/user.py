#####################################
#
#   Маппер для сущности пользователи
#
#####################################

from app.models.user import UserORM
from app.schemas.user import UserCreate
from app.core.auth import hash_password


def map_user_data_to_model(
        user_data: UserCreate,
) -> UserORM:
    """
    Функция для преобразования данных схемы пользователя в данные модели
    """
    return UserORM(
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
        role=user_data.role,
    )
