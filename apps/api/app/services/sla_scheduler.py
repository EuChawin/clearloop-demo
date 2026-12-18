"""Deterministic SLA overdue sweep service."""

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.case import Case
from app.services.audit_service import record_audit_event, record_status_history

ELIGIBLE_SLA_STATUSES = ("VERIFIED_PENDING_ACTION", "SCHEDULED")


def run_sla_overdue_sweep(
    db: Session,
    *,
    reference_date: date | None = None,
) -> list[Case]:
    """Deterministically transition active cases past due_date to OVERDUE."""
    ref = reference_date or date.today()

    candidates = db.scalars(
        select(Case)
        .where(
            Case.status.in_(ELIGIBLE_SLA_STATUSES),
            Case.due_date.is_not(None),
            Case.due_date < ref,
        )
        .order_by(Case.due_date.asc(), Case.created_at.asc())
    ).all()

    for case in candidates:
        prev_status = case.status
        before_state = {"status": prev_status, "due_date": str(case.due_date)}
        case.status = "OVERDUE"
        case.next_required_action = "Overdue SLA — escalate follow-up"
        db.flush()

        record_status_history(
            db,
            case_id=case.id,
            from_status=prev_status,
            to_status="OVERDUE",
            actor_type="SYSTEM_RULE_ENGINE",
            note=f"Automated SLA overdue sweep (reference_date={ref.isoformat()})",
            metadata={"reference_date": ref.isoformat(), "due_date": str(case.due_date)},
        )
        record_audit_event(
            db,
            entity_type="CASE",
            entity_id=case.id,
            action="SLA_OVERDUE_ESCALATED",
            actor_type="SYSTEM_RULE_ENGINE",
            before_state=before_state,
            after_state={"status": "OVERDUE", "due_date": str(case.due_date)},
            reason=f"Past due date {case.due_date} as of {ref.isoformat()}",
        )

    db.commit()
    for case in candidates:
        db.refresh(case)
    return candidates
