"""Immutable signed radiology report model (Use Case A)."""

import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String, Text, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.db.types import GUID


class Report(Base):
    """Signed synthetic or de-identified radiology report."""

    __tablename__ = "reports"
    __table_args__ = (
        CheckConstraint(
            "modality IN ('CXR', 'CT', 'CT_CHEST', 'MRI', 'ULTRASOUND', 'MAMMOGRAPHY', 'OTHER')",
            name="chk_reports_modality",
        ),
        CheckConstraint(
            "report_language IN ('en', 'th', 'bilingual')",
            name="chk_reports_language",
        ),
        CheckConstraint(
            "import_source IN ('single_paste', 'csv_batch', 'json_batch')",
            name="chk_reports_import_source",
        ),
        CheckConstraint(
            "processing_status IN ('PENDING_EXTRACTION', 'EXTRACTED', 'ABSTAINED_MANUAL_REVIEW', 'NO_ACTIONABLE_FINDING', 'EXTRACTION_FAILED')",
            name="chk_reports_processing_status",
        ),
        Index("idx_reports_patient_signed", "patient_pseudonym", text("signed_at DESC")),
        Index("idx_reports_status_created", "processing_status", text("created_at DESC")),
        Index("idx_reports_sha256", "report_text_sha256"),
    )

    id: Mapped[uuid.UUID] = mapped_column(GUID(), primary_key=True, default=uuid.uuid4)
    external_report_id: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    patient_pseudonym: Mapped[str] = mapped_column(String(64), nullable=False)
    modality: Mapped[str] = mapped_column(String(32), nullable=False)
    study_description: Mapped[str | None] = mapped_column(String(200), nullable=True)
    department_origin: Mapped[str] = mapped_column(String(64), nullable=False)
    ordering_clinician_ref: Mapped[str | None] = mapped_column(String(120), nullable=True)
    report_language: Mapped[str] = mapped_column(
        String(16), nullable=False, default="bilingual", server_default=text("'bilingual'")
    )
    report_text: Mapped[str] = mapped_column(Text, nullable=False)
    report_text_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    signed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    import_batch_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    import_source: Mapped[str] = mapped_column(String(32), nullable=False)
    processing_status: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="PENDING_EXTRACTION",
        server_default=text("'PENDING_EXTRACTION'"),
    )
    imported_by_user_id: Mapped[uuid.UUID] = mapped_column(
        GUID(), ForeignKey("users.id"), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
