######################################
#
#   Общий модуль для подключения к БД
#
######################################

from collections.abc import (
    Generator,
    AsyncGenerator,
)

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.orm import (
    Session,
    sessionmaker,
    DeclarativeBase,
)

from app.core.setting import settings


class Base(DeclarativeBase):
    pass

# --------------- Cинхронное подключение к SQLite -------------------------

engine = create_engine(settings.sqlite_database_url, echo=True)
SessionLocal = sessionmaker(bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Зависимость для получения сессии базы данных.
    Создаёт новую сессию для каждого запроса и закрывает её после обработки.
    """
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --------------- Асинхронное подключение к PostgreSQL -----------------------

async_engine = create_async_engine(
    f"postgresql+asyncpg://{settings.db_user}:{settings.db_pass}@{settings.db_host}:{settings.db_port}/{settings.db_name}",
    echo=settings.db_echo,
    )

async_session_maker = async_sessionmaker(
    bind=async_engine,
    expire_on_commit=False,
    class_=AsyncSession,
    )


async def get_async_db()-> AsyncGenerator[AsyncSession, None]:
    """
    Зависимость для получения асинхронной сессии базы данных.
    Предоставляет асинхронную сессию SQLAlchemy для работы с базой данных PostgreSQL.
    """
    async with async_session_maker() as session:
        yield session
