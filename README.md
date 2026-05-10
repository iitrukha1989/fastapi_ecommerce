# FastAPI-Ecommerce

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://python.org)

### Описание проекта:

Учебный проект по курсу [FastAPI для начинающих](https://stepik.org/180000)

### Структура проекта:

```
app/
├── main.py
├── constants/
│   └── user.py
├── core/
│   ├── auth.py
│   ├── database.py
│   └── setting.py
├── dependencies/
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   └── user.py
├── features/
│   └── review.py
├── mappers/
│   └── user.py
├── migrations/
│   ├── README
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 2fe328b0fcdb_init_schemas.py
├── models/
│   ├── category.py
│   ├── common.py
│   ├── product.py
│   ├── review.py
│   └── user.py
├── routers/
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   └── user.py
├── schemas/
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   └── user.py
└── services/
    ├── category.py
    ├── product.py
    └── review.py
```

### Локальный запуск проекта:

1. Предварительная настройка схемы БД
2. Выполнение запуск сервиса, через команду: ```docker compose up -d --build```
3. Выполнить миграцию, через команду: ```alembic upgrade head``` 


### TODO:

Требуется настройка скриптов автоматической генерации миграции.
