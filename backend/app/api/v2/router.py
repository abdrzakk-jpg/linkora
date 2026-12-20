
# /v2 routers



from fastapi import APIRouter
from .refresh_token import refresh_router
from .signup import signup_router
from .signin import signin_router
from .resource import resource_provider

v2_router = APIRouter(
    prefix="/v2"
)




v2_router.include_router(refresh_router)
v2_router.include_router(signup_router)
v2_router.include_router(signin_router)
v2_router.include_router(resource_provider)