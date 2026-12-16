from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.security import credentials_exception


async def validation_exception_handler(request: Request,exception: RequestValidationError):
    missing_fields = exception.errors()[0].get("loc")
    if "access_token" in missing_fields or "refresh_token" in missing_fields:
        return JSONResponse(
            status_code=401,
            content={"detail": "Unauthorized"}
        )
    
    return JSONResponse(
        status_code=422,
        content={"detail": "missing_fields", "fields":missing_fields}
    )