"""Pydantic schemas for single report import, extraction outputs, and audit logs."""

import uuid
from datetime import datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.case import (
    CaseDetailData,
    CaseStatusHistoryItem,
    CaseSummaryItem,
    ProtocolRuleResponse,
)


class ReportSingleImportRequest(BaseModel):
    """Input payload for importing one signed synthetic/de-identified radiology report."""

    external_report_id: str = Field(min_length=2, max_length=100)
    patient_pseudonym: str = Field(min_length=2, max_length=64)
    modality: Literal["CXR", "CT", "CT_CHEST", "MRI", "ULTRASOUND", "MAMMOGRAPHY", "OTHER"]
    study_description: str | None = Field(default=None, max_length=200)
    department_origin: str = Field(min_length=1, max_length=64)
    ordering_clinician_ref: str | None = Field(default=None, max_length=120)
    report_language: Literal["en", "th", "bilingual"] = "bilingual"
    report_text: str = Field(min_length=1)
    signed_at: datetime
    synthetic_attestation: bool
    auto_extract: bool = True


class ReportResponse(BaseModel):
    """Stored radiology report metadata."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    external_report_id: str
    patient_pseudonym: str
    modality: str
    study_description: str | None = None
    department_origin: str
    ordering_clinician_ref: str | None = None
    report_language: str
    report_text: str
    report_text_sha256: str
    signed_at: datetime
    import_source: str
    processing_status: str
    created_at: datetime


class ExtractionResponse(BaseModel):
    """Stored extraction and deterministic span grounding status."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    report_id: uuid.UUID
    extraction_version: int
    model_provider: str
    model_name: str
    prompt_version: str
    finding_summary: str | None = None
    finding_category: str | None = None
    anatomical_site: str | None = None
    recommended_action: str | None = None
    quoted_timeframe_text: str | None = None
    parsed_interval_days: int | None = None
    certainty: str
    prior_comparison: str
    verbatim_quote: str | None = None
    quote_start_char: int | None = None
    quote_end_char: int | None = None
    timeframe_quote: str | None = None
    timeframe_start_char: int | None = None
    timeframe_end_char: int | None = None
    span_grounding_status: str
    ai_confidence: Decimal | None = None
    abstention_status: str
    abstention_reason: str | None = None
    latency_ms: int | None = None
    created_at: datetime


class ReportImportResponse(BaseModel):
    """Combined response returned after importing a single report."""

    report: ReportResponse
    extraction: ExtractionResponse | None = None
    initial_case: CaseSummaryItem | None = None


class ReportBatchImportItem(BaseModel):
    """Single row inside a JSON or CSV batch synthetic import."""

    external_report_id: str = Field(min_length=2, max_length=100)
    patient_pseudonym: str = Field(min_length=2, max_length=64)
    modality: Literal["CXR", "CT", "CT_CHEST", "MRI", "ULTRASOUND", "MAMMOGRAPHY", "OTHER"]
    study_description: str | None = Field(default=None, max_length=200)
    department_origin: str = Field(min_length=1, max_length=64)
    ordering_clinician_ref: str | None = Field(default=None, max_length=120)
    report_language: Literal["en", "th", "bilingual"] = "bilingual"
    report_text: str = Field(min_length=1)
    signed_at: datetime


class ReportBatchImportRequest(BaseModel):
    """Batch import payload accepting either structured reports[] or csv_text."""

    synthetic_attestation: bool
    import_batch_id: str | None = Field(default=None, max_length=64)
    auto_extract: bool = True
    reports: list[ReportBatchImportItem] | None = None
    csv_text: str | None = None


class BatchRowError(BaseModel):
    """Per-row error detail for a failed batch import row."""

    row_index: int
    external_report_id: str | None = None
    reason: str


class ReportBatchImportResponse(BaseModel):
    """Batch import summary counts and created case numbers."""

    import_batch_id: str
    total_rows: int
    imported_count: int
    skipped_duplicates: int
    failed_rows: list[BatchRowError]
    created_case_numbers: list[str]


class AuditLogEntryResponse(BaseModel):
    """Immutable hash-chained audit log record."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    sequence_num: int
    entity_type: str
    entity_id: uuid.UUID
    action: str
    actor_type: str
    actor_user_id: uuid.UUID | None = None
    actor_role: str | None = None
    before_state_json: dict[str, Any] | None = None
    after_state_json: dict[str, Any] | None = None
    reason: str | None = None
    prev_entry_sha256: str | None = None
    entry_sha256: str
    created_at: datetime


class CaseDetailResponse(BaseModel):
    """Full split-view case detail including report, extraction, rule, history, and audit log."""

    case: CaseDetailData
    report: ReportResponse
    extraction: ExtractionResponse | None = None
    protocol_rule: ProtocolRuleResponse | None = None
    status_history: list[CaseStatusHistoryItem]
    audit_logs: list[AuditLogEntryResponse]
