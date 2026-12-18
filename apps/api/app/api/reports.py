"""Single and batch report import, extraction grounding pipeline, and audit log endpoints."""

import csv
from datetime import datetime
from decimal import Decimal
import io
import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import ValidationError
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.config import settings
from app.db.session import get_db
from app.models.audit_log import AuditLog
from app.models.case import Case
from app.models.extraction import Extraction
from app.models.report import Report
from app.models.user import USER_ROLES, User
from app.schemas.case import CaseSummaryItem
from app.schemas.report import (
    AuditLogEntryResponse,
    BatchRowError,
    ExtractionResponse,
    ReportBatchImportItem,
    ReportBatchImportRequest,
    ReportBatchImportResponse,
    ReportImportResponse,
    ReportResponse,
    ReportSingleImportRequest,
)
from app.services.abstention_gate import evaluate_abstention
from app.services.audit_service import record_audit_event, record_status_history
from app.services.llm_adapter import BaseExtractorAdapter, get_extractor_adapter
from app.services.preprocessor import (
    PhiDetectedError,
    check_synthetic_phi_tripwire,
    compute_sha256,
    normalize_report_text,
)
from app.services.span_grounder import ground_extraction

router = APIRouter(tags=["reports", "audit"])


def get_extractor() -> BaseExtractorAdapter:
    """FastAPI dependency returning the configured extractor adapter."""
    return get_extractor_adapter()


def _next_case_number(db: Session) -> str:
    """Generate sequential human-readable case number (CL-2027-XXXX)."""
    existing_count = db.scalar(select(func.count(Case.id))) or 0
    candidate_seq = int(existing_count) + 1
    while True:
        code = f"CL-2027-{candidate_seq:04d}"
        exists = db.scalar(select(Case.id).where(Case.case_number == code))
        if exists is None:
            return code
        candidate_seq += 1


class DuplicateExternalReportError(ValueError):
    """Raised when external_report_id already exists."""


def _ingest_report_row(
    db: Session,
    *,
    importer: User,
    extractor: BaseExtractorAdapter,
    external_report_id: str,
    patient_pseudonym: str,
    modality: str,
    study_description: str | None,
    department_origin: str,
    ordering_clinician_ref: str | None,
    report_language: str,
    report_text: str,
    signed_at: datetime,
    import_source: str,
    import_batch_id: str | None,
    auto_extract: bool,
) -> tuple[Report, Extraction | None, Case | None]:
    """Validate, persist, extract, span-ground, and audit one report row without committing."""
    ext_id = external_report_id.strip()
    existing = db.scalar(select(Report.id).where(Report.external_report_id == ext_id))
    if existing is not None:
        raise DuplicateExternalReportError(f"Report '{ext_id}' already exists.")

    normalized_text = normalize_report_text(report_text)
    if settings.synthetic_dev_only:
        phi_hits = check_synthetic_phi_tripwire(normalized_text)
        if phi_hits:
            raise PhiDetectedError(phi_hits)

    report_sha256 = compute_sha256(normalized_text)
    report = Report(
        external_report_id=ext_id,
        patient_pseudonym=patient_pseudonym.strip(),
        modality=modality,
        study_description=study_description,
        department_origin=department_origin.strip(),
        ordering_clinician_ref=ordering_clinician_ref,
        report_language=report_language,
        report_text=normalized_text,
        report_text_sha256=report_sha256,
        signed_at=signed_at,
        import_batch_id=import_batch_id,
        import_source=import_source,
        processing_status="PENDING_EXTRACTION",
        imported_by_user_id=importer.id,
    )
    db.add(report)
    db.flush()

    record_audit_event(
        db,
        entity_type="REPORT",
        entity_id=report.id,
        action="REPORT_IMPORTED",
        actor_type="USER",
        actor_user_id=importer.id,
        actor_role=importer.role,
        after_state={
            "external_report_id": report.external_report_id,
            "modality": report.modality,
            "report_text_sha256": report.report_text_sha256,
        },
    )

    extraction_model: Extraction | None = None
    case_model: Case | None = None

    if auto_extract:
        adapter_result = extractor.extract(normalized_text, modality, report_language)
        grounding = ground_extraction(normalized_text, adapter_result.payload)
        decision = evaluate_abstention(adapter_result, grounding)

        extracted = adapter_result.payload
        ai_conf = (
            Decimal(str(round(extracted.ai_confidence, 3)))
            if extracted is not None
            else None
        )

        extraction_model = Extraction(
            report_id=report.id,
            extraction_version=1,
            model_provider=adapter_result.model_provider,
            model_name=adapter_result.model_name,
            prompt_version=adapter_result.prompt_version,
            finding_summary=extracted.finding_summary if extracted else None,
            finding_category=extracted.finding_category if extracted else None,
            anatomical_site=extracted.anatomical_site if extracted else None,
            recommended_action=extracted.recommended_action if extracted else None,
            quoted_timeframe_text=extracted.quoted_timeframe_text if extracted else None,
            parsed_interval_days=extracted.parsed_interval_days if extracted else None,
            certainty=extracted.certainty if extracted else "unknown",
            prior_comparison=extracted.prior_comparison if extracted else "not_mentioned",
            verbatim_quote=grounding.verbatim_quote,
            quote_start_char=grounding.quote_start_char,
            quote_end_char=grounding.quote_end_char,
            timeframe_quote=grounding.timeframe_quote,
            timeframe_start_char=grounding.timeframe_start_char,
            timeframe_end_char=grounding.timeframe_end_char,
            span_grounding_status=grounding.status,
            ai_confidence=ai_conf,
            abstention_status=decision.abstention_status,
            abstention_reason=decision.abstention_reason,
            raw_llm_output_json=adapter_result.raw_json,
            latency_ms=adapter_result.latency_ms,
        )
        db.add(extraction_model)
        db.flush()

        report.processing_status = decision.report_processing_status

        audit_action = (
            "AI_ABSTAINED"
            if decision.abstention_status == "ABSTAINED_MANUAL_REVIEW"
            else "AI_EXTRACTION_COMPLETED"
        )
        record_audit_event(
            db,
            entity_type="EXTRACTION",
            entity_id=extraction_model.id,
            action=audit_action,
            actor_type="AI_PIPELINE",
            after_state={
                "report_id": str(report.id),
                "span_grounding_status": extraction_model.span_grounding_status,
                "abstention_status": extraction_model.abstention_status,
                "abstention_reason": extraction_model.abstention_reason,
            },
            reason=decision.abstention_reason,
        )

        if decision.case_status is not None:
            is_verified_span = grounding.status == "VERIFIED_EXACT"
            case_model = Case(
                case_number=_next_case_number(db),
                report_id=report.id,
                extraction_id=extraction_model.id,
                patient_pseudonym=report.patient_pseudonym,
                status=decision.case_status,
                supporting_quote=grounding.verbatim_quote if is_verified_span else None,
                supporting_quote_start=grounding.quote_start_char if is_verified_span else None,
                supporting_quote_end=grounding.quote_end_char if is_verified_span else None,
                assigned_role="coordinator_nurse",
                next_required_action=decision.next_required_action,
            )
            db.add(case_model)
            db.flush()

            record_status_history(
                db,
                case_id=case_model.id,
                from_status=None,
                to_status=case_model.status,
                actor_type="AI_PIPELINE",
                reason_code=decision.abstention_reason,
                note=decision.next_required_action,
            )
            record_audit_event(
                db,
                entity_type="CASE",
                entity_id=case_model.id,
                action="CASE_CREATED",
                actor_type="AI_PIPELINE",
                after_state={
                    "case_number": case_model.case_number,
                    "status": case_model.status,
                    "assigned_role": case_model.assigned_role,
                },
            )

    return report, extraction_model, case_model


@router.post(
    "/reports/import/single",
    response_model=ReportImportResponse,
    status_code=status.HTTP_201_CREATED,
)
def import_single_report(
    payload: ReportSingleImportRequest,
    db: Session = Depends(get_db),
    extractor: BaseExtractorAdapter = Depends(get_extractor),
    importer: User = Depends(
        require_roles("radiology_staff", "physician", "coordinator_nurse", "clinic_nurse", "admin")
    ),
) -> ReportImportResponse:
    """Import one synthetic/de-identified signed radiology report and run safe extraction."""
    if settings.synthetic_dev_only and not payload.synthetic_attestation:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="synthetic_attestation must be true in synthetic development mode.",
        )

    try:
        report, extraction_model, case_model = _ingest_report_row(
            db,
            importer=importer,
            extractor=extractor,
            external_report_id=payload.external_report_id,
            patient_pseudonym=payload.patient_pseudonym,
            modality=payload.modality,
            study_description=payload.study_description,
            department_origin=payload.department_origin,
            ordering_clinician_ref=payload.ordering_clinician_ref,
            report_language=payload.report_language,
            report_text=payload.report_text,
            signed_at=payload.signed_at,
            import_source="single_paste",
            import_batch_id=None,
            auto_extract=payload.auto_extract,
        )
    except DuplicateExternalReportError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except (PhiDetectedError, ValueError) as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(exc)
        ) from exc

    db.commit()
    db.refresh(report)
    if extraction_model is not None:
        db.refresh(extraction_model)
    if case_model is not None:
        db.refresh(case_model)

    return ReportImportResponse(
        report=ReportResponse.model_validate(report),
        extraction=(
            ExtractionResponse.model_validate(extraction_model)
            if extraction_model is not None
            else None
        ),
        initial_case=(
            CaseSummaryItem.model_validate(case_model) if case_model is not None else None
        ),
    )


@router.post(
    "/reports/import/batch",
    response_model=ReportBatchImportResponse,
    status_code=status.HTTP_201_CREATED,
)
def import_batch_reports(
    payload: ReportBatchImportRequest,
    db: Session = Depends(get_db),
    extractor: BaseExtractorAdapter = Depends(get_extractor),
    importer: User = Depends(
        require_roles("radiology_staff", "physician", "coordinator_nurse", "clinic_nurse", "admin")
    ),
) -> ReportBatchImportResponse:
    """Import a JSON or CSV batch of synthetic radiology reports with per-row savepoints."""
    if settings.synthetic_dev_only and not payload.synthetic_attestation:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="synthetic_attestation must be true in synthetic development mode.",
        )

    raw_rows: list[dict] = []
    import_source = "json_batch"

    if payload.reports is not None:
        raw_rows = [item.model_dump() for item in payload.reports]
    elif payload.csv_text is not None and payload.csv_text.strip():
        import_source = "csv_batch"
        reader = csv.DictReader(io.StringIO(payload.csv_text.strip()))
        raw_rows = [dict(row) for row in reader]
    else:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Provide either reports[] or non-empty csv_text.",
        )

    if not raw_rows:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Batch contains zero rows.",
        )

    batch_id = payload.import_batch_id or f"BATCH-{uuid.uuid4().hex[:8].upper()}"

    imported_count = 0
    skipped_duplicates = 0
    failed_rows: list[BatchRowError] = []
    created_case_numbers: list[str] = []

    for idx, raw_row in enumerate(raw_rows):
        raw_ext_id = (
            str(raw_row.get("external_report_id")).strip()
            if raw_row.get("external_report_id")
            else None
        )
        try:
            validated = ReportBatchImportItem.model_validate(raw_row)
            with db.begin_nested():
                _, _, case_model = _ingest_report_row(
                    db,
                    importer=importer,
                    extractor=extractor,
                    external_report_id=validated.external_report_id,
                    patient_pseudonym=validated.patient_pseudonym,
                    modality=validated.modality,
                    study_description=validated.study_description,
                    department_origin=validated.department_origin,
                    ordering_clinician_ref=validated.ordering_clinician_ref,
                    report_language=validated.report_language,
                    report_text=validated.report_text,
                    signed_at=validated.signed_at,
                    import_source=import_source,
                    import_batch_id=batch_id,
                    auto_extract=payload.auto_extract,
                )
            imported_count += 1
            if case_model is not None:
                created_case_numbers.append(case_model.case_number)
        except DuplicateExternalReportError:
            skipped_duplicates += 1
        except (ValidationError, PhiDetectedError, ValueError) as exc:
            failed_rows.append(
                BatchRowError(
                    row_index=idx,
                    external_report_id=raw_ext_id,
                    reason=str(exc),
                )
            )

    record_audit_event(
        db,
        entity_type="REPORT",
        entity_id=importer.id,
        action="REPORT_BATCH_IMPORTED",
        actor_type="USER",
        actor_user_id=importer.id,
        actor_role=importer.role,
        after_state={
            "import_batch_id": batch_id,
            "import_source": import_source,
            "total_rows": len(raw_rows),
            "imported_count": imported_count,
            "skipped_duplicates": skipped_duplicates,
            "failed_count": len(failed_rows),
            "created_case_numbers": created_case_numbers,
        },
    )

    db.commit()
    return ReportBatchImportResponse(
        import_batch_id=batch_id,
        total_rows=len(raw_rows),
        imported_count=imported_count,
        skipped_duplicates=skipped_duplicates,
        failed_rows=failed_rows,
        created_case_numbers=created_case_numbers,
    )


@router.get("/reports", response_model=list[ReportResponse])
def list_reports(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> list[ReportResponse]:
    """List imported synthetic/de-identified radiology reports newest-first."""
    _ = current_user
    rows = db.scalars(select(Report).order_by(Report.created_at.desc())).all()
    return [ReportResponse.model_validate(item) for item in rows]


@router.get("/audit-logs", response_model=list[AuditLogEntryResponse])
def list_audit_logs(
    entity_type: str | None = Query(default=None),
    entity_id: uuid.UUID | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("reviewer", "admin", "physician", "coordinator_nurse")
    ),
) -> list[AuditLogEntryResponse]:
    """List immutable hash-chained audit trail entries newest-first."""
    _ = current_user
    stmt = select(AuditLog).order_by(AuditLog.sequence_num.desc()).limit(limit)
    if entity_type:
        stmt = stmt.where(AuditLog.entity_type == entity_type.strip().upper())
    if entity_id:
        stmt = stmt.where(AuditLog.entity_id == entity_id)
    rows = db.scalars(stmt).all()
    return [AuditLogEntryResponse.model_validate(item) for item in rows]
