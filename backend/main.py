
from app.controllers import validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from scalar_fastapi import Layout, Theme, get_scalar_api_reference
from app.utils import src
from app.api import (v1_redirect, v1_short_url, v2_signup, v2_signin, v2_refresh_token)  # import routers
from app.db import Base, engine
from app.core import (limiter, allowed_origins, settings as env, logger)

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
    allow_origins=["*"] if env.ENVIRONMENT != "production" else allowed_origins, # 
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
app.include_router(v2_signup.router)
app.include_router(v2_signin.router)
app.include_router(v2_refresh_token.router)



app.add_exception_handler(RequestValidationError, handler=validation_exception_handler)
app.add_exception_handler(RateLimitExceeded, handler=_rate_limit_exceeded_handler)

logger.success(f"<{file}>:: Status: ALIVE")
