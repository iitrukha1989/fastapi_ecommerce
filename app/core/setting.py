################################################
#
#   Общий модуль для конфигуарционных параметров
#
################################################

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Основные настройки приложения
    """

    sqlite_database_url: str = Field(
        default="sqlite:///ecommerce.db",
        alias="DATABASE_URL",
        description="URL для подключение SQLite БД",
    )

    db_user: str = Field(
        default="postgres",
        alias="DB_USER",
        description="Имя пользователя базы данных",
    )

    db_pass: str = Field(
        default="password",
        alias="DB_PASS",
        description="Пароль пользователя базы данных",
    )

    db_host: str = Field(
        default="localhost",
        alias="DB_HOST",
        description="Хост базы данных",
    )
    
    db_port: str = Field(
        default="5432",
        alias="DB_PORT",
        description="Порт базы данных",
    )

    db_name: str = Field(
        default="postgres",
        alias="DB_NAME",
        description="Наименование базы данных",
    )

    db_echo: bool = Field(
        default=False,
        alias="DB_ECHO",
        description="Включить/выключить логирование SQL-запросов в консоль"
    )

    secret_key: str = Field(
        default="secret_key",
        alias="SECRET_KEY",
        description="Секретный ключ для токена",
    )

    algorithm: str = Field(
        default="HS256",
        alias="ALGORITHM",
        description="Алгоритм шифрования",
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        populate_by_name=True,
        case_sensitive=False,
        extra="ignore",
    )

settings = Settings()
