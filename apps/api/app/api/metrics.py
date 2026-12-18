"""Operational reporting and AI quality telemetry endpoint (View D)."""

from collections import defaultdict
from datetime import datetime, timedelta, timezone
import statistics

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.case import Case
from app.models.extraction import Extraction
from app.models.report import Report
from app.models.user import USER_ROLES, User
from app.schemas.metrics import (
    AiTelemetrySummary,
    ModalityDeptVolumeItem,
    ReportingMetricsResponse,
    RoleWorkloadItem,
    UnresolvedReasonItem,
)

router = APIRouter(prefix="/metrics", tags=["metrics"])

OPEN_TRACKING_STATUSES = {
    "PENDING_VERIFICATION",
    "ABSTAINED_MANUAL_REVIEW",
    "VERIFIED_PENDING_ACTION",
    "SCHEDULED",
    "OVERDUE",
}
CLOSED_STATUSES = {"COMPLETED_CLOSED", "UNRESOLVED_CLOSED", "DISMISSED_NO_ACTION"}


def _as_utc(dt: datetime) -> datetime:
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)


@router.get("/reporting", response_model=ReportingMetricsResponse)
def get_reporting_metrics(
    days: int = Query(default=90, ge=1, le=3650),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> ReportingMetricsResponse:
    """Compute operational volume, turnaround, workload, and AI telemetry metrics."""
    _ = current_user
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)

    reports = db.scalars(select(Report)).all()
    reports_in_window = [r for r in reports if _as_utc(r.created_at) >= cutoff]
    report_by_id = {r.id: r for r in reports}

    all_cases = db.scalars(select(Case)).all()
    cases_in_window = [c for c in all_cases if _as_utc(c.created_at) >= cutoff]

    all_extractions = db.scalars(select(Extraction)).all()
    extractions_in_window = [e for e in all_extractions if _as_utc(e.created_at) >= cutoff]

    status_counts: dict[str, int] = defaultdict(int)
    for c in cases_in_window:
        status_counts[c.status] += 1

    completion_days: list[float] = []
    mod_dept_stats: dict[tuple[str, str], dict[str, int]] = defaultdict(
        lambda: {"total": 0, "open": 0, "overdue": 0, "closed": 0}
    )
    role_stats: dict[str, dict[str, int]] = defaultdict(
        lambda: {"open": 0, "overdue": 0, "closed": 0}
    )
    unresolved_counts: dict[str, int] = defaultdict(int)

    for c in cases_in_window:
        rep = report_by_id.get(c.report_id)
        mod_key = (rep.modality if rep else "OTHER", rep.department_origin if rep else "Unknown")
        md_bucket = mod_dept_stats[mod_key]
        md_bucket["total"] += 1

        r_bucket = role_stats[c.assigned_role]

        if c.status == "OVERDUE":
            md_bucket["overdue"] += 1
            md_bucket["open"] += 1
            r_bucket["overdue"] += 1
            r_bucket["open"] += 1
        elif c.status in OPEN_TRACKING_STATUSES:
            md_bucket["open"] += 1
            r_bucket["open"] += 1
        elif c.status in CLOSED_STATUSES:
            md_bucket["closed"] += 1
            r_bucket["closed"] += 1

        if c.status == "COMPLETED_CLOSED" and c.completed_at is not None and rep is not None:
            delta_days = (_as_utc(c.completed_at) - _as_utc(rep.signed_at)).total_seconds() / 86400.0
            completion_days.append(round(max(0.0, delta_days), 2))

        if c.status in ("UNRESOLVED_CLOSED", "DISMISSED_NO_ACTION") and c.unresolved_reason_code:
            unresolved_counts[c.unresolved_reason_code] += 1

    median_days = (
        round(float(statistics.median(completion_days)), 2) if completion_days else None
    )

    # AI Telemetry
    total_ext = len(extractions_in_window)
    actionable_or_attempted = [
        e for e in extractions_in_window if e.span_grounding_status != "NOT_APPLICABLE"
    ]
    verified_exact_cnt = sum(
        1 for e in actionable_or_attempted if e.span_grounding_status == "VERIFIED_EXACT"
    )
    grounding_denom = len(actionable_or_attempted)
    grounding_rate = round(verified_exact_cnt / grounding_denom, 4) if grounding_denom else 0.0

    abstained_cnt = sum(
        1 for e in extractions_in_window if e.abstention_status == "ABSTAINED_MANUAL_REVIEW"
    )
    abstention_rate = round(abstained_cnt / total_ext, 4) if total_ext else 0.0

    verified_cases = [c for c in cases_in_window if c.verified_at is not None]
    human_edited_cnt = sum(1 for c in verified_cases if c.human_edited_flag)
    human_corr_rate = (
        round(human_edited_cnt / len(verified_cases), 4) if verified_cases else 0.0
    )
    rejected_fp_cnt = sum(
        1
        for c in cases_in_window
        if c.status == "DISMISSED_NO_ACTION"
        and c.unresolved_reason_code == "NOT_CLINICALLY_INDICATED"
    )

    return ReportingMetricsResponse(
        window_days=days,
        total_reports=len(reports_in_window),
        total_cases=len(cases_in_window),
        pending_review=status_counts["PENDING_VERIFICATION"],
        abstained_review=status_counts["ABSTAINED_MANUAL_REVIEW"],
        active_followup=status_counts["VERIFIED_PENDING_ACTION"] + status_counts["SCHEDULED"],
        overdue=status_counts["OVERDUE"],
        completed_closed=status_counts["COMPLETED_CLOSED"],
        unresolved_closed=status_counts["UNRESOLVED_CLOSED"],
        dismissed_no_action=status_counts["DISMISSED_NO_ACTION"],
        median_days_to_completion=median_days,
        by_modality_dept=[
            ModalityDeptVolumeItem(
                modality=mod,
                department_origin=dept,
                total_cases=vals["total"],
                open_cases=vals["open"],
                overdue_cases=vals["overdue"],
                closed_cases=vals["closed"],
            )
            for (mod, dept), vals in sorted(mod_dept_stats.items())
        ],
        staff_workload=[
            RoleWorkloadItem(
                assigned_role=role,
                open_cases=vals["open"],
                overdue_cases=vals["overdue"],
                closed_cases=vals["closed"],
            )
            for role, vals in sorted(role_stats.items())
        ],
        ai_telemetry=AiTelemetrySummary(
            total_extractions=total_ext,
            verified_exact_count=verified_exact_cnt,
            span_grounding_pass_rate=grounding_rate,
            abstained_count=abstained_cnt,
            abstention_rate=abstention_rate,
            human_verified_cases=len(verified_cases),
            human_edited_count=human_edited_cnt,
            human_correction_rate=human_corr_rate,
            rejected_false_positives=rejected_fp_cnt,
        ),
        unresolved_breakdown=[
            UnresolvedReasonItem(reason_code=code, count=cnt)
            for code, cnt in sorted(unresolved_counts.items(), key=lambda kv: (-kv[1], kv[0]))
        ],
    )
