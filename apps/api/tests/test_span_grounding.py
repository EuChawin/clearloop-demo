"""Tests for synthetic report import, verbatim span grounding, abstention gate, and audit chain."""

from collections.abc import Generator
from pathlib import Path
import uuid

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.api import health as health_api
from app.api.reports import get_extractor
from app.config import settings
from app.db import session as db_session_module
from app.db.session import create_app_engine, get_db
from app.main import app
from app.models.audit_log import AuditLog
from app.models.case import Case
from app.models.user import User
from app.services.audit_service import verify_audit_chain
from app.services.auth_service import create_access_token
from app.services.llm_adapter import (
    AdapterResult,
    BaseExtractorAdapter,
    PROMPT_VERSION,
    RawExtractionPayload,
)

API_ROOT = Path(__file__).resolve().parents[1]


class StubAdapter(BaseExtractorAdapter):
    """Test double returning a preconfigured AdapterResult."""

    def __init__(self, result: AdapterResult) -> None:
        self._result = result

    def extract(self, report_text: str, modality: str, language: str) -> AdapterResult:
        return self._result


@pytest.fixture(scope="module")
def grounding_engine(tmp_path_factory: pytest.TempPathFactory):
    db_file = tmp_path_factory.mktemp("clearloop_grounding_db") / "grounding.db"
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
    SessionMaker = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
    with SessionMaker() as db:
        db.add(
            User(
                username="admin",
                display_name="Test Admin",
                email="admin@clearloop.local",
                password_hash="!test",
                role="admin",
                is_active=True,
            )
        )
        db.commit()

    yield engine
    engine.dispose()


@pytest.fixture()
def grounding_db(grounding_engine) -> Generator[Session, None, None]:
    SessionMaker = sessionmaker(
        bind=grounding_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    session = SessionMaker()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def grounding_client(
    grounding_engine, monkeypatch: pytest.MonkeyPatch
) -> Generator[TestClient, None, None]:
    SessionMaker = sessionmaker(
        bind=grounding_engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    monkeypatch.setattr(db_session_module, "engine", grounding_engine)
    monkeypatch.setattr(db_session_module, "SessionLocal", SessionMaker)
    monkeypatch.setattr(health_api, "engine", grounding_engine)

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


def _base_payload(ext_id: str, text: str, **overrides) -> dict:
    data = {
        "external_report_id": ext_id,
        "patient_pseudonym": "PT-SYNTH-001",
        "modality": "CT_CHEST",
        "department_origin": "ED",
        "report_language": "bilingual",
        "report_text": text,
        "signed_at": "2026-12-18T10:00:00Z",
        "synthetic_attestation": True,
        "auto_extract": True,
    }
    data.update(overrides)
    return data


def test_tc_sg_01_exact_english_quote_verified(
    grounding_client: TestClient, grounding_db: Session
) -> None:
    report_text = (
        "CT Chest: 8 mm solid nodule in RUL, cannot rule out early primary neoplasm. "
        "Recommend 3-month follow-up LDCT chest."
    )
    quote = "8 mm solid nodule in RUL, cannot rule out early primary neoplasm."
    stub = StubAdapter(
        AdapterResult(
            payload=RawExtractionPayload(
                actionable_finding_present=True,
                finding_summary="8 mm solid RUL pulmonary nodule",
                finding_category="pulmonary_nodule",
                anatomical_site="RUL",
                recommended_action="3-month follow-up LDCT chest",
                quoted_timeframe_text="3-month",
                parsed_interval_days=90,
                certainty="hedged_uncertain",
                prior_comparison="not_mentioned",
                verbatim_quote=quote,
                timeframe_quote="3-month",
                ai_confidence=0.92,
            ),
            raw_json={"mock": "tc-sg-01"},
            parse_error=None,
            model_provider="stub",
            model_name="stub-v1",
            prompt_version=PROMPT_VERSION,
            latency_ms=5,
        )
    )
    app.dependency_overrides[get_extractor] = lambda: stub

    resp = grounding_client.post(
        "/api/v1/reports/import/single", json=_base_payload("RPT-SG-01", report_text)
    )
    assert resp.status_code == 201
    body = resp.json()
    ext = body["extraction"]
    assert ext["span_grounding_status"] == "VERIFIED_EXACT"
    assert ext["abstention_status"] == "ACCEPTED_FOR_REVIEW"
    start, end = ext["quote_start_char"], ext["quote_end_char"]
    assert report_text[start:end] == ext["verbatim_quote"] == quote
    assert body["initial_case"]["status"] == "PENDING_VERIFICATION"

    list_resp = grounding_client.get("/api/v1/cases?status=pending_review")
    assert list_resp.status_code == 200
    assert any(c["case_number"] == body["initial_case"]["case_number"] for c in list_resp.json())

    summary_resp = grounding_client.get("/api/v1/cases/summary")
    assert summary_resp.json()["pending_review"] >= 1


def test_tc_sg_02_paraphrased_quote_abstains(grounding_client: TestClient) -> None:
    report_text = "CT Chest: 8 mm solid nodule in RUL. Recommend 3-month follow-up LDCT."
    stub = StubAdapter(
        AdapterResult(
            payload=RawExtractionPayload(
                actionable_finding_present=True,
                finding_summary="8 mm solid RUL nodule",
                finding_category="pulmonary_nodule",
                anatomical_site="RUL",
                recommended_action="3-month follow-up LDCT",
                quoted_timeframe_text="3-month",
                parsed_interval_days=90,
                certainty="definite",
                prior_comparison="not_mentioned",
                verbatim_quote="8 mm solid RUL nodule",  # Paraphrased! Not exact substring
                ai_confidence=0.95,
            ),
            raw_json={"mock": "tc-sg-02"},
            parse_error=None,
            model_provider="stub",
            model_name="stub-v1",
            prompt_version=PROMPT_VERSION,
            latency_ms=5,
        )
    )
    app.dependency_overrides[get_extractor] = lambda: stub

    resp = grounding_client.post(
        "/api/v1/reports/import/single", json=_base_payload("RPT-SG-02", report_text)
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["extraction"]["span_grounding_status"] == "FAILED_MISMATCH"
    assert body["extraction"]["abstention_status"] == "ABSTAINED_MANUAL_REVIEW"
    assert body["extraction"]["abstention_reason"] == "span_grounding_failed"
    assert body["report"]["processing_status"] == "ABSTAINED_MANUAL_REVIEW"
    assert body["initial_case"]["status"] == "ABSTAINED_MANUAL_REVIEW"


def test_tc_sg_03_malformed_json_and_missing_quote_abstain(
    grounding_client: TestClient, grounding_db: Session
) -> None:
    report_text = "CXR: Suspicious RUL opacity, recommend CT chest."

    malformed_stub = StubAdapter(
        AdapterResult(
            payload=None,
            raw_json={"raw_text": "{not-valid-json"},
            parse_error="JSONDecodeError",
            model_provider="ollama_local",
            model_name="qwen2.5:7b-instruct",
            prompt_version=PROMPT_VERSION,
            latency_ms=12,
        )
    )
    app.dependency_overrides[get_extractor] = lambda: malformed_stub
    r1 = grounding_client.post(
        "/api/v1/reports/import/single", json=_base_payload("RPT-SG-03A", report_text)
    )
    assert r1.status_code == 201
    b1 = r1.json()
    assert b1["extraction"]["abstention_status"] == "ABSTAINED_MANUAL_REVIEW"
    assert b1["extraction"]["abstention_reason"] == "malformed_llm_output"
    assert b1["initial_case"]["status"] == "ABSTAINED_MANUAL_REVIEW"

    missing_quote_stub = StubAdapter(
        AdapterResult(
            payload=RawExtractionPayload(
                actionable_finding_present=True,
                finding_summary="RUL opacity",
                finding_category="pulmonary_nodule",
                recommended_action="CT chest",
                certainty="definite",
                prior_comparison="not_mentioned",
                verbatim_quote=None,
                ai_confidence=0.90,
            ),
            raw_json={"actionable_finding_present": True, "verbatim_quote": None},
            parse_error=None,
            model_provider="stub",
            model_name="stub-v1",
            prompt_version=PROMPT_VERSION,
            latency_ms=4,
        )
    )
    app.dependency_overrides[get_extractor] = lambda: missing_quote_stub
    r2 = grounding_client.post(
        "/api/v1/reports/import/single", json=_base_payload("RPT-SG-03B", report_text)
    )
    assert r2.status_code == 201
    b2 = r2.json()
    assert b2["extraction"]["span_grounding_status"] == "MISSING_QUOTE"
    assert b2["extraction"]["abstention_status"] == "ABSTAINED_MANUAL_REVIEW"
    assert b2["extraction"]["abstention_reason"] == "missing_quote"

    abstain_audit = grounding_db.scalar(
        select(AuditLog).where(
            AuditLog.entity_id == uuid.UUID(b2["extraction"]["id"]),
            AuditLog.action == "AI_ABSTAINED",
        )
    )
    assert abstain_audit is not None


def test_tc_sg_04_low_confidence_abstains(grounding_client: TestClient) -> None:
    report_text = "Findings: Mild linear opacity at LLL. Suggest repeat CXR in 4 weeks."
    quote = "Suggest repeat CXR in 4 weeks."
    stub = StubAdapter(
        AdapterResult(
            payload=RawExtractionPayload(
                actionable_finding_present=True,
                finding_summary="LLL linear opacity",
                finding_category="other_actionable",
                recommended_action="Repeat CXR in 4 weeks",
                quoted_timeframe_text="4 weeks",
                parsed_interval_days=28,
                certainty="hedged_uncertain",
                prior_comparison="not_mentioned",
                verbatim_quote=quote,
                ai_confidence=0.58,
            ),
            raw_json={"mock": "tc-sg-04"},
            parse_error=None,
            model_provider="stub",
            model_name="stub-v1",
            prompt_version=PROMPT_VERSION,
            latency_ms=5,
        )
    )
    app.dependency_overrides[get_extractor] = lambda: stub

    resp = grounding_client.post(
        "/api/v1/reports/import/single", json=_base_payload("RPT-SG-04", report_text)
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["extraction"]["span_grounding_status"] == "VERIFIED_EXACT"
    assert body["extraction"]["abstention_status"] == "ABSTAINED_MANUAL_REVIEW"
    assert body["extraction"]["abstention_reason"] == "low_confidence"
    assert body["initial_case"]["status"] == "ABSTAINED_MANUAL_REVIEW"


def test_bilingual_thai_english_fixture_offsets(grounding_client: TestClient) -> None:
    report_text = (
        "CT Chest: ผลตรวจพบความผิดปกติ\n"
        "Findings: 6 mm RUL nodule, cannot rule out early neoplasm; "
        "แนะนำ repeat LDCT chest 3 mo (แพทย์ ER นัดติดตาม)"
    )
    resp = grounding_client.post(
        "/api/v1/reports/import/single",
        json=_base_payload("RPT-BI-01", report_text, report_language="bilingual"),
    )
    assert resp.status_code == 201
    body = resp.json()
    ext = body["extraction"]
    assert ext["model_provider"] == "deterministic_fixture"
    assert ext["finding_category"] == "pulmonary_nodule"
    assert ext["parsed_interval_days"] == 90
    assert ext["span_grounding_status"] == "VERIFIED_EXACT"
    assert ext["abstention_status"] == "ACCEPTED_FOR_REVIEW"
    start, end = ext["quote_start_char"], ext["quote_end_char"]
    assert report_text[start:end] == ext["verbatim_quote"]
    assert body["initial_case"]["status"] == "PENDING_VERIFICATION"


def test_benign_stable_no_finding_creates_no_case(grounding_client: TestClient) -> None:
    report_text = (
        "CXR PA upright: No active pulmonary infiltrate. "
        "Calcified granuloma at LLL, stable compared to 2024 film. No follow-up needed."
    )
    resp = grounding_client.post(
        "/api/v1/reports/import/single",
        json=_base_payload("RPT-NORMAL-01", report_text, modality="CXR", report_language="en"),
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["report"]["processing_status"] == "NO_ACTIONABLE_FINDING"
    assert body["extraction"]["abstention_status"] == "NO_FINDING"
    assert body["initial_case"] is None


def test_safety_guards_and_audit_chain_integrity(
    grounding_client: TestClient, grounding_db: Session
) -> None:
    # 1. Missing synthetic attestation -> 422
    r_no_attest = grounding_client.post(
        "/api/v1/reports/import/single",
        json=_base_payload(
            "RPT-GUARD-1",
            "CXR normal.",
            synthetic_attestation=False,
        ),
    )
    assert r_no_attest.status_code == 422

    # 2. Raw 13-digit Thai citizen ID -> 422 PHI guard
    r_phi = grounding_client.post(
        "/api/v1/reports/import/single",
        json=_base_payload(
            "RPT-GUARD-2",
            "Patient ID 1-1004-00123-45-6 CXR shows RUL nodule, recommend CT.",
        ),
    )
    assert r_phi.status_code == 422

    # 3. Duplicate external_report_id -> 409
    r_dup = grounding_client.post(
        "/api/v1/reports/import/single",
        json=_base_payload("RPT-BI-01", "Duplicate ID test."),
    )
    assert r_dup.status_code == 409

    # 4. Audit chain verification across all writes so far
    valid, count = verify_audit_chain(grounding_db)
    assert valid is True
    assert count >= 10
