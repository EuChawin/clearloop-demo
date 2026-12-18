"""Seed 4 contrasting synthetic Harvard HSIL demonstration scenarios (idempotent)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
import sys
import time

API_ROOT = Path(__file__).resolve().parents[1]
if str(API_ROOT) not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from sqlalchemy import select

from app.api.reports import _ingest_report_row
from app.db.session import SessionLocal
from app.models.report import Report
from app.models.user import User
from app.services.audit_service import record_audit_event, record_status_history
from app.services.llm_adapter import (
    PROMPT_VERSION,
    AdapterResult,
    BaseExtractorAdapter,
    DeterministicFixtureExtractor,
    RawExtractionPayload,
)
from app.services.protocol_engine import evaluate_protocol_rule
from app.services.sla_scheduler import run_sla_overdue_sweep
from scripts.seed_dev import seed as seed_dev_users_and_rules


class _ParaphrasedAbstainStubExtractor(BaseExtractorAdapter):
    """Deterministic demo extractor producing an ungrounded paraphrase for DEMO-ABSTAIN-01."""

    def extract(self, report_text: str, modality: str, language: str) -> AdapterResult:
        _ = (report_text, modality, language)
        start = time.perf_counter()
        payload = RawExtractionPayload(
            actionable_finding_present=True,
            finding_summary="Possible subtle right basilar infiltrate; repeat imaging may be needed",
            finding_category="other_actionable",
            anatomical_site="Right lower lung zone",
            recommended_action="Repeat chest radiograph if symptoms persist",
            quoted_timeframe_text="4-6 weeks",
            parsed_interval_days=42,
            certainty="definite",
            prior_comparison="new",
            verbatim_quote="Suggest clinical correlation and follow-up imaging in 4-6 weeks.",
            timeframe_quote="4-6 weeks",
            ai_confidence=0.61,
        )
        return AdapterResult(
            payload=payload,
            raw_json=payload.model_dump(),
            parse_error=None,
            model_provider="demo",
            model_name="demo-abstain-paraphrase-stub",
            prompt_version=PROMPT_VERSION,
            latency_ms=int((time.perf_counter() - start) * 1000),
        )


def seed_demo() -> None:
    """Ensure dev users/rules exist and seed 4 synthetic DEMO-* scenarios idempotently."""
    seed_dev_users_and_rules()

    now = datetime.now(timezone.utc)
    default_extractor = DeterministicFixtureExtractor()
    abstain_extractor = _ParaphrasedAbstainStubExtractor()

    with SessionLocal() as db:
        admin = db.scalar(select(User).where(User.username == "admin", User.is_active.is_(True)))
        coord = db.scalar(
            select(User).where(User.username == "nurse_coord", User.is_active.is_(True))
        )
        if admin is None:
            raise RuntimeError("Missing seeded admin user.")
        reviewer = coord or admin

        created_reports = 0
        created_cases: list[str] = []

        # 1. DEMO-NORMAL-01: Normal CXR -> PROCESSED_NO_ACTION (0 cases)
        if db.scalar(select(Report.id).where(Report.external_report_id == "DEMO-NORMAL-01")) is None:
            _ingest_report_row(
                db,
                importer=admin,
                extractor=default_extractor,
                external_report_id="DEMO-NORMAL-01",
                patient_pseudonym="SYNTH-DEMO-101",
                modality="CXR",
                study_description="Chest PA Upright (Annual Checkup)",
                department_origin="OPD General Medicine",
                ordering_clinician_ref="SYNTH-DR-01",
                report_language="en",
                report_text=(
                    "CHEST RADIOGRAPH (PA):\n"
                    "Lungs are well expanded and clear. No focal consolidation, pulmonary nodule, "
                    "pneumothorax, or pleural effusion. Cardiothoracic ratio is within normal limits.\n"
                    "IMPRESSION: Normal chest radiograph. Routine annual wellness screening only; "
                    "no follow-up imaging required."
                ),
                signed_at=now - timedelta(hours=6),
                import_source="json_batch",
                import_batch_id="DEMO-HSIL-2027",
                auto_extract=True,
            )
            created_reports += 1

        # 2. DEMO-NODULE-01: 8mm RUL pulmonary nodule -> PENDING_VERIFICATION (View B demo)
        if db.scalar(select(Report.id).where(Report.external_report_id == "DEMO-NODULE-01")) is None:
            _, _, case_nodule = _ingest_report_row(
                db,
                importer=admin,
                extractor=default_extractor,
                external_report_id="DEMO-NODULE-01",
                patient_pseudonym="SYNTH-DEMO-102",
                modality="CT_CHEST",
                study_description="CT Chest Low-Dose Without Contrast",
                department_origin="OPD Internal Medicine",
                ordering_clinician_ref="SYNTH-DR-02",
                report_language="en",
                report_text=(
                    "CT CHEST WITHOUT CONTRAST:\n"
                    "There is an 8 mm solid pulmonary nodule in the right upper lobe (RUL). "
                    "No mediastinal lymphadenopathy or pleural effusion.\n"
                    "RECOMMENDATION: Recommend follow-up low-dose CT chest in 3 months to confirm stability."
                ),
                signed_at=now - timedelta(hours=4),
                import_source="json_batch",
                import_batch_id="DEMO-HSIL-2027",
                auto_extract=True,
            )
            created_reports += 1
            if case_nodule is not None:
                created_cases.append(f"{case_nodule.case_number} (DEMO-NODULE-01)")

        # 3. DEMO-TB-01: Thai-English presumptive TB CXR -> Verified Urgency T1 + SLA Overdue alert
        if db.scalar(select(Report.id).where(Report.external_report_id == "DEMO-TB-01")) is None:
            tb_signed_at = now - timedelta(days=10)
            tb_text = (
                "CHEST X-RAY + NHSO AI SCREENING NOTE:\n"
                "พบความผิดปกติบริเวณปอดกลีบบนขวา (RUL patchy infiltration with small cavitation) "
                "สงสัยภาวะวัณโรคปอด (Presumptive pulmonary TB).\n"
                "คำแนะนำ: ส่งตรวจเสมหะ AFB/GeneXpert และพบแพทย์คลินิกวัณโรคภายใน 7 วัน"
            )
            _, _, case_tb = _ingest_report_row(
                db,
                importer=admin,
                extractor=default_extractor,
                external_report_id="DEMO-TB-01",
                patient_pseudonym="SYNTH-DEMO-103",
                modality="CXR",
                study_description="Chest PA (NHSO AI-CXR Triage)",
                department_origin="OPD Screening / TB Unit",
                ordering_clinician_ref="SYNTH-DR-03",
                report_language="bilingual",
                report_text=tb_text,
                signed_at=tb_signed_at,
                import_source="json_batch",
                import_batch_id="DEMO-HSIL-2027",
                auto_extract=True,
            )
            created_reports += 1
            if case_tb is not None:
                quote = "สงสัยภาวะวัณโรคปอด (Presumptive pulmonary TB).\nคำแนะนำ: ส่งตรวจเสมหะ AFB/GeneXpert และพบแพทย์คลินิกวัณโรคภายใน 7 วัน"
                start = tb_text.find(quote)
                end = start + len(quote)
                rule_eval = evaluate_protocol_rule(
                    db,
                    finding_category="presumptive_tb",
                    modality="CXR",
                    interval_days=7,
                    signed_at=tb_signed_at,
                )
                prev_status = case_tb.status
                case_tb.status = "VERIFIED_PENDING_ACTION"
                case_tb.verification_outcome = "VERIFIED_AS_EXTRACTED"
                case_tb.verified_finding = "Presumptive pulmonary TB (RUL patchy infiltration)"
                case_tb.verified_category = "presumptive_tb"
                case_tb.verified_anatomical_site = "Right upper lobe (RUL)"
                case_tb.verified_recommendation = "Sputum AFB/GeneXpert and TB clinic review within 7 days"
                case_tb.verified_timeframe_text = "ภายใน 7 วัน"
                case_tb.verified_interval_days = 7
                case_tb.supporting_quote = quote
                case_tb.supporting_quote_start = start
                case_tb.supporting_quote_end = end
                case_tb.protocol_rule_id = rule_eval.matched_rule.id if rule_eval.matched_rule else None
                case_tb.priority_tier = rule_eval.priority_tier or "URGENT_T1"
                case_tb.due_date = rule_eval.calculated_due_date
                case_tb.assigned_role = rule_eval.default_assigned_role or "clinic_nurse"
                case_tb.verified_by_user_id = reviewer.id
                case_tb.verified_at = tb_signed_at + timedelta(hours=2)
                case_tb.next_required_action = "Schedule urgent TB clinic sputum & physician review"
                db.flush()
                record_status_history(
                    db,
                    case_id=case_tb.id,
                    from_status=prev_status,
                    to_status="VERIFIED_PENDING_ACTION",
                    actor_type="USER",
                    changed_by_user_id=reviewer.id,
                    note="Demo scenario verified under PRESUMPTIVE_TB_URGENT_7D",
                )
                record_audit_event(
                    db,
                    entity_type="CASE",
                    entity_id=case_tb.id,
                    action="CASE_VERIFIED",
                    actor_type="USER",
                    actor_user_id=reviewer.id,
                    actor_role=reviewer.role,
                    before_state={"status": prev_status},
                    after_state={
                        "status": case_tb.status,
                        "priority_tier": case_tb.priority_tier,
                        "due_date": str(case_tb.due_date),
                    },
                )
                created_cases.append(f"{case_tb.case_number} (DEMO-TB-01)")

        # 4. DEMO-ABSTAIN-01: Paraphrased ungrounded extraction -> ABSTAINED_MANUAL_REVIEW (span_grounding_failed)
        if db.scalar(select(Report.id).where(Report.external_report_id == "DEMO-ABSTAIN-01")) is None:
            _, ext_abstain, case_abstain = _ingest_report_row(
                db,
                importer=admin,
                extractor=abstain_extractor,
                external_report_id="DEMO-ABSTAIN-01",
                patient_pseudonym="SYNTH-DEMO-104",
                modality="CXR",
                study_description="Chest PA Upright (ED Acute Cough)",
                department_origin="Emergency Department",
                ordering_clinician_ref="SYNTH-DR-04",
                report_language="en",
                report_text=(
                    "PORTABLE CHEST RADIOGRAPH:\n"
                    "Minimal linear subsegmental atelectasis at the right lung base. "
                    "Correlate clinically with fever or hypoxia; repeat chest film in 1 month "
                    "if lower respiratory symptoms do not resolve."
                ),
                signed_at=now - timedelta(hours=2),
                import_source="json_batch",
                import_batch_id="DEMO-HSIL-2027",
                auto_extract=True,
            )
            created_reports += 1
            if ext_abstain is not None:
                ext_abstain.ai_confidence = Decimal("0.610")
            if case_abstain is not None:
                created_cases.append(f"{case_abstain.case_number} (DEMO-ABSTAIN-01)")

        # Run SLA sweep so DEMO-TB-01 transitions to OVERDUE cleanly via deterministic rule
        run_sla_overdue_sweep(db)
        db.commit()

        print(
            f"Demo seed complete. Created {created_reports} DEMO-* reports, "
            f"cases={created_cases or ['already present']}."
        )


if __name__ == "__main__":
    seed_demo()
