"""Deterministic protocol rules model for follow-up priority and due dates."""

import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.db.types import GUID


class ProtocolRule(Base):
    """Hospital-configurable deterministic follow-up rule."""

    __tablename__ = "protocol_rules"
    __table_args__ = (
        CheckConstraint(
            "min_interval_days IS NULL OR min_interval_days >= 0",
            name="chk_protocol_min_interval",
        ),
        CheckConstraint(
            "max_interval_days IS NULL OR max_interval_days >= 0",
            name="chk_protocol_max_interval",
        ),
        CheckConstraint(
            "priority_tier IN ('URGENT_T1', 'SURVEILLANCE_T2', 'ROUTINE_T3')",
            name="chk_protocol_priority_tier",
        ),
        CheckConstraint("sla_due_days >= 0", name="chk_protocol_sla_due_days"),
        CheckConstraint(
            "anchor_basis IN ('report_signed_at', 'case_verified_at')",
            name="chk_protocol_anchor_basis",
        ),
        CheckConstraint("reminder_lead_days >= 0", name="chk_protocol_reminder_lead"),
        CheckConstraint("escalation_grace_days >= 0", name="chk_protocol_escalation_grace"),
        CheckConstraint(
            "default_assigned_role IN ('radiology_staff', 'physician', 'coordinator_nurse', 'clinic_nurse', 'admin', 'reviewer')",
            name="chk_protocol_default_role",
        ),
        CheckConstraint(
            "min_interval_days IS NULL OR max_interval_days IS NULL OR min_interval_days <= max_interval_days",
            name="chk_interval_bounds",
        ),
        Index("idx_protocol_rules_lookup", "finding_category", "is_active"),
    )

    id: Mapped[uuid.UUID] = mapped_column(GUID(), primary_key=True, default=uuid.uuid4)
    rule_code: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    rule_name: Mapped[str] = mapped_column(String(160), nullable=False)
    finding_category: Mapped[str] = mapped_column(String(64), nullable=False)
    modality_filter: Mapped[str | None] = mapped_column(String(32), nullable=True)
    min_interval_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    max_interval_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    priority_tier: Mapped[str] = mapped_column(String(16), nullable=False)
    sla_due_days: Mapped[int] = mapped_column(Integer, nullable=False)
    anchor_basis: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="report_signed_at",
        server_default=text("'report_signed_at'"),
    )
    reminder_lead_days: Mapped[int] = mapped_column(
        Integer, nullable=False, default=7, server_default=text("7")
    )
    escalation_grace_days: Mapped[int] = mapped_column(
        Integer, nullable=False, default=7, server_default=text("7")
    )
    default_assigned_role: Mapped[str] = mapped_column(String(32), nullable=False)
    clinical_guideline_ref: Mapped[str] = mapped_column(String(200), nullable=False)
    version: Mapped[int] = mapped_column(
        Integer, nullable=False, default=1, server_default=text("1")
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True, server_default=text("true")
    )
    updated_by_user_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("users.id"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )
