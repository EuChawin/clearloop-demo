"""Pydantic response schemas for operational reporting and AI quality telemetry (View D)."""

from pydantic import BaseModel


class ModalityDeptVolumeItem(BaseModel):
    """Case volume grouped by imaging modality and originating department."""

    modality: str
    department_origin: str
    total_cases: int
    open_cases: int
    overdue_cases: int
    closed_cases: int


class RoleWorkloadItem(BaseModel):
    """Follow-up workload grouped by configurable assigned_role."""

    assigned_role: str
    open_cases: int
    overdue_cases: int
    closed_cases: int


class AiTelemetrySummary(BaseModel):
    """AI extraction, span-grounding, abstention, and human-correction telemetry."""

    total_extractions: int
    verified_exact_count: int
    span_grounding_pass_rate: float
    abstained_count: int
    abstention_rate: float
    human_verified_cases: int
    human_edited_count: int
    human_correction_rate: float
    rejected_false_positives: int


class UnresolvedReasonItem(BaseModel):
    """Count of closed/dismissed cases grouped by standardized reason code."""

    reason_code: str
    count: int


class ReportingMetricsResponse(BaseModel):
    """Aggregated operational and AI quality telemetry payload."""

    window_days: int
    total_reports: int
    total_cases: int
    pending_review: int
    abstained_review: int
    active_followup: int
    overdue: int
    completed_closed: int
    unresolved_closed: int
    dismissed_no_action: int
    median_days_to_completion: float | None = None
    by_modality_dept: list[ModalityDeptVolumeItem]
    staff_workload: list[RoleWorkloadItem]
    ai_telemetry: AiTelemetrySummary
    unresolved_breakdown: list[UnresolvedReasonItem]
