"""AI extraction output and mandatory verbatim quote span grounding model."""

import uuid
from datetime import datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import (
    CheckConstraint,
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
from app.db.types import GUID, JSONType


class Extraction(Base):
    """Structured AI extraction candidate tied to verbatim source offsets."""

    __tablename__ = "extractions"
    __table_args__ = (
        CheckConstraint(
            "parsed_interval_days IS NULL OR parsed_interval_days >= 0",
            name="chk_extractions_interval_nonneg",
        ),
        CheckConstraint(
            "certainty IN ('definite', 'hedged_uncertain', 'negated', 'unknown')",
            name="chk_extractions_certainty",
        ),
        CheckConstraint(
            "prior_comparison IN ('new', 'worsening', 'stable', 'resolved', 'not_mentioned')",
            name="chk_extractions_prior_comparison",
        ),
        CheckConstraint(
            "span_grounding_status IN ('VERIFIED_EXACT', 'FAILED_MISMATCH', 'MISSING_QUOTE', 'NOT_APPLICABLE')",
            name="chk_extractions_grounding_status",
        ),
        CheckConstraint(
            "ai_confidence IS NULL OR (ai_confidence >= 0.0 AND ai_confidence <= 1.0)",
            name="chk_extractions_confidence_bounds",
        ),
        CheckConstraint(
            "abstention_status IN ('ACCEPTED_FOR_REVIEW', 'ABSTAINED_MANUAL_REVIEW', 'NO_FINDING')",
            name="chk_extractions_abstention_status",
        ),
        CheckConstraint(
            "span_grounding_status <> 'VERIFIED_EXACT' OR ("
            "verbatim_quote IS NOT NULL "
            "AND quote_start_char IS NOT NULL "
            "AND quote_end_char IS NOT NULL "
            "AND quote_start_char >= 0 "
            "AND quote_end_char > quote_start_char"
            ")",
            name="chk_verified_span_offsets",
        ),
        Index("idx_extractions_report_created", "report_id", text("created_at DESC")),
        Index("idx_extractions_abstention", "abstention_status"),
        Index("idx_extractions_grounding", "span_grounding_status"),
    )

    id: Mapped[uuid.UUID] = mapped_column(GUID(), primary_key=True, default=uuid.uuid4)
    report_id: Mapped[uuid.UUID] = mapped_column(
        GUID(), ForeignKey("reports.id", ondelete="CASCADE"), nullable=False
    )
    extraction_version: Mapped[int] = mapped_column(
        Integer, nullable=False, default=1, server_default=text("1")
    )
    model_provider: Mapped[str] = mapped_column(String(64), nullable=False)
    model_name: Mapped[str] = mapped_column(String(128), nullable=False)
    prompt_version: Mapped[str] = mapped_column(String(32), nullable=False)
    finding_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    finding_category: Mapped[str | None] = mapped_column(String(64), nullable=True)
    anatomical_site: Mapped[str | None] = mapped_column(String(120), nullable=True)
    recommended_action: Mapped[str | None] = mapped_column(Text, nullable=True)
    quoted_timeframe_text: Mapped[str | None] = mapped_column(String(160), nullable=True)
    parsed_interval_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    certainty: Mapped[str] = mapped_column(
        String(32), nullable=False, default="unknown", server_default=text("'unknown'")
    )
    prior_comparison: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="not_mentioned",
        server_default=text("'not_mentioned'"),
    )
    verbatim_quote: Mapped[str | None] = mapped_column(Text, nullable=True)
    quote_start_char: Mapped[int | None] = mapped_column(Integer, nullable=True)
    quote_end_char: Mapped[int | None] = mapped_column(Integer, nullable=True)
    timeframe_quote: Mapped[str | None] = mapped_column(Text, nullable=True)
    timeframe_start_char: Mapped[int | None] = mapped_column(Integer, nullable=True)
    timeframe_end_char: Mapped[int | None] = mapped_column(Integer, nullable=True)
    span_grounding_status: Mapped[str] = mapped_column(String(32), nullable=False)
    ai_confidence: Mapped[Decimal | None] = mapped_column(Numeric(4, 3), nullable=True)
    abstention_status: Mapped[str] = mapped_column(String(32), nullable=False)
    abstention_reason: Mapped[str | None] = mapped_column(String(128), nullable=True)
    raw_llm_output_json: Mapped[dict[str, Any]] = mapped_column(JSONType, nullable=False)
    latency_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
