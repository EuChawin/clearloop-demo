"""Tests for deterministic 180-day duplicate detection, resolution, and CSV/JSON batch import."""

from collections.abc import Generator
from datetime import datetime, timedelta, timezone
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
from app.models.case import Case
from app.models.protocol_rule import ProtocolRule
from app.models.user import User
from app.services.audit_service import verify_audit_chain
from app.services.auth_service import create_access_token

API_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def dedup_engine(tmp_path_factory: pytest.TempPathFactory):
    db_file = tmp_path_factory.mktemp("clearloop_dedup_db") / "dedup.db"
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
            display_name="Dedup Test Admin",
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
                ),
                ProtocolRule(
                    rule_code="RULE-TB-7D",
                    rule_name="Presumptive TB 7-Day Rule",
                    finding_category="presumptive_tb",
                    modality_filter=None,
                    min_interval_days=0,
                    max_interval_days=14,
                    priority_tier="URGENT_T1",
                    sla_due_days=7,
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
def dedup_db(dedup_engine) -> Generator[Session, None, None]:
    SessionMaker = sessionmaker(
        bind=dedup_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = SessionMaker()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def dedup_client(
    dedup_engine, monkeypatch: pytest.MonkeyPatch
) -> Generator[TestClient, None, None]:
    SessionMaker = sessionmaker(
        bind=dedup_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    monkeypatch.setattr(db_session_module, "engine", dedup_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", SessionMaker)
    monkeypatch.setattr(health_api, "engine", dedup_engine)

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


def _import_and_verify(
    client: TestClient,
    *,
    ext_id: str,
    pt_id: str,
    text: str,
    site: str | None = None,
) -> dict:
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
            "verified_anatomical_site": site if site is not None else ext["anatomical_site"],
            "verified_recommendation": ext["recommended_action"],
            "verified_timeframe_text": ext["quoted_timeframe_text"],
            "verified_interval_days": ext["parsed_interval_days"] or 90,
            "supporting_quote": ext["verbatim_quote"],
            "supporting_quote_start": ext["quote_start_char"],
            "supporting_quote_end": ext["quote_end_char"],
        },
    )
    assert ver.status_code == 200
    return ver.json()


def test_tc_dd_01_02_03_and_duplicate_resolution(
    dedup_client: TestClient, dedup_db: Session
) -> None:
    # Base case for PT-88419 RUL nodule
    c1 = _import_and_verify(
        dedup_client,
        ext_id="RPT-DD-01A",
        pt_id="PT-88419",
        text="CT Chest: 6 mm RUL nodule. Recommend repeat LDCT in 3 months.",
        site="RUL",
    )
    c1_id = c1["case"]["id"]
    assert c1["case"]["duplicate_flag"] is False

    # TC-DD-01: Same patient, same category, same site (RUL) within 14 days -> duplicate flagged
    c2 = _import_and_verify(
        dedup_client,
        ext_id="RPT-DD-01B",
        pt_id="PT-88419",
        text="CT Chest repeat: 6 mm RUL nodule. Recommend repeat LDCT in 3 months.",
        site="RUL",
    )
    c2_id = c2["case"]["id"]
    assert c2["case"]["duplicate_flag"] is True

    dups_resp = dedup_client.get(f"/api/v1/cases/{c2_id}/duplicates")
    assert dups_resp.status_code == 200
    matches = dups_resp.json()["candidate_matches"]
    assert len(matches) == 1
    assert matches[0]["case_id"] == c1_id
    assert matches[0]["similarity_score"] >= 0.75

    # Resolve c2 via LINK_AS_DUPLICATE -> dismissed cleanly
    link_resp = dedup_client.post(
        f"/api/v1/cases/{c2_id}/resolve-duplicate",
        json={
            "resolution": "LINK_AS_DUPLICATE",
            "target_case_id": c1_id,
            "note": "Repeat scan for same RUL nodule already tracked.",
        },
    )
    assert link_resp.status_code == 200
    assert link_resp.json()["case"]["status"] == "DISMISSED_NO_ACTION"
    assert link_resp.json()["case"]["duplicate_flag"] is False

    # TC-DD-02: Same patient, same category, DIFFERENT anatomical site (LLL vs RUL) -> not flagged
    c3 = _import_and_verify(
        dedup_client,
        ext_id="RPT-DD-02",
        pt_id="PT-88419",
        text="CT Chest: 7 mm LLL nodule. Recommend repeat LDCT in 3 months.",
        site="LLL",
    )
    c3_id = c3["case"]["id"]
    assert c3["case"]["duplicate_flag"] is False

    # TC-DD-03: Prior completed case > 180 days ago (210 days) -> new surveillance cycle (not duplicate)
    c4_old = _import_and_verify(
        dedup_client,
        ext_id="RPT-DD-03-OLD",
        pt_id="PT-99000",
        text="CT Chest: 5 mm RUL nodule. Recommend repeat LDCT in 3 months.",
        site="RUL",
    )
    c4_old_id = c4_old["case"]["id"]
    comp_resp = dedup_client.post(
        f"/api/v1/cases/{c4_old_id}/complete",
        json={"completion_reference": "CT-OLD-DONE"},
    )
    assert comp_resp.status_code == 200

    # Backdate completed_at and created_at by 210 days
    old_case_row = dedup_db.get(Case, comp_resp.json()["case"]["id"])
    assert old_case_row is not None
    backdated = datetime.now(timezone.utc) - timedelta(days=210)
    old_case_row.created_at = backdated
    old_case_row.completed_at = backdated
    dedup_db.commit()

    c4_new = _import_and_verify(
        dedup_client,
        ext_id="RPT-DD-03-NEW",
        pt_id="PT-99000",
        text="CT Chest: 5 mm RUL nodule. Recommend repeat LDCT in 3 months.",
        site="RUL",
    )
    assert c4_new["case"]["duplicate_flag"] is False

    # Resolve c3 distinct explicitly (testing MARK_DISTINCT path)
    mark_resp = dedup_client.post(
        f"/api/v1/cases/{c3_id}/resolve-duplicate",
        json={"resolution": "MARK_DISTINCT", "note": "Contralateral LLL lesion."},
    )
    assert mark_resp.status_code == 200
    assert mark_resp.json()["case"]["duplicate_flag"] is False


def test_batch_json_and_csv_import_with_savepoints(
    dedup_client: TestClient, dedup_db: Session
) -> None:
    # JSON batch: 2 actionable + 1 benign + 1 duplicate ext_id (skipped) + 1 PHI violation (failed)
    json_resp = dedup_client.post(
        "/api/v1/reports/import/batch",
        json={
            "synthetic_attestation": True,
            "import_batch_id": "BATCH-TEST-JSON",
            "reports": [
                {
                    "external_report_id": "RPT-B-01",
                    "patient_pseudonym": "PT-B-01",
                    "modality": "CT_CHEST",
                    "department_origin": "ED",
                    "report_language": "bilingual",
                    "report_text": "Findings: 6 mm RUL nodule; แนะนำ repeat LDCT chest 3 mo.",
                    "signed_at": "2027-02-02T09:00:00Z",
                },
                {
                    "external_report_id": "RPT-B-02",
                    "patient_pseudonym": "PT-B-02",
                    "modality": "CXR",
                    "department_origin": "OPD",
                    "report_language": "th",
                    "report_text": "พบจุดผิดปกติที่ปอดขวาบน สงสัยวัณโรคปอด แนะนำส่งเสมหะตรวจ AFB ภายใน 7 วัน",
                    "signed_at": "2027-02-02T09:30:00Z",
                },
                {
                    "external_report_id": "RPT-B-03",
                    "patient_pseudonym": "PT-B-03",
                    "modality": "CXR",
                    "department_origin": "Check-up",
                    "report_language": "en",
                    "report_text": "CXR normal. No acute infiltrate. No follow-up needed.",
                    "signed_at": "2027-02-02T10:00:00Z",
                },
                {
                    "external_report_id": "RPT-B-01",  # Duplicate ID inside batch -> skipped
                    "patient_pseudonym": "PT-B-01",
                    "modality": "CT_CHEST",
                    "department_origin": "ED",
                    "report_language": "en",
                    "report_text": "Duplicate row.",
                    "signed_at": "2027-02-02T10:30:00Z",
                },
                {
                    "external_report_id": "RPT-B-04-PHI",
                    "patient_pseudonym": "PT-B-04",
                    "modality": "CXR",
                    "department_origin": "OPD",
                    "report_language": "th",
                    "report_text": "CID 1-1004-00123-45-6 แนะนำ repeat CXR",
                    "signed_at": "2027-02-02T11:00:00Z",
                },
            ],
        },
    )
    assert json_resp.status_code == 201
    jb = json_resp.json()
    assert jb["total_rows"] == 5
    assert jb["imported_count"] == 3
    assert jb["skipped_duplicates"] == 1
    assert len(jb["failed_rows"]) == 1
    assert jb["failed_rows"][0]["row_index"] == 4
    assert len(jb["created_case_numbers"]) == 2

    # CSV batch
    csv_payload = (
        "external_report_id,patient_pseudonym,modality,department_origin,report_language,report_text,signed_at\n"
        'RPT-CSV-01,PT-CSV-01,CT_CHEST,ED,en,"CT Chest: 8 mm solid nodule in RUL. Recommend 3-month LDCT.",2027-02-03T08:00:00Z\n'
        'RPT-CSV-02,PT-CSV-02,CXR,OPD,en,"CXR normal. No follow-up needed.",2027-02-03T08:30:00Z\n'
    )
    csv_resp = dedup_client.post(
        "/api/v1/reports/import/batch",
        json={"synthetic_attestation": True, "csv_text": csv_payload},
    )
    assert csv_resp.status_code == 201
    cb = csv_resp.json()
    assert cb["total_rows"] == 2
    assert cb["imported_count"] == 2
    assert len(cb["created_case_numbers"]) == 1

    valid, count = verify_audit_chain(dedup_db)
    assert valid is True
    assert count >= 15
