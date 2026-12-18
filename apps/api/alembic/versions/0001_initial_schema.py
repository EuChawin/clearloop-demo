"""Initial ClearLoop Phase 6 relational schema and immutability triggers.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-12-16 09:30:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

from app.db.types import GUID, JSONType

revision: str = "0001_initial_schema"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # 1. USERS
    op.create_table(
        "users",
        sa.Column("id", GUID(), nullable=False),
        sa.Column("username", sa.String(length=64), nullable=False),
        sa.Column("display_name", sa.String(length=120), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.Column("role", sa.String(length=32), nullable=False),
        sa.Column("department", sa.String(length=64), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "role IN ('radiology_staff', 'physician', 'coordinator_nurse', 'clinic_nurse', 'admin', 'reviewer')",
            name="chk_users_role",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
        sa.UniqueConstraint("username"),
    )
    op.create_index("idx_users_role_active", "users", ["role", "is_active"])

    # 2. REPORTS
    op.create_table(
        "reports",
        sa.Column("id", GUID(), nullable=False),
        sa.Column("external_report_id", sa.String(length=100), nullable=False),
        sa.Column("patient_pseudonym", sa.String(length=64), nullable=False),
        sa.Column("modality", sa.String(length=32), nullable=False),
        sa.Column("study_description", sa.String(length=200), nullable=True),
        sa.Column("department_origin", sa.String(length=64), nullable=False),
        sa.Column("ordering_clinician_ref", sa.String(length=120), nullable=True),
        sa.Column(
            "report_language",
            sa.String(length=16),
            server_default=sa.text("'bilingual'"),
            nullable=False,
        ),
        sa.Column("report_text", sa.Text(), nullable=False),
        sa.Column("report_text_sha256", sa.String(length=64), nullable=False),
        sa.Column("signed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("import_batch_id", sa.String(length=64), nullable=True),
        sa.Column("import_source", sa.String(length=32), nullable=False),
        sa.Column(
            "processing_status",
            sa.String(length=32),
            server_default=sa.text("'PENDING_EXTRACTION'"),
            nullable=False,
        ),
        sa.Column("imported_by_user_id", GUID(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "modality IN ('CXR', 'CT', 'CT_CHEST', 'MRI', 'ULTRASOUND', 'MAMMOGRAPHY', 'OTHER')",
            name="chk_reports_modality",
        ),
        sa.CheckConstraint(
            "report_language IN ('en', 'th', 'bilingual')",
            name="chk_reports_language",
        ),
        sa.CheckConstraint(
            "import_source IN ('single_paste', 'csv_batch', 'json_batch')",
            name="chk_reports_import_source",
        ),
        sa.CheckConstraint(
            "processing_status IN ('PENDING_EXTRACTION', 'EXTRACTED', 'ABSTAINED_MANUAL_REVIEW', 'NO_ACTIONABLE_FINDING', 'EXTRACTION_FAILED')",
            name="chk_reports_processing_status",
        ),
        sa.ForeignKeyConstraint(["imported_by_user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("external_report_id"),
    )
    op.create_index(
        "idx_reports_patient_signed",
        "reports",
        ["patient_pseudonym", sa.text("signed_at DESC")],
    )
    op.create_index(
        "idx_reports_status_created",
        "reports",
        ["processing_status", sa.text("created_at DESC")],
    )
    op.create_index("idx_reports_sha256", "reports", ["report_text_sha256"])

    # 3. EXTRACTIONS
    op.create_table(
        "extractions",
        sa.Column("id", GUID(), nullable=False),
        sa.Column("report_id", GUID(), nullable=False),
        sa.Column("extraction_version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.Column("model_provider", sa.String(length=64), nullable=False),
        sa.Column("model_name", sa.String(length=128), nullable=False),
        sa.Column("prompt_version", sa.String(length=32), nullable=False),
        sa.Column("finding_summary", sa.Text(), nullable=True),
        sa.Column("finding_category", sa.String(length=64), nullable=True),
        sa.Column("anatomical_site", sa.String(length=120), nullable=True),
        sa.Column("recommended_action", sa.Text(), nullable=True),
        sa.Column("quoted_timeframe_text", sa.String(length=160), nullable=True),
        sa.Column("parsed_interval_days", sa.Integer(), nullable=True),
        sa.Column(
            "certainty", sa.String(length=32), server_default=sa.text("'unknown'"), nullable=False
        ),
        sa.Column(
            "prior_comparison",
            sa.String(length=32),
            server_default=sa.text("'not_mentioned'"),
            nullable=False,
        ),
        sa.Column("verbatim_quote", sa.Text(), nullable=True),
        sa.Column("quote_start_char", sa.Integer(), nullable=True),
        sa.Column("quote_end_char", sa.Integer(), nullable=True),
        sa.Column("timeframe_quote", sa.Text(), nullable=True),
        sa.Column("timeframe_start_char", sa.Integer(), nullable=True),
        sa.Column("timeframe_end_char", sa.Integer(), nullable=True),
        sa.Column("span_grounding_status", sa.String(length=32), nullable=False),
        sa.Column("ai_confidence", sa.Numeric(precision=4, scale=3), nullable=True),
        sa.Column("abstention_status", sa.String(length=32), nullable=False),
        sa.Column("abstention_reason", sa.String(length=128), nullable=True),
        sa.Column("raw_llm_output_json", JSONType, nullable=False),
        sa.Column("latency_ms", sa.Integer(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "parsed_interval_days IS NULL OR parsed_interval_days >= 0",
            name="chk_extractions_interval_nonneg",
        ),
        sa.CheckConstraint(
            "certainty IN ('definite', 'hedged_uncertain', 'negated', 'unknown')",
            name="chk_extractions_certainty",
        ),
        sa.CheckConstraint(
            "prior_comparison IN ('new', 'worsening', 'stable', 'resolved', 'not_mentioned')",
            name="chk_extractions_prior_comparison",
        ),
        sa.CheckConstraint(
            "span_grounding_status IN ('VERIFIED_EXACT', 'FAILED_MISMATCH', 'MISSING_QUOTE', 'NOT_APPLICABLE')",
            name="chk_extractions_grounding_status",
        ),
        sa.CheckConstraint(
            "ai_confidence IS NULL OR (ai_confidence >= 0.0 AND ai_confidence <= 1.0)",
            name="chk_extractions_confidence_bounds",
        ),
        sa.CheckConstraint(
            "abstention_status IN ('ACCEPTED_FOR_REVIEW', 'ABSTAINED_MANUAL_REVIEW', 'NO_FINDING')",
            name="chk_extractions_abstention_status",
        ),
        sa.CheckConstraint(
            "span_grounding_status <> 'VERIFIED_EXACT' OR ("
            "verbatim_quote IS NOT NULL "
            "AND quote_start_char IS NOT NULL "
            "AND quote_end_char IS NOT NULL "
            "AND quote_start_char >= 0 "
            "AND quote_end_char > quote_start_char"
            ")",
            name="chk_verified_span_offsets",
        ),
        sa.ForeignKeyConstraint(["report_id"], ["reports.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "idx_extractions_report_created",
        "extractions",
        ["report_id", sa.text("created_at DESC")],
    )
    op.create_index("idx_extractions_abstention", "extractions", ["abstention_status"])
    op.create_index("idx_extractions_grounding", "extractions", ["span_grounding_status"])

    # 4. PROTOCOL_RULES
    op.create_table(
        "protocol_rules",
        sa.Column("id", GUID(), nullable=False),
        sa.Column("rule_code", sa.String(length=64), nullable=False),
        sa.Column("rule_name", sa.String(length=160), nullable=False),
        sa.Column("finding_category", sa.String(length=64), nullable=False),
        sa.Column("modality_filter", sa.String(length=32), nullable=True),
        sa.Column("min_interval_days", sa.Integer(), nullable=True),
        sa.Column("max_interval_days", sa.Integer(), nullable=True),
        sa.Column("priority_tier", sa.String(length=16), nullable=False),
        sa.Column("sla_due_days", sa.Integer(), nullable=False),
        sa.Column(
            "anchor_basis",
            sa.String(length=24),
            server_default=sa.text("'report_signed_at'"),
            nullable=False,
        ),
        sa.Column("reminder_lead_days", sa.Integer(), server_default=sa.text("7"), nullable=False),
        sa.Column(
            "escalation_grace_days", sa.Integer(), server_default=sa.text("7"), nullable=False
        ),
        sa.Column("default_assigned_role", sa.String(length=32), nullable=False),
        sa.Column("clinical_guideline_ref", sa.String(length=200), nullable=False),
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("updated_by_user_id", GUID(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "min_interval_days IS NULL OR min_interval_days >= 0",
            name="chk_protocol_min_interval",
        ),
        sa.CheckConstraint(
            "max_interval_days IS NULL OR max_interval_days >= 0",
            name="chk_protocol_max_interval",
        ),
        sa.CheckConstraint(
            "priority_tier IN ('URGENT_T1', 'SURVEILLANCE_T2', 'ROUTINE_T3')",
            name="chk_protocol_priority_tier",
        ),
        sa.CheckConstraint("sla_due_days >= 0", name="chk_protocol_sla_due_days"),
        sa.CheckConstraint(
            "anchor_basis IN ('report_signed_at', 'case_verified_at')",
            name="chk_protocol_anchor_basis",
        ),
        sa.CheckConstraint("reminder_lead_days >= 0", name="chk_protocol_reminder_lead"),
        sa.CheckConstraint("escalation_grace_days >= 0", name="chk_protocol_escalation_grace"),
        sa.CheckConstraint(
            "default_assigned_role IN ('radiology_staff', 'physician', 'coordinator_nurse', 'clinic_nurse', 'admin', 'reviewer')",
            name="chk_protocol_default_role",
        ),
        sa.CheckConstraint(
            "min_interval_days IS NULL OR max_interval_days IS NULL OR min_interval_days <= max_interval_days",
            name="chk_interval_bounds",
        ),
        sa.ForeignKeyConstraint(["updated_by_user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("rule_code"),
    )
    op.create_index("idx_protocol_rules_lookup", "protocol_rules", ["finding_category", "is_active"])

    # 5. CASES
    op.create_table(
        "cases",
        sa.Column("id", GUID(), nullable=False),
        sa.Column("case_number", sa.String(length=32), nullable=False),
        sa.Column("report_id", GUID(), nullable=False),
        sa.Column("extraction_id", GUID(), nullable=True),
        sa.Column("patient_pseudonym", sa.String(length=64), nullable=False),
        sa.Column("status", sa.String(length=40), nullable=False),
        sa.Column("verification_outcome", sa.String(length=32), nullable=True),
        sa.Column("verified_finding", sa.Text(), nullable=True),
        sa.Column("verified_category", sa.String(length=64), nullable=True),
        sa.Column("verified_anatomical_site", sa.String(length=120), nullable=True),
        sa.Column("verified_recommendation", sa.Text(), nullable=True),
        sa.Column("verified_timeframe_text", sa.String(length=160), nullable=True),
        sa.Column("verified_interval_days", sa.Integer(), nullable=True),
        sa.Column("supporting_quote", sa.Text(), nullable=True),
        sa.Column("supporting_quote_start", sa.Integer(), nullable=True),
        sa.Column("supporting_quote_end", sa.Integer(), nullable=True),
        sa.Column(
            "human_edited_flag", sa.Boolean(), server_default=sa.text("false"), nullable=False
        ),
        sa.Column("protocol_rule_id", GUID(), nullable=True),
        sa.Column("priority_tier", sa.String(length=16), nullable=True),
        sa.Column("due_date", sa.Date(), nullable=True),
        sa.Column(
            "due_date_overridden", sa.Boolean(), server_default=sa.text("false"), nullable=False
        ),
        sa.Column("due_date_override_reason", sa.Text(), nullable=True),
        sa.Column(
            "assigned_role",
            sa.String(length=32),
            server_default=sa.text("'coordinator_nurse'"),
            nullable=False,
        ),
        sa.Column("owner_user_id", GUID(), nullable=True),
        sa.Column(
            "appointment_status",
            sa.String(length=32),
            server_default=sa.text("'NOT_SCHEDULED'"),
            nullable=False,
        ),
        sa.Column("appointment_date", sa.Date(), nullable=True),
        sa.Column("referral_reference", sa.String(length=120), nullable=True),
        sa.Column("completion_reference", sa.String(length=160), nullable=True),
        sa.Column("completion_evidence_note", sa.Text(), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("unresolved_reason_code", sa.String(length=48), nullable=True),
        sa.Column("unresolved_reason_note", sa.Text(), nullable=True),
        sa.Column("duplicate_flag", sa.Boolean(), server_default=sa.text("false"), nullable=False),
        sa.Column("duplicate_of_case_id", GUID(), nullable=True),
        sa.Column("duplicate_similarity_score", sa.Numeric(precision=4, scale=3), nullable=True),
        sa.Column("verified_by_user_id", GUID(), nullable=True),
        sa.Column("verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_required_action", sa.String(length=200), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "status IN ('PENDING_VERIFICATION', 'ABSTAINED_MANUAL_REVIEW', 'VERIFIED_PENDING_ACTION', 'SCHEDULED', 'OVERDUE', 'COMPLETED_CLOSED', 'UNRESOLVED_CLOSED', 'DISMISSED_NO_ACTION')",
            name="chk_cases_status",
        ),
        sa.CheckConstraint(
            "verification_outcome IS NULL OR verification_outcome IN ('VERIFIED_AS_EXTRACTED', 'VERIFIED_WITH_EDITS', 'MANUALLY_ENTERED', 'NO_ACTIONABLE_FINDING', 'ABSTAINED_ESCALATED')",
            name="chk_cases_verification_outcome",
        ),
        sa.CheckConstraint(
            "verified_interval_days IS NULL OR verified_interval_days >= 0",
            name="chk_cases_verified_interval",
        ),
        sa.CheckConstraint(
            "priority_tier IS NULL OR priority_tier IN ('URGENT_T1', 'SURVEILLANCE_T2', 'ROUTINE_T3')",
            name="chk_cases_priority_tier",
        ),
        sa.CheckConstraint(
            "assigned_role IN ('radiology_staff', 'physician', 'coordinator_nurse', 'clinic_nurse', 'admin', 'reviewer')",
            name="chk_cases_assigned_role",
        ),
        sa.CheckConstraint(
            "appointment_status IN ('NOT_SCHEDULED', 'ORDER_PLACED', 'APPOINTMENT_BOOKED', 'REFERRAL_SENT', 'COMPLETED', 'CANCELLED')",
            name="chk_cases_appointment_status",
        ),
        sa.CheckConstraint(
            "unresolved_reason_code IS NULL OR unresolved_reason_code IN ('PATIENT_DECLINED', 'TRANSFERRED_ELSEWHERE', 'CLINICIAN_CANCELLED', 'UNREACHABLE_AFTER_ATTEMPTS', 'APPOINTMENT_RESCHEDULED', 'ALREADY_COMPLETED_EXTERNALLY', 'DUPLICATE_CASE', 'NOT_CLINICALLY_INDICATED')",
            name="chk_cases_unresolved_reason_code",
        ),
        sa.CheckConstraint(
            "duplicate_similarity_score IS NULL OR (duplicate_similarity_score >= 0.0 AND duplicate_similarity_score <= 1.0)",
            name="chk_cases_dup_similarity",
        ),
        sa.CheckConstraint(
            "due_date_overridden = FALSE OR (due_date_override_reason IS NOT NULL AND LENGTH(TRIM(due_date_override_reason)) > 0)",
            name="chk_override_reason_required",
        ),
        sa.CheckConstraint(
            "status <> 'UNRESOLVED_CLOSED' OR unresolved_reason_code IS NOT NULL",
            name="chk_unresolved_reason_required",
        ),
        sa.CheckConstraint(
            "status <> 'COMPLETED_CLOSED' OR (completion_reference IS NOT NULL OR completion_evidence_note IS NOT NULL)",
            name="chk_completion_evidence_required",
        ),
        sa.ForeignKeyConstraint(["duplicate_of_case_id"], ["cases.id"]),
        sa.ForeignKeyConstraint(["extraction_id"], ["extractions.id"]),
        sa.ForeignKeyConstraint(["owner_user_id"], ["users.id"]),
        sa.ForeignKeyConstraint(["protocol_rule_id"], ["protocol_rules.id"]),
        sa.ForeignKeyConstraint(["report_id"], ["reports.id"]),
        sa.ForeignKeyConstraint(["verified_by_user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("case_number"),
    )
    op.create_index("idx_cases_worklist", "cases", ["status", "priority_tier", "due_date"])
    op.create_index("idx_cases_role_status", "cases", ["assigned_role", "status"])
    op.create_index("idx_cases_owner_status", "cases", ["owner_user_id", "status"])
    op.create_index(
        "idx_cases_dedup_lookup",
        "cases",
        ["patient_pseudonym", "verified_category", sa.text("created_at DESC")],
    )
    op.create_index("idx_cases_duplicate_flag", "cases", ["duplicate_flag", "status"])

    # 6. CASE_STATUS_HISTORY
    op.create_table(
        "case_status_history",
        sa.Column("id", GUID(), nullable=False),
        sa.Column("case_id", GUID(), nullable=False),
        sa.Column("from_status", sa.String(length=40), nullable=True),
        sa.Column("to_status", sa.String(length=40), nullable=False),
        sa.Column("changed_by_user_id", GUID(), nullable=True),
        sa.Column(
            "actor_type", sa.String(length=24), server_default=sa.text("'USER'"), nullable=False
        ),
        sa.Column("reason_code", sa.String(length=48), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("metadata_json", JSONType, nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "actor_type IN ('USER', 'SYSTEM_RULE_ENGINE', 'AI_PIPELINE')",
            name="chk_case_status_history_actor_type",
        ),
        sa.ForeignKeyConstraint(["case_id"], ["cases.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["changed_by_user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "idx_case_status_history_case",
        "case_status_history",
        ["case_id", sa.text("created_at ASC")],
    )

    # 7. AUDIT_LOGS
    op.create_table(
        "audit_logs",
        sa.Column("id", GUID(), nullable=False),
        sa.Column(
            "sequence_num",
            sa.BigInteger().with_variant(sa.Integer(), "sqlite"),
            nullable=False,
        ),
        sa.Column("entity_type", sa.String(length=32), nullable=False),
        sa.Column("entity_id", GUID(), nullable=False),
        sa.Column("action", sa.String(length=64), nullable=False),
        sa.Column("actor_type", sa.String(length=24), nullable=False),
        sa.Column("actor_user_id", GUID(), nullable=True),
        sa.Column("actor_role", sa.String(length=32), nullable=True),
        sa.Column("before_state_json", JSONType, nullable=True),
        sa.Column("after_state_json", JSONType, nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("prev_entry_sha256", sa.String(length=64), nullable=True),
        sa.Column("entry_sha256", sa.String(length=64), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "entity_type IN ('REPORT', 'EXTRACTION', 'CASE', 'PROTOCOL_RULE', 'USER')",
            name="chk_audit_logs_entity_type",
        ),
        sa.CheckConstraint(
            "actor_type IN ('USER', 'AI_PIPELINE', 'SYSTEM_RULE_ENGINE')",
            name="chk_audit_logs_actor_type",
        ),
        sa.ForeignKeyConstraint(["actor_user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("sequence_num"),
    )
    op.create_index(
        "idx_audit_logs_entity",
        "audit_logs",
        ["entity_type", "entity_id", sa.text("created_at ASC")],
    )
    op.create_index("idx_audit_logs_action", "audit_logs", ["action", sa.text("created_at DESC")])
    op.create_index(
        "idx_audit_logs_actor", "audit_logs", ["actor_user_id", sa.text("created_at DESC")]
    )

    # 8. DIALECT-SPECIFIC IMMUTABILITY TRIGGERS FOR APPEND-ONLY TABLES
    dialect_name = op.get_bind().dialect.name
    if dialect_name == "postgresql":
        op.execute(
            """
            CREATE OR REPLACE FUNCTION prevent_append_only_mutation()
            RETURNS TRIGGER AS $$
            BEGIN
                RAISE EXCEPTION 'Append-only table % cannot be modified or deleted (operation: %)', TG_TABLE_NAME, TG_OP;
            END;
            $$ LANGUAGE plpgsql;
            """
        )
        op.execute(
            """
            CREATE TRIGGER trg_audit_logs_immutable
                BEFORE UPDATE OR DELETE ON audit_logs
                FOR EACH ROW EXECUTE FUNCTION prevent_append_only_mutation();
            """
        )
        op.execute(
            """
            CREATE TRIGGER trg_case_status_history_immutable
                BEFORE UPDATE OR DELETE ON case_status_history
                FOR EACH ROW EXECUTE FUNCTION prevent_append_only_mutation();
            """
        )
    elif dialect_name == "sqlite":
        op.execute(
            """
            CREATE TRIGGER trg_audit_logs_no_update
                BEFORE UPDATE ON audit_logs
            BEGIN
                SELECT RAISE(ABORT, 'Append-only table audit_logs cannot be modified');
            END;
            """
        )
        op.execute(
            """
            CREATE TRIGGER trg_audit_logs_no_delete
                BEFORE DELETE ON audit_logs
            BEGIN
                SELECT RAISE(ABORT, 'Append-only table audit_logs cannot be deleted');
            END;
            """
        )
        op.execute(
            """
            CREATE TRIGGER trg_case_status_history_no_update
                BEFORE UPDATE ON case_status_history
            BEGIN
                SELECT RAISE(ABORT, 'Append-only table case_status_history cannot be modified');
            END;
            """
        )
        op.execute(
            """
            CREATE TRIGGER trg_case_status_history_no_delete
                BEFORE DELETE ON case_status_history
            BEGIN
                SELECT RAISE(ABORT, 'Append-only table case_status_history cannot be deleted');
            END;
            """
        )


def downgrade() -> None:
    dialect_name = op.get_bind().dialect.name
    if dialect_name == "postgresql":
        op.execute("DROP TRIGGER IF EXISTS trg_case_status_history_immutable ON case_status_history;")
        op.execute("DROP TRIGGER IF EXISTS trg_audit_logs_immutable ON audit_logs;")
        op.execute("DROP FUNCTION IF EXISTS prevent_append_only_mutation();")
    elif dialect_name == "sqlite":
        op.execute("DROP TRIGGER IF EXISTS trg_case_status_history_no_delete;")
        op.execute("DROP TRIGGER IF EXISTS trg_case_status_history_no_update;")
        op.execute("DROP TRIGGER IF EXISTS trg_audit_logs_no_delete;")
        op.execute("DROP TRIGGER IF EXISTS trg_audit_logs_no_update;")

    op.drop_table("audit_logs")
    op.drop_table("case_status_history")
    op.drop_table("cases")
    op.drop_table("protocol_rules")
    op.drop_table("extractions")
    op.drop_table("reports")
    op.drop_table("users")
