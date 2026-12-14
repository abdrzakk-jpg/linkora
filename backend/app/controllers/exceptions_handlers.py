from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


async def validation_exception_handler(request: Request,exception: RequestValidationError):
	
    missing_fields = [error for error in exception.errors()]
    return JSONResponse(
        status_code=422,
        content={"detail": missing_fields[0]}
)