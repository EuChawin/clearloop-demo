"""Health-check endpoint verifying DB connectivity and Alembic revision."""

from fastapi import APIRouter
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.config import settings
from app.db.session import engine
from app.schemas.case import DatabaseHealth, HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def get_health() -> HealthResponse:
    """Return service status, DB connectivity, and current Alembic revision."""
    dialect_name = engine.dialect.name
    connected = False
    migration_revision: str | None = None

    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            connected = True
            try:
                row = conn.execute(text("SELECT version_num FROM alembic_version LIMIT 1")).first()
                if row is not None:
                    migration_revision = str(row[0])
            except SQLAlchemyError:
                migration_revision = None
    except SQLAlchemyError:
        connected = False

    return HealthResponse(
        status="ok" if connected else "degraded",
        service="clearloop-api",
        version=settings.app_version,
        database=DatabaseHealth(
            connected=connected,
            dialect=dialect_name,
            migration_revision=migration_revision,
        ),
        environment=settings.app_env,
        synthetic_dev_only=settings.synthetic_dev_only,
    )
