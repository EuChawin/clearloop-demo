"""Pydantic schemas for health, cases, protocol rules, and review actions."""

import uuid
from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class DatabaseHealth(BaseModel):
    """Database connectivity and migration status."""

    connected: bool
    dialect: str
    migration_revision: str | None = None


class HealthResponse(BaseModel):
    """Health-check payload."""

    status: str
    service: str
    version: str
    database: DatabaseHealth
    environment: str
    synthetic_dev_only: bool


class CaseSummaryItem(BaseModel):
    """Minimal case summary row for the Dashboard table."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    case_number: str
    patient_pseudonym: str
    status: str
    priority_tier: str | None = None
    due_date: date | None = None
    assigned_role: str
    next_required_action: str | None = None
    duplicate_flag: bool


class CaseSummaryCounts(BaseModel):
    """KPI card counts across the four dashboard buckets."""

    pending_review: int
    active: int
    overdue: int
    completed: int


class ProtocolRuleResponse(BaseModel):
    """Hospital-configured deterministic protocol rule."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    rule_code: str
    rule_name: str
    finding_category: str
    modality_filter: str | None = None
    min_interval_days: int | None = None
    max_interval_days: int | None = None
    priority_tier: str
    sla_due_days: int
    anchor_basis: str
    reminder_lead_days: int
    escalation_grace_days: int
    default_assigned_role: str
    clinical_guideline_ref: str
    version: int
    is_active: bool


class ProtocolPreviewRequest(BaseModel):
    """Input for previewing deterministic rule matching & due-date calculation."""

    finding_category: str = Field(min_length=1, max_length=64)
    modality: str = Field(min_length=1, max_length=32)
    interval_days: int | None = Field(default=None, ge=0, le=3650)
    signed_at: datetime


class ProtocolPreviewResponse(BaseModel):
    """Preview result from protocol_engine."""

    matched_rule: ProtocolRuleResponse | None = None
    priority_tier: str | None = None
    calculated_due_date: date | None = None
    default_assigned_role: str | None = None
    anchor_date: date | None = None
    fallback_required: bool
    reason: str


class CaseStatusHistoryItem(BaseModel):
    """Append-only case status transition entry."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    case_id: uuid.UUID
    from_status: str | None = None
    to_status: str
    actor_type: str
    reason_code: str | None = None
    note: str | None = None
    metadata_json: dict[str, Any] | None = None
    created_at: datetime


class CaseDetailData(BaseModel):
    """Full case verification and tracking fields."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    case_number: str
    report_id: uuid.UUID
    extraction_id: uuid.UUID | None = None
    patient_pseudonym: str
    status: str
    verification_outcome: str | None = None
    verified_finding: str | None = None
    verified_category: str | None = None
    verified_anatomical_site: str | None = None
    verified_recommendation: str | None = None
    verified_timeframe_text: str | None = None
    verified_interval_days: int | None = None
    supporting_quote: str | None = None
    supporting_quote_start: int | None = None
    supporting_quote_end: int | None = None
    human_edited_flag: bool
    protocol_rule_id: uuid.UUID | None = None
    priority_tier: str | None = None
    due_date: date | None = None
    due_date_overridden: bool
    due_date_override_reason: str | None = None
    assigned_role: str
    appointment_status: str
    appointment_date: date | None = None
    referral_reference: str | None = None
    completion_reference: str | None = None
    completion_evidence_note: str | None = None
    completed_at: datetime | None = None
    unresolved_reason_code: str | None = None
    unresolved_reason_note: str | None = None
    duplicate_flag: bool
    verified_at: datetime | None = None
    next_required_action: str | None = None
    created_at: datetime
    updated_at: datetime


class CaseVerifyRequest(BaseModel):
    """Human verification payload binding verbatim quote + deterministic rule."""

    verification_outcome: Literal[
        "VERIFIED_AS_EXTRACTED", "VERIFIED_WITH_EDITS", "MANUALLY_ENTERED"
    ]
    verified_finding: str = Field(min_length=1)
    verified_category: str = Field(min_length=1, max_length=64)
    verified_anatomical_site: str | None = Field(default=None, max_length=120)
    verified_recommendation: str = Field(min_length=1)
    verified_timeframe_text: str | None = Field(default=None, max_length=160)
    verified_interval_days: int | None = Field(default=None, ge=0, le=3650)
    supporting_quote: str = Field(min_length=1)
    supporting_quote_start: int = Field(ge=0)
    supporting_quote_end: int = Field(gt=0)
    assigned_role: Literal[
        "radiology_staff",
        "physician",
        "coordinator_nurse",
        "clinic_nurse",
        "admin",
        "reviewer",
    ] | None = None
    override_due_date: date | None = None
    override_reason: str | None = None


class CaseDismissRequest(BaseModel):
    """Dismissal payload marking no actionable follow-up required."""

    reason_code: Literal[
        "NOT_CLINICALLY_INDICATED",
        "ALREADY_COMPLETED_EXTERNALLY",
        "DUPLICATE_CASE",
    ]
    note: str = Field(min_length=1)


class CaseAbstainRequest(BaseModel):
    """Manual escalation / abstention payload."""

    target_role: Literal[
        "radiology_staff",
        "physician",
        "coordinator_nurse",
        "clinic_nurse",
        "admin",
        "reviewer",
    ] | None = None
    note: str = Field(min_length=1)


class CaseAssignmentRequest(BaseModel):
    """Reassign case ownership across configurable hospital roles."""

    assigned_role: Literal[
        "radiology_staff",
        "physician",
        "coordinator_nurse",
        "clinic_nurse",
        "admin",
        "reviewer",
    ]


class CaseAppointmentRequest(BaseModel):
    """Update appointment / referral scheduling status."""

    appointment_status: Literal[
        "NOT_SCHEDULED",
        "ORDER_PLACED",
        "APPOINTMENT_BOOKED",
        "REFERRAL_SENT",
        "COMPLETED",
        "CANCELLED",
    ]
    appointment_date: date | None = None
    referral_reference: str | None = Field(default=None, max_length=120)
    next_required_action: str | None = Field(default=None, max_length=200)


class CaseOverrideDueDateRequest(BaseModel):
    """Manual due-date override requiring justification (min 10 chars)."""

    new_due_date: date
    reason: str = Field(min_length=1)


class CaseCompleteRequest(BaseModel):
    """Close loop with documented completion reference."""

    completion_reference: str = Field(min_length=1, max_length=160)
    completion_evidence_note: str | None = None
    completed_at: datetime | None = None


class CaseCloseUnresolvedRequest(BaseModel):
    """Close loop with one of the 8 standardized unresolved reason codes."""

    unresolved_reason_code: Literal[
        "PATIENT_DECLINED",
        "TRANSFERRED_ELSEWHERE",
        "CLINICIAN_CANCELLED",
        "UNREACHABLE_AFTER_ATTEMPTS",
        "APPOINTMENT_RESCHEDULED",
        "ALREADY_COMPLETED_EXTERNALLY",
        "DUPLICATE_CASE",
        "NOT_CLINICALLY_INDICATED",
    ]
    unresolved_reason_note: str = Field(min_length=1)


class SlaSweepRequest(BaseModel):
    """Optional reference_date override for deterministic SLA testing/demos."""

    reference_date: date | None = None


class SlaSweepResponse(BaseModel):
    """Summary of cases transitioned to OVERDUE."""

    transitioned_to_overdue_count: int
    case_ids: list[uuid.UUID]
    case_numbers: list[str]


class DuplicateCandidateItem(BaseModel):
    """Candidate duplicate case returned for human merge/distinct review."""

    case_id: uuid.UUID
    case_number: str
    status: str
    verified_category: str | None = None
    verified_anatomical_site: str | None = None
    verified_finding: str | None = None
    due_date: date | None = None
    created_at: datetime
    similarity_score: float


class CaseDuplicatesResponse(BaseModel):
    """Current case and ranked potential duplicate candidates."""

    current_case: CaseDetailData
    candidate_matches: list[DuplicateCandidateItem]


class CaseResolveDuplicateRequest(BaseModel):
    """Human resolution for a duplicate case warning."""

    resolution: Literal["LINK_AS_DUPLICATE", "MARK_DISTINCT"]
    target_case_id: uuid.UUID | None = None
    note: str = Field(min_length=1)


class ProtocolRuleCreateRequest(BaseModel):
    """Create a hospital-configured deterministic protocol rule."""

    rule_code: str = Field(min_length=2, max_length=64)
    rule_name: str = Field(min_length=2, max_length=160)
    finding_category: str = Field(min_length=2, max_length=64)
    modality_filter: Literal[
        "CXR", "CT", "CT_CHEST", "MRI", "ULTRASOUND", "MAMMOGRAPHY", "OTHER"
    ] | None = None
    min_interval_days: int | None = Field(default=None, ge=0, le=3650)
    max_interval_days: int | None = Field(default=None, ge=0, le=3650)
    priority_tier: Literal["URGENT_T1", "SURVEILLANCE_T2", "ROUTINE_T3"]
    sla_due_days: int = Field(ge=0, le=3650)
    anchor_basis: Literal["report_signed_at", "case_verified_at"] = "report_signed_at"
    reminder_lead_days: int = Field(default=7, ge=0, le=365)
    escalation_grace_days: int = Field(default=7, ge=0, le=365)
    default_assigned_role: Literal[
        "radiology_staff",
        "physician",
        "coordinator_nurse",
        "clinic_nurse",
        "admin",
        "reviewer",
    ] = "coordinator_nurse"
    clinical_guideline_ref: str = Field(min_length=2, max_length=200)


class ProtocolRuleUpdateRequest(BaseModel):
    """Update fields or active status on a protocol rule (increments version)."""

    rule_name: str | None = Field(default=None, min_length=2, max_length=160)
    modality_filter: Literal[
        "CXR", "CT", "CT_CHEST", "MRI", "ULTRASOUND", "MAMMOGRAPHY", "OTHER"
    ] | None = None
    min_interval_days: int | None = Field(default=None, ge=0, le=3650)
    max_interval_days: int | None = Field(default=None, ge=0, le=3650)
    priority_tier: Literal["URGENT_T1", "SURVEILLANCE_T2", "ROUTINE_T3"] | None = None
    sla_due_days: int | None = Field(default=None, ge=0, le=3650)
    anchor_basis: Literal["report_signed_at", "case_verified_at"] | None = None
    reminder_lead_days: int | None = Field(default=None, ge=0, le=365)
    escalation_grace_days: int | None = Field(default=None, ge=0, le=365)
    default_assigned_role: Literal[
        "radiology_staff",
        "physician",
        "coordinator_nurse",
        "clinic_nurse",
        "admin",
        "reviewer",
    ] | None = None
    clinical_guideline_ref: str | None = Field(default=None, min_length=2, max_length=200)
    is_active: bool | None = None
