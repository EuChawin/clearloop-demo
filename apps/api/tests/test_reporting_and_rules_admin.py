"""Tests for Reporting & Quality Telemetry (View D) and Protocol Rules Admin CRUD."""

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
def metrics_engine(tmp_path_factory: pytest.TempPathFactory):
    db_file = tmp_path_factory.mktemp("clearloop_metrics_db") / "metrics.db"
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
            display_name="Metrics Test Admin",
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
def metrics_db(metrics_engine) -> Generator[Session, None, None]:
    SessionMaker = sessionmaker(
        bind=metrics_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = SessionMaker()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def metrics_client(
    metrics_engine, monkeypatch: pytest.MonkeyPatch
) -> Generator[TestClient, None, None]:
    SessionMaker = sessionmaker(
        bind=metrics_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    monkeypatch.setattr(db_session_module, "engine", metrics_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", SessionMaker)
    monkeypatch.setattr(health_api, "engine", metrics_engine)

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


def test_protocol_rules_crud_and_reporting_metrics(
    metrics_client: TestClient, metrics_db: Session
) -> None:
    # 1. Create rule
    create_resp = metrics_client.post(
        "/api/v1/protocol-rules",
        json={
            "rule_code": "PLEURAL_EFFUSION_14D",
            "rule_name": "Pleural Effusion Urgent Clinic Follow-Up",
            "finding_category": "pleural_effusion",
            "priority_tier": "URGENT_T1",
            "sla_due_days": 14,
            "default_assigned_role": "coordinator_nurse",
            "clinical_guideline_ref": "DEV TEST EFFUSION RULE",
        },
    )
    assert create_resp.status_code == 201
    rule_data = create_resp.json()
    assert rule_data["version"] == 1
    rule_id = rule_data["id"]

    # Duplicate rule_code -> 409
    dup_resp = metrics_client.post(
        "/api/v1/protocol-rules",
        json={
            "rule_code": "PLEURAL_EFFUSION_14D",
            "rule_name": "Duplicate",
            "finding_category": "pleural_effusion",
            "priority_tier": "URGENT_T1",
            "sla_due_days": 14,
            "clinical_guideline_ref": "DUP",
        },
    )
    assert dup_resp.status_code == 409

    # Patch rule -> version increments to 2
    patch_resp = metrics_client.patch(
        f"/api/v1/protocol-rules/{rule_id}",
        json={"sla_due_days": 10, "is_active": False},
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["version"] == 2
    assert patch_resp.json()["sla_due_days"] == 10
    assert patch_resp.json()["is_active"] is False

    # 2. Import 2 reports, verify+edit 1 and complete it, dismiss 1 as NOT_CLINICALLY_INDICATED
    r1 = metrics_client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": "RPT-MET-01",
            "patient_pseudonym": "PT-MET-01",
            "modality": "CT_CHEST",
            "department_origin": "ED",
            "report_language": "en",
            "report_text": "CT Chest: 6 mm RUL nodule. Recommend repeat LDCT in 3 months.",
            "signed_at": "2027-02-01T09:00:00Z",
            "synthetic_attestation": True,
        },
    )
    c1_id = r1.json()["initial_case"]["id"]
    ext1 = r1.json()["extraction"]

    ver_resp = metrics_client.post(
        f"/api/v1/cases/{c1_id}/verify",
        json={
            "verification_outcome": "VERIFIED_WITH_EDITS",
            "verified_finding": "Edited: 6 mm RUL solid nodule",
            "verified_category": ext1["finding_category"],
            "verified_recommendation": ext1["recommended_action"],
            "verified_interval_days": 90,
            "supporting_quote": ext1["verbatim_quote"],
            "supporting_quote_start": ext1["quote_start_char"],
            "supporting_quote_end": ext1["quote_end_char"],
        },
    )
    assert ver_resp.status_code == 200

    comp_resp = metrics_client.post(
        f"/api/v1/cases/{c1_id}/complete",
        json={"completion_reference": "CT-MET-DONE"},
    )
    assert comp_resp.status_code == 200

    r2 = metrics_client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": "RPT-MET-02",
            "patient_pseudonym": "PT-MET-02",
            "modality": "CXR",
            "department_origin": "OPD",
            "report_language": "en",
            "report_text": "CXR: Mild subsegmental atelectasis. Recommend clinical correlation.",
            "signed_at": "2027-02-02T09:00:00Z",
            "synthetic_attestation": True,
        },
    )
    c2_id = r2.json()["initial_case"]["id"]
    dis_resp = metrics_client.post(
        f"/api/v1/cases/{c2_id}/dismiss",
        json={"reason_code": "NOT_CLINICALLY_INDICATED", "note": "Resolved on prior exam."},
    )
    assert dis_resp.status_code == 200

    # 3. Check reporting endpoint
    rep = metrics_client.get("/api/v1/metrics/reporting?days=90")
    assert rep.status_code == 200
    body = rep.json()
    assert body["total_reports"] == 2
    assert body["total_cases"] == 2
    assert body["completed_closed"] == 1
    assert body["dismissed_no_action"] == 1
    assert body["ai_telemetry"]["total_extractions"] == 2
    assert body["ai_telemetry"]["verified_exact_count"] == 2
    assert body["ai_telemetry"]["span_grounding_pass_rate"] == 1.0
    assert body["ai_telemetry"]["human_verified_cases"] == 2
    assert body["ai_telemetry"]["human_edited_count"] == 1
    assert body["ai_telemetry"]["human_correction_rate"] == 0.5
    assert body["ai_telemetry"]["rejected_false_positives"] == 1
    assert len(body["by_modality_dept"]) == 2
    assert body["unresolved_breakdown"] == [
        {"reason_code": "NOT_CLINICALLY_INDICATED", "count": 1}
    ]

    valid, count = verify_audit_chain(metrics_db)
    assert valid is True
    assert count >= 8
