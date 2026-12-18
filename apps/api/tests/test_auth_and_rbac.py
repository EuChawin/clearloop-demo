"""Tests for HS256 JWT authentication, role-based access control (TC-SEC-01/02), and audit logging."""

from collections.abc import Generator
from pathlib import Path

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.api import health as health_api
from app.config import settings
from app.db import session as db_session_module
from app.db.session import create_app_engine, get_db
from app.main import app
from app.models.audit_log import AuditLog
from app.models.protocol_rule import ProtocolRule
from app.models.user import User
from app.services.audit_service import verify_audit_chain
from app.services.auth_service import hash_password

API_ROOT = Path(__file__).resolve().parents[1]
TEST_PASSWORD = "clearloop-test-password"


@pytest.fixture(scope="module")
def auth_engine(tmp_path_factory: pytest.TempPathFactory):
    db_file = tmp_path_factory.mktemp("clearloop_auth_db") / "auth.db"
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

    engine = create_app_engine(url)
    SessionMaker = sessionmaker(
        bind=engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    with SessionMaker() as db:
        pw_hash = hash_password(TEST_PASSWORD)
        admin = User(
            username="admin",
            display_name="Auth Test Admin",
            email="admin@clearloop.local",
            password_hash=pw_hash,
            role="admin",
            department="Quality",
            is_active=True,
        )
        coord = User(
            username="nurse_coord",
            display_name="Auth Test Coordinator",
            email="coord@clearloop.local",
            password_hash=pw_hash,
            role="coordinator_nurse",
            department="Coordination",
            is_active=True,
        )
        rad = User(
            username="rad_staff",
            display_name="Auth Test Radiology Staff",
            email="rad@clearloop.local",
            password_hash=pw_hash,
            role="radiology_staff",
            department="Radiology",
            is_active=True,
        )
        reviewer = User(
            username="reviewer",
            display_name="Auth Test Reviewer",
            email="reviewer@clearloop.local",
            password_hash=pw_hash,
            role="reviewer",
            department="Audit",
            is_active=True,
        )
        db.add_all([admin, coord, rad, reviewer])
        db.flush()

        db.add(
            ProtocolRule(
                rule_code="RULE-AUTH-NODULE-90D",
                rule_name="Pulmonary Nodule 90-Day Rule",
                finding_category="pulmonary_nodule",
                modality_filter=None,
                min_interval_days=60,
                max_interval_days=120,
                priority_tier="SURVEILLANCE_T2",
                sla_due_days=90,
                anchor_basis="report_signed_at",
                default_assigned_role="coordinator_nurse",
                clinical_guideline_ref="TEST RULE",
                updated_by_user_id=admin.id,
            )
        )
        db.commit()

    yield engine
    engine.dispose()


@pytest.fixture()
def auth_db(auth_engine) -> Generator[Session, None, None]:
    SessionMaker = sessionmaker(
        bind=auth_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = SessionMaker()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def auth_client(
    auth_engine, monkeypatch: pytest.MonkeyPatch
) -> Generator[TestClient, None, None]:
    SessionMaker = sessionmaker(
        bind=auth_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    monkeypatch.setattr(db_session_module, "engine", auth_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", SessionMaker)
    monkeypatch.setattr(health_api, "engine", auth_engine)

    def _override_db() -> Generator[Session, None, None]:
        db = SessionMaker()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = _override_db
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


def _login_headers(client: TestClient, username: str) -> dict[str, str]:
    resp = client.post(
        "/api/v1/auth/login",
        json={"username": username, "password": TEST_PASSWORD},
    )
    assert resp.status_code == 200, resp.text
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_unauthenticated_blocked_while_health_is_public(auth_client: TestClient) -> None:
    health_resp = auth_client.get("/api/v1/health")
    assert health_resp.status_code == 200

    assert auth_client.get("/api/v1/cases").status_code == 401
    assert auth_client.get("/api/v1/auth/me").status_code == 401
    assert auth_client.get("/api/v1/audit-logs").status_code == 401
    assert auth_client.post("/api/v1/protocol-rules", json={}).status_code == 401


def test_login_invalid_and_valid_with_audit_log(
    auth_client: TestClient, auth_db: Session
) -> None:
    bad = auth_client.post(
        "/api/v1/auth/login",
        json={"username": "admin", "password": "wrong-password"},
    )
    assert bad.status_code == 401

    good = auth_client.post(
        "/api/v1/auth/login",
        json={"username": "admin", "password": TEST_PASSWORD},
    )
    assert good.status_code == 200
    body = good.json()
    assert body["token_type"] == "bearer"
    assert body["user"]["username"] == "admin"
    assert body["user"]["role"] == "admin"

    headers = {"Authorization": f"Bearer {body['access_token']}"}
    me_resp = auth_client.get("/api/v1/auth/me", headers=headers)
    assert me_resp.status_code == 200
    assert me_resp.json()["username"] == "admin"

    users_resp = auth_client.get("/api/v1/users", headers=headers)
    assert users_resp.status_code == 200
    assert len(users_resp.json()) >= 4

    login_logs = auth_db.scalars(
        select(AuditLog).where(AuditLog.action == "USER_LOGIN")
    ).all()
    assert len(login_logs) >= 1
    chain_ok, _ = verify_audit_chain(auth_db)
    assert chain_ok is True


def test_tc_sec_01_protocol_rule_admin_only(auth_client: TestClient) -> None:
    coord_headers = _login_headers(auth_client, "nurse_coord")
    admin_headers = _login_headers(auth_client, "admin")

    rule_payload = {
        "rule_code": "SEC01_TEST_RULE",
        "rule_name": "RBAC Admin-Only Rule Test",
        "finding_category": "pleural_effusion",
        "priority_tier": "URGENT_T1",
        "sla_due_days": 14,
        "default_assigned_role": "coordinator_nurse",
        "clinical_guideline_ref": "RBAC TEST",
    }

    denied = auth_client.post("/api/v1/protocol-rules", json=rule_payload, headers=coord_headers)
    assert denied.status_code == 403

    created = auth_client.post("/api/v1/protocol-rules", json=rule_payload, headers=admin_headers)
    assert created.status_code == 201
    rule_id = created.json()["id"]

    denied_patch = auth_client.patch(
        f"/api/v1/protocol-rules/{rule_id}",
        json={"sla_due_days": 21},
        headers=coord_headers,
    )
    assert denied_patch.status_code == 403


def test_tc_sec_02_tracking_closure_and_audit_rbac(
    auth_client: TestClient, auth_db: Session
) -> None:
    rad_headers = _login_headers(auth_client, "rad_staff")
    coord_headers = _login_headers(auth_client, "nurse_coord")
    reviewer_headers = _login_headers(auth_client, "reviewer")

    # Reviewer is read-only for import
    rev_import = auth_client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": "AUTH-REV-BLOCK",
            "patient_pseudonym": "PT-AUTH-00",
            "modality": "CT_CHEST",
            "department_origin": "OPD",
            "report_language": "en",
            "report_text": "CT Chest: 6 mm RUL nodule. Recommend repeat LDCT in 3 months.",
            "signed_at": "2027-02-02T09:00:00Z",
            "synthetic_attestation": True,
            "auto_extract": True,
        },
        headers=reviewer_headers,
    )
    assert rev_import.status_code == 403

    # Radiology staff imports report cleanly
    imp = auth_client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": "AUTH-SEC02-RPT",
            "patient_pseudonym": "PT-AUTH-01",
            "modality": "CT_CHEST",
            "department_origin": "OPD",
            "report_language": "en",
            "report_text": "CT Chest: 6 mm RUL nodule. Recommend repeat LDCT in 3 months.",
            "signed_at": "2027-02-02T09:00:00Z",
            "synthetic_attestation": True,
            "auto_extract": True,
        },
        headers=rad_headers,
    )
    assert imp.status_code == 201
    case_id = imp.json()["initial_case"]["id"]
    ext = imp.json()["extraction"]

    # Radiology staff cannot read audit-logs or run sla-sweep
    assert auth_client.get("/api/v1/audit-logs", headers=rad_headers).status_code == 403
    assert auth_client.post("/api/v1/admin/sla-sweep", headers=rad_headers).status_code == 403
    assert auth_client.get("/api/v1/audit-logs", headers=reviewer_headers).status_code == 200

    # Radiology staff CAN verify case, or coordinator_nurse can verify
    ver = auth_client.post(
        f"/api/v1/cases/{case_id}/verify",
        json={
            "verification_outcome": "VERIFIED_AS_EXTRACTED",
            "verified_finding": ext["finding_summary"],
            "verified_category": ext["finding_category"],
            "verified_anatomical_site": ext["anatomical_site"],
            "verified_recommendation": ext["recommended_action"],
            "verified_timeframe_text": ext["quoted_timeframe_text"],
            "verified_interval_days": ext["parsed_interval_days"],
            "supporting_quote": ext["verbatim_quote"],
            "supporting_quote_start": ext["quote_start_char"],
            "supporting_quote_end": ext["quote_end_char"],
        },
        headers=rad_headers,
    )
    assert ver.status_code == 200

    # TC-SEC-02: radiology_staff blocked from tracking & closure endpoints
    assert (
        auth_client.patch(
            f"/api/v1/cases/{case_id}/assignment",
            json={"assigned_role": "clinic_nurse"},
            headers=rad_headers,
        ).status_code
        == 403
    )
    assert (
        auth_client.post(
            f"/api/v1/cases/{case_id}/complete",
            json={"completion_reference": "ORD-BLOCK"},
            headers=rad_headers,
        ).status_code
        == 403
    )

    # coordinator_nurse succeeds on tracking & completion
    complete_resp = auth_client.post(
        f"/api/v1/cases/{case_id}/complete",
        json={
            "completion_reference": "ORD-COORD-OK",
            "completion_evidence_note": "Follow-up LDCT completed cleanly.",
        },
        headers=coord_headers,
    )
    assert complete_resp.status_code == 200
    assert complete_resp.json()["case"]["status"] == "COMPLETED_CLOSED"

    chain_ok, count = verify_audit_chain(auth_db)
    assert chain_ok is True
    assert count >= 4
