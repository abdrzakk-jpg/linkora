
# /dashboard routers



from .me import me_router
from fastapi import APIRouter

dashboard_router = APIRouter(
    prefix="/dashboard"
)

dashboard_router.include_router(me_router)