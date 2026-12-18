"""Tests for deterministic protocol rules engine and case review endpoints."""

from collections.abc import Generator
from datetime import datetime, timezone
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
def review_engine(tmp_path_factory: pytest.TempPathFactory):
    db_file = tmp_path_factory.mktemp("clearloop_review_db") / "review.db"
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
            display_name="Review Test Admin",
            email="admin@clearloop.local",
            password_hash="!test",
            role="admin",
            is_active=True,
        )
        db.add(admin)
        db.flush()

        db.add_all(
            [
                ProtocolRule(
                    rule_code="RULE-PULM-NODULE-90D",
                    rule_name="Pulmonary Nodule 90-Day Surveillance (Wildcard)",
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
                ),
                ProtocolRule(
                    rule_code="RULE-PULM-NODULE-30D-CT",
                    rule_name="Pulmonary Nodule 30-Day Surveillance (CT_CHEST Specific)",
                    finding_category="pulmonary_nodule",
                    modality_filter="CT_CHEST",
                    min_interval_days=0,
                    max_interval_days=59,
                    priority_tier="URGENT_T1",
                    sla_due_days=30,
                    anchor_basis="report_signed_at",
                    default_assigned_role="coordinator_nurse",
                    clinical_guideline_ref="TEST RULE",
                    updated_by_user_id=admin.id,
                ),
                ProtocolRule(
                    rule_code="RULE-LEAP-365D",
                    rule_name="Annual Surveillance 365 Days",
                    finding_category="other_actionable",
                    modality_filter=None,
                    min_interval_days=180,
                    max_interval_days=365,
                    priority_tier="ROUTINE_T3",
                    sla_due_days=365,
                    anchor_basis="report_signed_at",
                    default_assigned_role="clinic_nurse",
                    clinical_guideline_ref="TEST RULE",
                    updated_by_user_id=admin.id,
                ),
            ]
        )
        db.commit()

    yield engine
    engine.dispose()


@pytest.fixture()
def review_db(review_engine) -> Generator[Session, None, None]:
    SessionMaker = sessionmaker(
        bind=review_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = SessionMaker()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def review_client(
    review_engine, monkeypatch: pytest.MonkeyPatch
) -> Generator[TestClient, None, None]:
    SessionMaker = sessionmaker(
        bind=review_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    monkeypatch.setattr(db_session_module, "engine", review_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", SessionMaker)
    monkeypatch.setattr(health_api, "engine", review_engine)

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


def test_tc_pr_01_nodule_90d_due_date(review_client: TestClient) -> None:
    resp = review_client.post(
        "/api/v1/protocol-rules/preview",
        json={
            "finding_category": "pulmonary_nodule",
            "modality": "CT",
            "interval_days": 90,
            "signed_at": "2027-02-02T09:00:00Z",
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["matched_rule"]["rule_code"] == "RULE-PULM-NODULE-90D"
    assert body["priority_tier"] == "SURVEILLANCE_T2"
    assert body["calculated_due_date"] == "2027-05-03"
    assert body["fallback_required"] is False


def test_tc_pr_02_leap_year_365d(review_client: TestClient) -> None:
    resp = review_client.post(
        "/api/v1/protocol-rules/preview",
        json={
            "finding_category": "other_actionable",
            "modality": "CXR",
            "interval_days": 365,
            "signed_at": "2028-02-29T10:00:00Z",
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["matched_rule"]["rule_code"] == "RULE-LEAP-365D"
    assert body["calculated_due_date"] == "2029-02-28"


def test_tc_pr_03_modality_specificity_tie_break(
    review_client: TestClient, review_db: Session
) -> None:
    admin = review_db.query(User).filter(User.username == "admin").first()
    review_db.add(
        ProtocolRule(
            rule_code="RULE-PULM-NODULE-90D-CT-CHEST",
            rule_name="CT_CHEST Specific 90-Day Rule",
            finding_category="pulmonary_nodule",
            modality_filter="CT_CHEST",
            min_interval_days=60,
            max_interval_days=120,
            priority_tier="SURVEILLANCE_T2",
            sla_due_days=90,
            anchor_basis="report_signed_at",
            default_assigned_role="coordinator_nurse",
            clinical_guideline_ref="TEST SPECIFIC",
            updated_by_user_id=admin.id,
        )
    )
    review_db.commit()

    resp = review_client.post(
        "/api/v1/protocol-rules/preview",
        json={
            "finding_category": "pulmonary_nodule",
            "modality": "CT_CHEST",
            "interval_days": 90,
            "signed_at": "2027-02-02T09:00:00Z",
        },
    )
    assert resp.status_code == 200
    assert resp.json()["matched_rule"]["rule_code"] == "RULE-PULM-NODULE-90D-CT-CHEST"


def test_verify_edit_override_dismiss_abstain_lifecycle(
    review_client: TestClient, review_db: Session
) -> None:
    report_text = (
        "Findings: 6 mm RUL nodule, cannot rule out early neoplasm; "
        "แนะนำ repeat LDCT chest 3 mo (แพทย์ ER นัดติดตาม)"
    )
    imp = review_client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": "RPT-REV-01",
            "patient_pseudonym": "PT-REV-01",
            "modality": "CT_CHEST",
            "department_origin": "ED",
            "report_language": "bilingual",
            "report_text": report_text,
            "signed_at": "2027-02-02T09:00:00Z",
            "synthetic_attestation": True,
            "auto_extract": True,
        },
    )
    assert imp.status_code == 201
    case_id = imp.json()["initial_case"]["id"]
    ext = imp.json()["extraction"]

    detail_resp = review_client.get(f"/api/v1/cases/{case_id}")
    assert detail_resp.status_code == 200
    assert detail_resp.json()["case"]["case_number"] == imp.json()["initial_case"]["case_number"]

    # TC-PR-04: override_due_date with empty override_reason rejected 422
    bad_override = review_client.post(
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
            "override_due_date": "2027-04-01",
            "override_reason": "   ",
        },
    )
    assert bad_override.status_code == 422

    # Span mismatch rejected 422
    bad_span = review_client.post(
        f"/api/v1/cases/{case_id}/verify",
        json={
            "verification_outcome": "VERIFIED_AS_EXTRACTED",
            "verified_finding": ext["finding_summary"],
            "verified_category": ext["finding_category"],
            "verified_recommendation": ext["recommended_action"],
            "verified_interval_days": 90,
            "supporting_quote": "Wrong altered quote",
            "supporting_quote_start": ext["quote_start_char"],
            "supporting_quote_end": ext["quote_end_char"],
        },
    )
    assert bad_span.status_code == 422

    # Edit interval 90 -> 30 and verify -> sets human_edited_flag=True and matches URGENT_T1 30d rule
    verify_ok = review_client.post(
        f"/api/v1/cases/{case_id}/verify",
        json={
            "verification_outcome": "VERIFIED_AS_EXTRACTED",
            "verified_finding": ext["finding_summary"],
            "verified_category": ext["finding_category"],
            "verified_anatomical_site": ext["anatomical_site"],
            "verified_recommendation": ext["recommended_action"],
            "verified_timeframe_text": "1 month",
            "verified_interval_days": 30,
            "supporting_quote": ext["verbatim_quote"],
            "supporting_quote_start": ext["quote_start_char"],
            "supporting_quote_end": ext["quote_end_char"],
        },
    )
    assert verify_ok.status_code == 200
    vbody = verify_ok.json()
    assert vbody["case"]["status"] == "VERIFIED_PENDING_ACTION"
    assert vbody["case"]["human_edited_flag"] is True
    assert vbody["case"]["verification_outcome"] == "VERIFIED_WITH_EDITS"
    assert vbody["case"]["priority_tier"] == "URGENT_T1"
    assert vbody["case"]["due_date"] == "2027-03-04"
    assert vbody["protocol_rule"]["rule_code"] == "RULE-PULM-NODULE-30D-CT"

    summary = review_client.get("/api/v1/cases/summary").json()
    assert summary["active"] == 1
    assert summary["pending_review"] == 0

    # Import second case for abstain + dismiss flow
    imp2 = review_client.post(
        "/api/v1/reports/import/single",
        json={
            "external_report_id": "RPT-REV-02",
            "patient_pseudonym": "PT-REV-02",
            "modality": "CT_CHEST",
            "department_origin": "OPD",
            "report_language": "en",
            "report_text": "Findings: 5 mm RUL nodule. Recommend follow-up CT in 3 months.",
            "signed_at": "2027-02-02T09:00:00Z",
            "synthetic_attestation": True,
            "auto_extract": True,
        },
    )
    case2_id = imp2.json()["initial_case"]["id"]

    abs_resp = review_client.post(
        f"/api/v1/cases/{case2_id}/abstain",
        json={"target_role": "physician", "note": "Need clinical correlation with prior outside CT."},
    )
    assert abs_resp.status_code == 200
    assert abs_resp.json()["case"]["status"] == "ABSTAINED_MANUAL_REVIEW"
    assert abs_resp.json()["case"]["assigned_role"] == "physician"

    dis_resp = review_client.post(
        f"/api/v1/cases/{case2_id}/dismiss",
        json={"reason_code": "ALREADY_COMPLETED_EXTERNALLY", "note": "Patient brought outside CT."},
    )
    assert dis_resp.status_code == 200
    assert dis_resp.json()["case"]["status"] == "DISMISSED_NO_ACTION"

    valid, count = verify_audit_chain(review_db)
    assert valid is True
    assert count >= 8
