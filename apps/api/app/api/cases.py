"""Cases listing, detail, review, tracking, closure, and duplicate resolution endpoints."""

from datetime import date, datetime, timezone
import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.audit_log import AuditLog
from app.models.case import Case
from app.models.case_status_history import CaseStatusHistory
from app.models.extraction import Extraction
from app.models.protocol_rule import ProtocolRule
from app.models.report import Report
from app.models.user import USER_ROLES, User
from app.schemas.case import (
    CaseAbstainRequest,
    CaseAppointmentRequest,
    CaseAssignmentRequest,
    CaseCloseUnresolvedRequest,
    CaseCompleteRequest,
    CaseDetailData,
    CaseDismissRequest,
    CaseDuplicatesResponse,
    CaseOverrideDueDateRequest,
    CaseResolveDuplicateRequest,
    CaseStatusHistoryItem,
    CaseSummaryCounts,
    CaseSummaryItem,
    CaseVerifyRequest,
    DuplicateCandidateItem,
    ProtocolRuleResponse,
)
from app.schemas.report import (
    AuditLogEntryResponse,
    CaseDetailResponse,
    ExtractionResponse,
    ReportResponse,
)
from app.services.audit_service import record_audit_event, record_status_history
from app.services.deduplicator import find_duplicate_candidates, flag_duplicates_for_case
from app.services.protocol_engine import evaluate_protocol_rule

router = APIRouter(prefix="/cases", tags=["cases"])

STATUS_BUCKETS: dict[str, tuple[str, ...]] = {
    "pending_review": ("PENDING_VERIFICATION", "ABSTAINED_MANUAL_REVIEW"),
    "active": ("VERIFIED_PENDING_ACTION", "SCHEDULED"),
    "overdue": ("OVERDUE",),
    "completed": ("COMPLETED_CLOSED", "UNRESOLVED_CLOSED", "DISMISSED_NO_ACTION"),
}

TERMINAL_CASE_STATUSES = ("COMPLETED_CLOSED", "UNRESOLVED_CLOSED", "DISMISSED_NO_ACTION")

TRACKING_CLOSURE_ROLES = ("coordinator_nurse", "clinic_nurse", "physician", "admin")


def _get_open_case(db: Session, case_id: uuid.UUID) -> Case:
    """Fetch a case and verify it has not already reached a terminal closed status."""
    case = db.get(Case, case_id)
    if case is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case not found.")
    if case.status in TERMINAL_CASE_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Case is already closed ({case.status}).",
        )
    return case


def _build_case_detail(db: Session, case: Case) -> CaseDetailResponse:
    report = db.get(Report, case.report_id)
    if report is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Linked report missing.")

    extraction = db.get(Extraction, case.extraction_id) if case.extraction_id else None
    rule = db.get(ProtocolRule, case.protocol_rule_id) if case.protocol_rule_id else None

    history = db.scalars(
        select(CaseStatusHistory)
        .where(CaseStatusHistory.case_id == case.id)
        .order_by(CaseStatusHistory.created_at.asc())
    ).all()

    audit_rows = db.scalars(
        select(AuditLog)
        .where(AuditLog.entity_type == "CASE", AuditLog.entity_id == case.id)
        .order_by(AuditLog.sequence_num.asc())
    ).all()

    return CaseDetailResponse(
        case=CaseDetailData.model_validate(case),
        report=ReportResponse.model_validate(report),
        extraction=ExtractionResponse.model_validate(extraction) if extraction else None,
        protocol_rule=ProtocolRuleResponse.model_validate(rule) if rule else None,
        status_history=[CaseStatusHistoryItem.model_validate(h) for h in history],
        audit_logs=[AuditLogEntryResponse.model_validate(a) for a in audit_rows],
    )


@router.get("/summary", response_model=CaseSummaryCounts)
def get_cases_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> CaseSummaryCounts:
    """Return counts grouped into the four dashboard worklist buckets."""
    _ = current_user
    rows = db.execute(select(Case.status, func.count(Case.id)).group_by(Case.status)).all()
    counts_by_status = {st: int(count) for st, count in rows}

    return CaseSummaryCounts(
        pending_review=sum(counts_by_status.get(s, 0) for s in STATUS_BUCKETS["pending_review"]),
        active=sum(counts_by_status.get(s, 0) for s in STATUS_BUCKETS["active"]),
        overdue=sum(counts_by_status.get(s, 0) for s in STATUS_BUCKETS["overdue"]),
        completed=sum(counts_by_status.get(s, 0) for s in STATUS_BUCKETS["completed"]),
    )


@router.get("", response_model=list[CaseSummaryItem])
def list_cases(
    status_filter: str | None = Query(
        default=None,
        alias="status",
        description="Filter by dashboard bucket (pending_review, active, overdue, completed) or exact case status.",
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> list[CaseSummaryItem]:
    """List minimal case summaries for the Dashboard worklist table."""
    _ = current_user
    stmt = select(Case).order_by(Case.due_date.asc().nulls_last(), Case.created_at.desc())

    if status_filter:
        normalized = status_filter.strip()
        lower = normalized.lower()
        if lower in STATUS_BUCKETS:
            stmt = stmt.where(Case.status.in_(STATUS_BUCKETS[lower]))
        else:
            stmt = stmt.where(Case.status == normalized.upper())

    cases = db.scalars(stmt).all()
    return [CaseSummaryItem.model_validate(item) for item in cases]


@router.get("/{case_id}", response_model=CaseDetailResponse)
def get_case_detail(
    case_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> CaseDetailResponse:
    """Return full case details with original report, extraction, matched rule, and audit logs."""
    _ = current_user
    case = db.get(Case, case_id)
    if case is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case not found.")
    return _build_case_detail(db, case)


@router.post("/{case_id}/verify", response_model=CaseDetailResponse)
def verify_case(
    case_id: uuid.UUID,
    payload: CaseVerifyRequest,
    db: Session = Depends(get_db),
    reviewer: User = Depends(require_roles(*USER_ROLES)),
) -> CaseDetailResponse:
    """Human verification gate locking verbatim span, deterministic rule, and duplicate check."""
    case = _get_open_case(db, case_id)

    report = db.get(Report, case.report_id)
    if report is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Linked report missing.")

    start = payload.supporting_quote_start
    end = payload.supporting_quote_end
    if start < 0 or end > len(report.report_text) or start >= end:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Supporting quote character offsets are out of bounds.",
        )
    if report.report_text[start:end] != payload.supporting_quote:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Supporting quote does not match report_text[start:end] verbatim.",
        )

    override_reason = payload.override_reason.strip() if payload.override_reason else None
    if payload.override_due_date is not None and not override_reason:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="override_reason is required when overriding the deterministic due date.",
        )

    now = datetime.now(timezone.utc)
    rule_eval = evaluate_protocol_rule(
        db,
        finding_category=payload.verified_category,
        modality=report.modality,
        interval_days=payload.verified_interval_days,
        signed_at=report.signed_at,
        verified_at=now,
    )

    if rule_eval.fallback_required and payload.override_due_date is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=(
                f"{rule_eval.reason} Provide override_due_date and override_reason to proceed."
            ),
        )

    extraction = db.get(Extraction, case.extraction_id) if case.extraction_id else None
    edited = payload.verification_outcome in ("VERIFIED_WITH_EDITS", "MANUALLY_ENTERED")
    if extraction is not None and not edited:
        edited = any(
            [
                payload.verified_finding != (extraction.finding_summary or ""),
                payload.verified_category != (extraction.finding_category or ""),
                (payload.verified_anatomical_site or None) != extraction.anatomical_site,
                payload.verified_recommendation != (extraction.recommended_action or ""),
                (payload.verified_timeframe_text or None) != extraction.quoted_timeframe_text,
                payload.verified_interval_days != extraction.parsed_interval_days,
                payload.supporting_quote != (extraction.verbatim_quote or ""),
            ]
        )

    previous_status = case.status
    before_state = {
        "status": case.status,
        "verified_category": case.verified_category,
        "verified_interval_days": case.verified_interval_days,
        "due_date": str(case.due_date) if case.due_date else None,
        "assigned_role": case.assigned_role,
    }

    final_due_date = payload.override_due_date or rule_eval.calculated_due_date
    final_priority = rule_eval.priority_tier or "SURVEILLANCE_T2"
    final_role = payload.assigned_role or rule_eval.default_assigned_role or case.assigned_role

    case.status = "VERIFIED_PENDING_ACTION"
    case.verification_outcome = (
        "VERIFIED_WITH_EDITS"
        if edited and payload.verification_outcome == "VERIFIED_AS_EXTRACTED"
        else payload.verification_outcome
    )
    case.verified_finding = payload.verified_finding
    case.verified_category = payload.verified_category
    case.verified_anatomical_site = payload.verified_anatomical_site
    case.verified_recommendation = payload.verified_recommendation
    case.verified_timeframe_text = payload.verified_timeframe_text
    case.verified_interval_days = payload.verified_interval_days
    case.supporting_quote = payload.supporting_quote
    case.supporting_quote_start = start
    case.supporting_quote_end = end
    case.human_edited_flag = edited
    case.protocol_rule_id = rule_eval.matched_rule.id if rule_eval.matched_rule else None
    case.priority_tier = final_priority
    case.due_date = final_due_date
    case.due_date_overridden = payload.override_due_date is not None
    case.due_date_override_reason = override_reason if payload.override_due_date is not None else None
    case.assigned_role = final_role
    case.verified_by_user_id = reviewer.id
    case.verified_at = now
    case.next_required_action = "Schedule recommended follow-up"

    flag_duplicates_for_case(db, case)
    db.flush()

    record_status_history(
        db,
        case_id=case.id,
        from_status=previous_status,
        to_status=case.status,
        actor_type="USER",
        changed_by_user_id=reviewer.id,
        note=rule_eval.reason,
        metadata={
            "rule_code": rule_eval.matched_rule.rule_code if rule_eval.matched_rule else None,
            "due_date_overridden": case.due_date_overridden,
            "duplicate_flag": case.duplicate_flag,
        },
    )
    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="CASE_VERIFIED",
        actor_type="USER",
        actor_user_id=reviewer.id,
        actor_role=reviewer.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "verification_outcome": case.verification_outcome,
            "verified_category": case.verified_category,
            "verified_interval_days": case.verified_interval_days,
            "priority_tier": case.priority_tier,
            "due_date": str(case.due_date) if case.due_date else None,
            "assigned_role": case.assigned_role,
            "human_edited_flag": case.human_edited_flag,
            "duplicate_flag": case.duplicate_flag,
        },
        reason=override_reason or rule_eval.reason,
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.post("/{case_id}/dismiss", response_model=CaseDetailResponse)
def dismiss_case(
    case_id: uuid.UUID,
    payload: CaseDismissRequest,
    db: Session = Depends(get_db),
    reviewer: User = Depends(require_roles(*USER_ROLES)),
) -> CaseDetailResponse:
    """Dismiss a pending case as requiring no follow-up action."""
    case = _get_open_case(db, case_id)
    now = datetime.now(timezone.utc)
    previous_status = case.status
    before_state = {"status": previous_status}

    case.status = "DISMISSED_NO_ACTION"
    case.verification_outcome = "NO_ACTIONABLE_FINDING"
    case.unresolved_reason_code = payload.reason_code
    case.unresolved_reason_note = payload.note.strip()
    case.verified_by_user_id = reviewer.id
    case.verified_at = now
    case.next_required_action = None
    db.flush()

    record_status_history(
        db,
        case_id=case.id,
        from_status=previous_status,
        to_status=case.status,
        actor_type="USER",
        changed_by_user_id=reviewer.id,
        reason_code=payload.reason_code,
        note=payload.note.strip(),
    )
    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="CASE_DISMISSED",
        actor_type="USER",
        actor_user_id=reviewer.id,
        actor_role=reviewer.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "reason_code": payload.reason_code,
        },
        reason=payload.note.strip(),
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.post("/{case_id}/abstain", response_model=CaseDetailResponse)
def abstain_case(
    case_id: uuid.UUID,
    payload: CaseAbstainRequest,
    db: Session = Depends(get_db),
    reviewer: User = Depends(require_roles(*USER_ROLES)),
) -> CaseDetailResponse:
    """Escalate or hold a case in ABSTAINED_MANUAL_REVIEW for clinical clarification."""
    case = _get_open_case(db, case_id)
    previous_status = case.status
    before_state = {"status": previous_status, "assigned_role": case.assigned_role}

    case.status = "ABSTAINED_MANUAL_REVIEW"
    case.verification_outcome = "ABSTAINED_ESCALATED"
    if payload.target_role is not None:
        case.assigned_role = payload.target_role
    case.next_required_action = f"Manual review escalated: {payload.note.strip()[:140]}"
    db.flush()

    record_status_history(
        db,
        case_id=case.id,
        from_status=previous_status,
        to_status=case.status,
        actor_type="USER",
        changed_by_user_id=reviewer.id,
        note=payload.note.strip(),
    )
    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="CASE_ABSTAINED_ESCALATED",
        actor_type="USER",
        actor_user_id=reviewer.id,
        actor_role=reviewer.role,
        before_state=before_state,
        after_state={"status": case.status, "assigned_role": case.assigned_role},
        reason=payload.note.strip(),
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.patch("/{case_id}/assignment", response_model=CaseDetailResponse)
def update_case_assignment(
    case_id: uuid.UUID,
    payload: CaseAssignmentRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(require_roles(*TRACKING_CLOSURE_ROLES)),
) -> CaseDetailResponse:
    """Reassign case ownership across configurable operational roles."""
    case = _get_open_case(db, case_id)
    before_state = {"assigned_role": case.assigned_role}

    case.assigned_role = payload.assigned_role
    db.flush()

    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="OWNER_REASSIGNED",
        actor_type="USER",
        actor_user_id=actor.id,
        actor_role=actor.role,
        before_state=before_state,
        after_state={"assigned_role": case.assigned_role},
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.patch("/{case_id}/appointment", response_model=CaseDetailResponse)
def update_case_appointment(
    case_id: uuid.UUID,
    payload: CaseAppointmentRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(require_roles(*TRACKING_CLOSURE_ROLES)),
) -> CaseDetailResponse:
    """Update scheduling/referral status and transition VERIFIED_PENDING_ACTION -> SCHEDULED."""
    case = _get_open_case(db, case_id)
    previous_status = case.status
    before_state = {
        "status": previous_status,
        "appointment_status": case.appointment_status,
        "appointment_date": str(case.appointment_date) if case.appointment_date else None,
        "referral_reference": case.referral_reference,
    }

    case.appointment_status = payload.appointment_status
    case.appointment_date = payload.appointment_date
    if payload.referral_reference is not None:
        case.referral_reference = payload.referral_reference.strip() or None
    if payload.next_required_action is not None:
        case.next_required_action = payload.next_required_action.strip() or None

    if previous_status == "VERIFIED_PENDING_ACTION" and payload.appointment_status in (
        "ORDER_PLACED",
        "APPOINTMENT_BOOKED",
        "REFERRAL_SENT",
    ):
        case.status = "SCHEDULED"
        if payload.next_required_action is None:
            case.next_required_action = "Confirm follow-up investigation completion"
    db.flush()

    if case.status != previous_status:
        record_status_history(
            db,
            case_id=case.id,
            from_status=previous_status,
            to_status=case.status,
            actor_type="USER",
            changed_by_user_id=actor.id,
            note=f"Appointment updated to {payload.appointment_status}",
        )

    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="APPOINTMENT_UPDATED",
        actor_type="USER",
        actor_user_id=actor.id,
        actor_role=actor.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "appointment_status": case.appointment_status,
            "appointment_date": str(case.appointment_date) if case.appointment_date else None,
            "referral_reference": case.referral_reference,
        },
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.post("/{case_id}/override-due-date", response_model=CaseDetailResponse)
def override_case_due_date(
    case_id: uuid.UUID,
    payload: CaseOverrideDueDateRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(require_roles(*TRACKING_CLOSURE_ROLES)),
) -> CaseDetailResponse:
    """Manually override case due_date with mandatory clinical/operational justification."""
    reason = payload.reason.strip()
    if len(reason) < 10:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Override reason must be at least 10 characters.",
        )

    case = _get_open_case(db, case_id)
    previous_status = case.status
    before_state = {
        "status": previous_status,
        "due_date": str(case.due_date) if case.due_date else None,
        "due_date_overridden": case.due_date_overridden,
    }

    case.due_date = payload.new_due_date
    case.due_date_overridden = True
    case.due_date_override_reason = reason
    if previous_status == "OVERDUE" and payload.new_due_date >= date.today():
        case.status = "VERIFIED_PENDING_ACTION"
        case.next_required_action = "Schedule recommended follow-up"
    db.flush()

    if case.status != previous_status:
        record_status_history(
            db,
            case_id=case.id,
            from_status=previous_status,
            to_status=case.status,
            actor_type="USER",
            changed_by_user_id=actor.id,
            note=f"Due date extended to {payload.new_due_date.isoformat()}",
        )

    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="DUE_DATE_OVERRIDDEN",
        actor_type="USER",
        actor_user_id=actor.id,
        actor_role=actor.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "due_date": str(case.due_date),
            "due_date_overridden": True,
        },
        reason=reason,
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.post("/{case_id}/complete", response_model=CaseDetailResponse)
def complete_case(
    case_id: uuid.UUID,
    payload: CaseCompleteRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(require_roles(*TRACKING_CLOSURE_ROLES)),
) -> CaseDetailResponse:
    """Record follow-up investigation completion and close the loop."""
    completion_ref = payload.completion_reference.strip()
    if not completion_ref:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="completion_reference cannot be empty.",
        )

    case = _get_open_case(db, case_id)
    previous_status = case.status
    completed_at = payload.completed_at or datetime.now(timezone.utc)
    note = payload.completion_evidence_note.strip() if payload.completion_evidence_note else None
    before_state = {"status": previous_status, "appointment_status": case.appointment_status}

    case.status = "COMPLETED_CLOSED"
    case.appointment_status = "COMPLETED"
    case.completion_reference = completion_ref
    case.completion_evidence_note = note
    case.completed_at = completed_at
    case.next_required_action = None
    db.flush()

    record_status_history(
        db,
        case_id=case.id,
        from_status=previous_status,
        to_status="COMPLETED_CLOSED",
        actor_type="USER",
        changed_by_user_id=actor.id,
        note=note or f"Completed: {completion_ref}",
    )
    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="CASE_COMPLETED",
        actor_type="USER",
        actor_user_id=actor.id,
        actor_role=actor.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "completion_reference": case.completion_reference,
            "completed_at": completed_at.isoformat(),
        },
        reason=note,
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.post("/{case_id}/close-unresolved", response_model=CaseDetailResponse)
def close_case_unresolved(
    case_id: uuid.UUID,
    payload: CaseCloseUnresolvedRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(require_roles(*TRACKING_CLOSURE_ROLES)),
) -> CaseDetailResponse:
    """Close an unresolved case with one of the 8 standardized Phase 6 reason codes."""
    note = payload.unresolved_reason_note.strip()
    if not note:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="unresolved_reason_note cannot be empty.",
        )

    case = _get_open_case(db, case_id)
    previous_status = case.status
    before_state = {"status": previous_status}

    case.status = "UNRESOLVED_CLOSED"
    case.unresolved_reason_code = payload.unresolved_reason_code
    case.unresolved_reason_note = note
    case.next_required_action = None
    db.flush()

    record_status_history(
        db,
        case_id=case.id,
        from_status=previous_status,
        to_status="UNRESOLVED_CLOSED",
        actor_type="USER",
        changed_by_user_id=actor.id,
        reason_code=payload.unresolved_reason_code,
        note=note,
    )
    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="CASE_UNRESOLVED_CLOSED",
        actor_type="USER",
        actor_user_id=actor.id,
        actor_role=actor.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "unresolved_reason_code": case.unresolved_reason_code,
        },
        reason=note,
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)


@router.get("/{case_id}/duplicates", response_model=CaseDuplicatesResponse)
def get_case_duplicates(
    case_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> CaseDuplicatesResponse:
    """Return candidate duplicate cases within the 180-day lookback window."""
    _ = current_user
    case = db.get(Case, case_id)
    if case is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case not found.")

    matches = find_duplicate_candidates(db, case)
    return CaseDuplicatesResponse(
        current_case=CaseDetailData.model_validate(case),
        candidate_matches=[
            DuplicateCandidateItem(
                case_id=m.case.id,
                case_number=m.case.case_number,
                status=m.case.status,
                verified_category=m.case.verified_category,
                verified_anatomical_site=m.case.verified_anatomical_site,
                verified_finding=m.case.verified_finding,
                due_date=m.case.due_date,
                created_at=m.case.created_at,
                similarity_score=m.similarity_score,
            )
            for m in matches
        ],
    )


@router.post("/{case_id}/resolve-duplicate", response_model=CaseDetailResponse)
def resolve_case_duplicate(
    case_id: uuid.UUID,
    payload: CaseResolveDuplicateRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(require_roles(*TRACKING_CLOSURE_ROLES)),
) -> CaseDetailResponse:
    """Resolve a flagged duplicate via human LINK_AS_DUPLICATE or MARK_DISTINCT decision."""
    note = payload.note.strip()
    if not note:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Resolution note is required.",
        )

    case = _get_open_case(db, case_id)
    previous_status = case.status
    before_state = {
        "status": previous_status,
        "duplicate_flag": case.duplicate_flag,
        "duplicate_of_case_id": str(case.duplicate_of_case_id) if case.duplicate_of_case_id else None,
    }

    if payload.resolution == "LINK_AS_DUPLICATE":
        target_id = payload.target_case_id or case.duplicate_of_case_id
        if target_id is None or target_id == case.id or db.get(Case, target_id) is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Valid target_case_id is required to link as duplicate.",
            )
        case.duplicate_of_case_id = target_id
        case.duplicate_flag = False
        case.status = "DISMISSED_NO_ACTION"
        case.unresolved_reason_code = "DUPLICATE_CASE"
        case.unresolved_reason_note = note
        case.next_required_action = None
        db.flush()

        record_status_history(
            db,
            case_id=case.id,
            from_status=previous_status,
            to_status="DISMISSED_NO_ACTION",
            actor_type="USER",
            changed_by_user_id=actor.id,
            reason_code="DUPLICATE_CASE",
            note=note,
            metadata={"linked_target_case_id": str(target_id)},
        )
    else:
        case.duplicate_flag = False
        case.duplicate_of_case_id = None
        case.duplicate_similarity_score = None
        db.flush()

    record_audit_event(
        db,
        entity_type="CASE",
        entity_id=case.id,
        action="DUPLICATE_RESOLVED",
        actor_type="USER",
        actor_user_id=actor.id,
        actor_role=actor.role,
        before_state=before_state,
        after_state={
            "status": case.status,
            "resolution": payload.resolution,
            "duplicate_flag": case.duplicate_flag,
            "duplicate_of_case_id": (
                str(case.duplicate_of_case_id) if case.duplicate_of_case_id else None
            ),
        },
        reason=note,
    )

    db.commit()
    db.refresh(case)
    return _build_case_detail(db, case)
