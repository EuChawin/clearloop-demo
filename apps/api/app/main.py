"""FastAPI application entrypoint for ClearLoop API."""

from contextlib import asynccontextmanager
import logging
from pathlib import Path
import sys

from alembic import command
from alembic.config import Config
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import inspect, select, text

from app.api import api_router
from app.config import settings
from app.db.session import SessionLocal, engine, normalize_database_url
from app.models.user import User

logger = logging.getLogger("clearloop.api")
API_ROOT = Path(__file__).resolve().parents[1]
_bootstrapped = False


def _bootstrap_demo_database_once() -> None:
    """Idempotently run Alembic migrations and demo seeders when opted in for cloud demos."""
    global _bootstrapped
    if _bootstrapped or not (settings.auto_bootstrap_demo_db and settings.synthetic_dev_only):
        return

    with engine.connect() as lock_conn:
        is_pg = engine.dialect.name == "postgresql"
        if is_pg:
            lock_conn.execute(text("SELECT pg_advisory_lock(84729104)"))
            lock_conn.commit()
        try:
            has_alembic = inspect(lock_conn).has_table("alembic_version")
            lock_conn.commit()
            if not has_alembic:
                alembic_cfg = Config(str(API_ROOT / "alembic.ini"))
                alembic_cfg.set_main_option("script_location", str(API_ROOT / "alembic"))
                normalized_url = normalize_database_url(settings.database_url)
                alembic_cfg.set_main_option("sqlalchemy.url", normalized_url.replace("%", "%%"))
                command.upgrade(alembic_cfg, "head")

            with SessionLocal() as db:
                has_admin = db.scalar(select(User.id).where(User.username == "admin")) is not None

            if not has_admin:
                if str(API_ROOT) not in sys.path:
                    sys.path.insert(0, str(API_ROOT))
                from scripts.seed_demo_data import seed_demo

                seed_demo()

            _bootstrapped = True
        finally:
            if is_pg:
                try:
                    lock_conn.execute(text("SELECT pg_advisory_unlock(84729104)"))
                    lock_conn.commit()
                except Exception:
                    logger.warning("Failed to release advisory lock cleanly", exc_info=True)


@asynccontextmanager
async def _lifespan(_application: FastAPI):
    _bootstrap_demo_database_once()
    yield


def create_app() -> FastAPI:
    """Construct and configure the FastAPI application."""
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/api/v1/docs",
        openapi_url="/api/v1/openapi.json",
        lifespan=_lifespan,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        _request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Request validation failed.",
                    "details": exc.errors(),
                }
            },
        )

    @application.exception_handler(HTTPException)
    async def http_exception_handler(_request: Request, exc: HTTPException) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "code": f"HTTP_{exc.status_code}",
                    "message": str(exc.detail),
                    "details": None,
                }
            },
        )

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(_request: Request, exc: Exception) -> JSONResponse:
        logger.exception("Unhandled exception in ClearLoop API: %s", exc)
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": "INTERNAL_SERVER_ERROR",
                    "message": "An unexpected internal error occurred.",
                    "details": None,
                }
            },
        )

    application.include_router(api_router, prefix=settings.api_v1_prefix)
    return application


app = create_app()
