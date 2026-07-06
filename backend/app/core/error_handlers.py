from fastapi.responses import JSONResponse
from app.core.exceptions import (
    NotFoundError,
    BadRequestError,
    UnauthorizedError,
    InternalServerError,
)

async def not_found_handler(request, exc: NotFoundError):
    return JSONResponse(status_code=404, content={"error": exc.detail})


async def unauthorized_handler(request, exc: UnauthorizedError):
    return JSONResponse(status_code=401, content={"error": exc.detail})


async def internal_server_error_handler(request, exc: InternalServerError):
    return JSONResponse(status_code=500, content={"error": exc.detail})

async def bad_request_handler(request, exc: BadRequestError):
    return JSONResponse(status_code=400, content={"error": exc.detail})