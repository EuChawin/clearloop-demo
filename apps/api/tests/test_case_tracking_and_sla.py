"""Tests for case tracking updates, closure workflows, and deterministic SLA overdue sweep."""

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
from app.models.protocol_rule import ProtocolRule
from app.models.user import User
from app.services.audit_service import verify_audit_chain
from app.services.auth_service import create_access_token

API_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def tracking_engine(tmp_path_factory: pytest.TempPathFactory):
    db_file = tmp_path_factory.mktemp("clearloop_tracking_db") / "tracking.db"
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
        admin = User(
            username="admin",
            display_name="Tracking Test Admin",
            email="admin@clearloop.local",
            password_hash="!test",
            role="admin",
            is_active=True,
        )
        db.add(admin)
        db.flush()
        db.add(
            ProtocolRule(
                rule_code="RULE-NODULE-90D",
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
def tracking_db(tracking_engine) -> Generator[Session, None, None]:
    SessionMaker = sessionmaker(
        bind=tracking_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = SessionMaker()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def tracking_client(
    tracking_engine, monkeypatch: pytest.MonkeyPatch
) -> Generator[TestClient, None, None]:
    SessionMaker = sessionmaker(
        bind=tracking_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    monkeypatch.setattr(db_session_module, "engine", tracking_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", SessionMaker)
    monkeypatch.setattr(health_api, "engine", tracking_engine)

    def _override_db() -> Generator[Session, None, None]:
        db = SessionMaker()
        try:
            yield db
        finally:
            db.close()

    with SessionMaker() as db:
        admin = db.scalar(select(User).where(User.username == "admin"))
        assert admin is not None
        token, _ = create_access_token(
            subject=str(admin.id), username=admin.username, role=admin.role
        )

    app.dependency_overrides[get_db] = _override_db
    with TestClient(app) as client:
        client.headers.update({"Authorization": f"Bearer {token}"})
        yield client
    app.dependency_overrides.clear()


def _create_verified_case(client: TestClient, ext_id: str, pt_id: str) -> str:
    text = "CT Chest: 6 mm RUL nodule. Recommend repeat LDCT in 3 months."
    imp = client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": ext_id,
            "patient_pseudonym": pt_id,
            "modality": "CT_CHEST",
            "department_origin": "OPD",
            "report_language": "en",
            "report_text": text,
            "signed_at": "2027-02-02T09:00:00Z",
            "synthetic_attestation": True,
            "auto_extract": True,
        },
    )
    assert imp.status_code == 201
    case_id = imp.json()["initial_case"]["id"]
    ext = imp.json()["extraction"]

    ver = client.post(
        f"/api/v1/cases/{case_id}/verify",
        json={
            "verification_outcome": "VERIFIED_AS_EXTRACTED",
            "verified_finding": ext["finding_summary"],
            "verified_category": ext["finding_category"],
            "verified_anatomical_site": ext["anatomical_site"],
            "verified_recommendation": ext["recommended_action"],
            "verified_timeframe_text": ext["quoted_timeframe_text"],
            "verified_interval_days": 90,
            "supporting_quote": ext["verbatim_quote"],
            "supporting_quote_start": ext["quote_start_char"],
            "supporting_quote_end": ext["quote_end_char"],
        },
    )
    assert ver.status_code == 200
    assert ver.json()["case"]["due_date"] == "2027-05-03"
    return case_id


def test_tracking_assignment_appointment_override_sla_and_closure(
    tracking_client: TestClient, tracking_db: Session
) -> None:
    case1_id = _create_verified_case(tracking_client, "RPT-TRK-01", "PT-TRK-01")

    # 1. Reassign role
    r_assign = tracking_client.patch(
        f"/api/v1/cases/{case1_id}/assignment",
        json={"assigned_role": "clinic_nurse"},
    )
    assert r_assign.status_code == 200
    assert r_assign.json()["case"]["assigned_role"] == "clinic_nurse"

    # 2. Update appointment -> SCHEDULED
    r_appt = tracking_client.patch(
        f"/api/v1/cases/{case1_id}/appointment",
        json={
            "appointment_status": "APPOINTMENT_BOOKED",
            "appointment_date": "2027-05-01",
            "referral_reference": "REF-2027-101",
        },
    )
    assert r_appt.status_code == 200
    assert r_appt.json()["case"]["status"] == "SCHEDULED"
    assert r_appt.json()["case"]["appointment_status"] == "APPOINTMENT_BOOKED"

    # 3. Override due date short reason (<10 chars) -> 422; valid reason -> 200
    r_bad_ov = tracking_client.post(
        f"/api/v1/cases/{case1_id}/override-due-date",
        json={"new_due_date": "2027-05-10", "reason": "Too short"},
    )
    assert r_bad_ov.status_code == 422

    r_ok_ov = tracking_client.post(
        f"/api/v1/cases/{case1_id}/override-due-date",
        json={
            "new_due_date": "2027-05-10",
            "reason": "Patient requested postponement by 1 week for travel",
        },
    )
    assert r_ok_ov.status_code == 200
    assert r_ok_ov.json()["case"]["due_date"] == "2027-05-10"
    assert r_ok_ov.json()["case"]["due_date_overridden"] is True

    # 4. SLA sweep past 2027-05-10 -> OVERDUE
    r_sweep = tracking_client.post(
        "/api/v1/admin/sla-sweep",
        json={"reference_date": "2027-05-12"},
    )
    assert r_sweep.status_code == 200
    assert r_sweep.json()["transitioned_to_overdue_count"] == 1
    assert tracking_client.get("/api/v1/cases/summary").json()["overdue"] == 1

    # 5. Complete case -> COMPLETED_CLOSED; re-completing returns 409
    r_comp = tracking_client.post(
        f"/api/v1/cases/{case1_id}/complete",
        json={
            "completion_reference": "CT-CHEST-2027-0515",
            "completion_evidence_note": "Repeat LDCT performed; nodule stable.",
        },
    )
    assert r_comp.status_code == 200
    assert r_comp.json()["case"]["status"] == "COMPLETED_CLOSED"
    assert r_comp.json()["case"]["appointment_status"] == "COMPLETED"

    r_recomp = tracking_client.post(
        f"/api/v1/cases/{case1_id}/complete",
        json={"completion_reference": "DUP"},
    )
    assert r_recomp.status_code == 409

    # 6. Second case closed as unresolved (PATIENT_DECLINED)
    case2_id = _create_verified_case(tracking_client, "RPT-TRK-02", "PT-TRK-02")
    r_unres = tracking_client.post(
        f"/api/v1/cases/{case2_id}/close-unresolved",
        json={
            "unresolved_reason_code": "PATIENT_DECLINED",
            "unresolved_reason_note": "Patient declined repeat CT after phone discussion.",
        },
    )
    assert r_unres.status_code == 200
    assert r_unres.json()["case"]["status"] == "UNRESOLVED_CLOSED"

    summary = tracking_client.get("/api/v1/cases/summary").json()
    assert summary == {
        "pending_review": 0,
        "active": 0,
        "overdue": 0,
        "completed": 2,
    }

    valid, count = verify_audit_chain(tracking_db)
    assert valid is True
    assert count >= 12
