#############################
#
#   Основной модуль сервиса
#
#############################

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.category import router as categories_router
from app.routers.product import router as products_router
from app.routers.user import router as user_router
from app.routers.review import router as review_router


app = FastAPI(
    title="ecommerce",
)

api_app = FastAPI(
    title="ecommerce-api",
    root_path="/api",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5175",],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["*"],
    expose_headers=["Set-Cookie"],
    max_age=3600,
)

api_app.include_router(categories_router)
api_app.include_router(products_router)
api_app.include_router(user_router)
api_app.include_router(review_router)

app.mount("/api", api_app)
