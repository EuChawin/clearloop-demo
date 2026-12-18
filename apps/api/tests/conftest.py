"""Pytest fixtures creating an isolated SQLite database via Alembic."""

from collections.abc import Generator
from pathlib import Path
import sys

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

API_ROOT = Path(__file__).resolve().parents[1]
if str(API_ROOT) not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from app.api import health as health_api  # noqa: E402
from app.config import settings  # noqa: E402
from app.db import session as db_session_module  # noqa: E402
from app.db.session import create_app_engine, get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models.user import User  # noqa: E402
from app.services.auth_service import create_access_token, hash_password  # noqa: E402


@pytest.fixture(scope="session")
def test_db_url(tmp_path_factory: pytest.TempPathFactory) -> str:
    """Create a fresh temporary SQLite file and apply Alembic migrations."""
    db_file = tmp_path_factory.mktemp("clearloop_test_db") / "test_clearloop.db"
    url = f"sqlite+pysqlite:///{db_file.as_posix()}"

    original_url = settings.database_url
    settings.database_url = url
    try:
        alembic_cfg = Config(str(API_ROOT / "alembic.ini"))
        alembic_cfg.set_main_option("script_location", str(API_ROOT / "alembic"))
        alembic_cfg.set_main_option("sqlalchemy.url", url)
        command.upgrade(alembic_cfg, "head")
    finally:
        settings.database_url = original_url

    return url


@pytest.fixture(scope="session")
def test_engine(test_db_url: str):
    """Create a SQLAlchemy engine bound to the migrated test SQLite file."""
    engine = create_app_engine(test_db_url)
    SessionMaker = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
    with SessionMaker() as db:
        if db.scalar(select(User.id).where(User.username == "admin")) is None:
            db.add(
                User(
                    username="admin",
                    display_name="Conftest Admin",
                    email="admin@clearloop.local",
                    password_hash=hash_password("clearloop-dev"),
                    role="admin",
                    is_active=True,
                )
            )
            db.commit()
    yield engine
    engine.dispose()


@pytest.fixture()
def db_session(test_engine) -> Generator[Session, None, None]:
    """Provide a clean SQLAlchemy session for direct DB tests."""
    TestingSessionLocal = sessionmaker(
        bind=test_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def client(test_engine, monkeypatch: pytest.MonkeyPatch) -> Generator[TestClient, None, None]:
    """FastAPI TestClient wired to the isolated test SQLite engine."""
    TestingSessionLocal = sessionmaker(
        bind=test_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )

    monkeypatch.setattr(db_session_module, "engine", test_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", TestingSessionLocal)
    monkeypatch.setattr(health_api, "engine", test_engine)

    def _override_get_db() -> Generator[Session, None, None]:
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    with TestingSessionLocal() as db:
        admin = db.scalar(select(User).where(User.username == "admin"))
        assert admin is not None
        token, _ = create_access_token(
            subject=str(admin.id), username=admin.username, role=admin.role
        )

    app.dependency_overrides[get_db] = _override_get_db
    with TestClient(app) as test_client:
        test_client.headers.update({"Authorization": f"Bearer {token}"})
        yield test_client
    app.dependency_overrides.clear()
