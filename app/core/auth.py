##############################################
#
#   Общий модуль авторизации и аутентификации
#
##############################################

from datetime import (
    datetime,
    timedelta,
    timezone,
)

import jwt
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer

from app.core.setting import settings
from app.constants.user import TokenExpire

# Создаём контекст для хеширования с использованием bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/token")


def hash_password(
        password: str,
) -> str:
    """
    Преобразует пароль в хеш с использованием bcrypt.
    """
    return pwd_context.hash(password)


def verify_password(
        plain_password: str,
        hashed_password: str,
) -> bool:
    """
    Проверяет, соответствует ли введённый пароль сохранённому хешу.
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(
        data: dict
) -> str:
    """
    Создаёт Access JWT токен с payload (sub, role, id, exp)
    """
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=TokenExpire.ACCESS)
    to_encode.update({
        "exp": expire,
        "token_type": "access",
    })

    return jwt.encode(
        to_encode,
        settings.secret_key,
        algorithm=settings.algorithm,
        )

def create_refresh_token(
        data: dict,
) -> str:
    """
    Создаёт Resresh JWT токен с с длительным сроком действия и token_type="refresh"
    """
    to_encode = data.copy()
    expire=datetime.now(timezone.utc) + timedelta(days=TokenExpire.REFRESH)
    to_encode.update({
        "exp": expire,
        "token_type": "refresh",
    })

    return jwt.encode(
        to_encode,
        settings.secret_key,
        algorithm=settings.algorithm,
    )
