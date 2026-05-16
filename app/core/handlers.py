from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.exceptions import AppException
from app.schemas.response import ErrorResponse


async def app_exception_handler(request: Request, exception: AppException):
    error_response = ErrorResponse(
        success = False,
        error = {
            "code": exception.code,
            "message": exception.message
        }
    )

    return JSONResponse(
        status_code = exception.status_code,
        content= error_response.model_dump()
    )

