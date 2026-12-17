
# /v1 routers

from fastapi import APIRouter
from .redirect import redirect_router
from .short_url import shorturl_router

v1_router = APIRouter(
    prefix="/v1"
)

v1_router.include_router(shorturl_router)
v1_router.include_router(redirect_router)