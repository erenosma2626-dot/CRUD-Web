from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.core.exceptions import (
    NotFoundError,
    BadRequestError,
    UnauthorizedError,
    InternalServerError,
)
from app.core.error_handlers import (
    not_found_handler,
    bad_request_handler,
    unauthorized_handler,
    internal_server_error_handler,
)
from app.core.database import engine, Base
from app.models.user import User  # noqa: F401
from app.api.tasks import router as tasks_router
from app.models.task import Task  # noqa: F401
from fastapi.middleware.cors import CORSMiddleware



Base.metadata.create_all(bind=engine)

app = FastAPI(title="Stajyer CRUD API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(BadRequestError, bad_request_handler)
app.add_exception_handler(UnauthorizedError, unauthorized_handler)
app.add_exception_handler(InternalServerError, internal_server_error_handler)

app.include_router(auth_router)

app.include_router(tasks_router)


@app.get("/health")
def health_check():
    """Basit ayakta-mi kontrolu. Faz 1'in ilk dogrulama noktasi."""
    return {"status": "ok"}


