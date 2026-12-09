
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from scalar_fastapi import Layout, Theme, get_scalar_api_reference
from app.utils.utils import src
from app.core.logger import logger
from app.api import v1_redirect, v1_short_url  # import routers
from app.db import Base, engine
from app.core.config import limiter, allowed_origins, settings as env


# creating FastAPI instance 
app = FastAPI(
    docs_url=None,  # تعطيل Swagger
    redoc_url=None,  # تعطيل ReDoc
)
app.state.limiter = limiter

file = src(__file__)

# init the CORS-MidllWare
app.add_middleware(
    CORSMiddleware, 
    allow_origins=allowed_origins, # 
    allow_credentials=True,
    allow_methods=["*"], # GET, POST,PUT,PATCH,DELETE,OPTIONS ...
    allow_headers=["*"], # 
)




# init db in production environment
if env.ENVIRONMENT == "production":
    Base.metadata.create_all(bind=engine)



# * ===================|Updating-Docs-UI|=================== *#
@app.get("/docs", include_in_schema=False)
async def scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        layout=Layout.CLASSIC,
        theme=Theme.DEEP_SPACE,
        title="API Docs",
    )
# * ======================================================== *#


@app.get("/")
def home():
    return {"status": "ALIVE"}
# import routers
app.include_router(v1_short_url.router)
app.include_router(v1_redirect.router)


logger.success(f"<{file}>:: Status: ALIVE")



app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)