"""Follow-up case model with configurable ownership and closure controls."""

import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.db.types import GUID


class Case(Base):
    """Tracked follow-up case linked to a signed radiology report."""

    __tablename__ = "cases"
    __table_args__ = (
        CheckConstraint(
            "status IN ('PENDING_VERIFICATION', 'ABSTAINED_MANUAL_REVIEW', 'VERIFIED_PENDING_ACTION', 'SCHEDULED', 'OVERDUE', 'COMPLETED_CLOSED', 'UNRESOLVED_CLOSED', 'DISMISSED_NO_ACTION')",
            name="chk_cases_status",
        ),
        CheckConstraint(
            "verification_outcome IS NULL OR verification_outcome IN ('VERIFIED_AS_EXTRACTED', 'VERIFIED_WITH_EDITS', 'MANUALLY_ENTERED', 'NO_ACTIONABLE_FINDING', 'ABSTAINED_ESCALATED')",
            name="chk_cases_verification_outcome",
        ),
        CheckConstraint(
            "verified_interval_days IS NULL OR verified_interval_days >= 0",
            name="chk_cases_verified_interval",
        ),
        CheckConstraint(
            "priority_tier IS NULL OR priority_tier IN ('URGENT_T1', 'SURVEILLANCE_T2', 'ROUTINE_T3')",
            name="chk_cases_priority_tier",
        ),
        CheckConstraint(
            "assigned_role IN ('radiology_staff', 'physician', 'coordinator_nurse', 'clinic_nurse', 'admin', 'reviewer')",
            name="chk_cases_assigned_role",
        ),
        CheckConstraint(
            "appointment_status IN ('NOT_SCHEDULED', 'ORDER_PLACED', 'APPOINTMENT_BOOKED', 'REFERRAL_SENT', 'COMPLETED', 'CANCELLED')",
            name="chk_cases_appointment_status",
        ),
        CheckConstraint(
            "unresolved_reason_code IS NULL OR unresolved_reason_code IN ('PATIENT_DECLINED', 'TRANSFERRED_ELSEWHERE', 'CLINICIAN_CANCELLED', 'UNREACHABLE_AFTER_ATTEMPTS', 'APPOINTMENT_RESCHEDULED', 'ALREADY_COMPLETED_EXTERNALLY', 'DUPLICATE_CASE', 'NOT_CLINICALLY_INDICATED')",
            name="chk_cases_unresolved_reason_code",
        ),
        CheckConstraint(
            "duplicate_similarity_score IS NULL OR (duplicate_similarity_score >= 0.0 AND duplicate_similarity_score <= 1.0)",
            name="chk_cases_dup_similarity",
        ),
        CheckConstraint(
            "due_date_overridden = FALSE OR (due_date_override_reason IS NOT NULL AND LENGTH(TRIM(due_date_override_reason)) > 0)",
            name="chk_override_reason_required",
        ),
        CheckConstraint(
            "status <> 'UNRESOLVED_CLOSED' OR unresolved_reason_code IS NOT NULL",
            name="chk_unresolved_reason_required",
        ),
        CheckConstraint(
            "status <> 'COMPLETED_CLOSED' OR (completion_reference IS NOT NULL OR completion_evidence_note IS NOT NULL)",
            name="chk_completion_evidence_required",
        ),
        Index("idx_cases_worklist", "status", "priority_tier", "due_date"),
        Index("idx_cases_role_status", "assigned_role", "status"),
        Index("idx_cases_owner_status", "owner_user_id", "status"),
        Index("idx_cases_dedup_lookup", "patient_pseudonym", "verified_category", text("created_at DESC")),
        Index("idx_cases_duplicate_flag", "duplicate_flag", "status"),
    )

    id: Mapped[uuid.UUID] = mapped_column(GUID(), primary_key=True, default=uuid.uuid4)
    case_number: Mapped[str] = mapped_column(String(32), nullable=False, unique=True)
    report_id: Mapped[uuid.UUID] = mapped_column(
        GUID(), ForeignKey("reports.id"), nullable=False
    )
    extraction_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("extractions.id"), nullable=True
    )
    patient_pseudonym: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(40), nullable=False)
    verification_outcome: Mapped[str | None] = mapped_column(String(32), nullable=True)
    verified_finding: Mapped[str | None] = mapped_column(Text, nullable=True)
    verified_category: Mapped[str | None] = mapped_column(String(64), nullable=True)
    verified_anatomical_site: Mapped[str | None] = mapped_column(String(120), nullable=True)
    verified_recommendation: Mapped[str | None] = mapped_column(Text, nullable=True)
    verified_timeframe_text: Mapped[str | None] = mapped_column(String(160), nullable=True)
    verified_interval_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    supporting_quote: Mapped[str | None] = mapped_column(Text, nullable=True)
    supporting_quote_start: Mapped[int | None] = mapped_column(Integer, nullable=True)
    supporting_quote_end: Mapped[int | None] = mapped_column(Integer, nullable=True)
    human_edited_flag: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default=text("false")
    )
    protocol_rule_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("protocol_rules.id"), nullable=True
    )
    priority_tier: Mapped[str | None] = mapped_column(String(16), nullable=True)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    due_date_overridden: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default=text("false")
    )
    due_date_override_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    assigned_role: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="coordinator_nurse",
        server_default=text("'coordinator_nurse'"),
    )
    owner_user_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("users.id"), nullable=True
    )
    appointment_status: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="NOT_SCHEDULED",
        server_default=text("'NOT_SCHEDULED'"),
    )
    appointment_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    referral_reference: Mapped[str | None] = mapped_column(String(120), nullable=True)
    completion_reference: Mapped[str | None] = mapped_column(String(160), nullable=True)
    completion_evidence_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    unresolved_reason_code: Mapped[str | None] = mapped_column(String(48), nullable=True)
    unresolved_reason_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    duplicate_flag: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default=text("false")
    )
    duplicate_of_case_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("cases.id"), nullable=True
    )
    duplicate_similarity_score: Mapped[Decimal | None] = mapped_column(Numeric(4, 3), nullable=True)
    verified_by_user_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("users.id"), nullable=True
    )
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    next_required_action: Mapped[str | None] = mapped_column(String(200), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )
