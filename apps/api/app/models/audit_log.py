"""Append-only immutable system audit trail."""

import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import BigInteger, CheckConstraint, DateTime, ForeignKey, Index, Integer, String, Text, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.db.types import GUID, JSONType


class AuditLog(Base):
    """Hash-chained immutable audit log record."""

    __tablename__ = "audit_logs"
    __table_args__ = (
        CheckConstraint(
            "entity_type IN ('REPORT', 'EXTRACTION', 'CASE', 'PROTOCOL_RULE', 'USER')",
            name="chk_audit_logs_entity_type",
        ),
        CheckConstraint(
            "actor_type IN ('USER', 'AI_PIPELINE', 'SYSTEM_RULE_ENGINE')",
            name="chk_audit_logs_actor_type",
        ),
        Index("idx_audit_logs_entity", "entity_type", "entity_id", text("created_at ASC")),
        Index("idx_audit_logs_action", "action", text("created_at DESC")),
        Index("idx_audit_logs_actor", "actor_user_id", text("created_at DESC")),
    )

    id: Mapped[uuid.UUID] = mapped_column(GUID(), primary_key=True, default=uuid.uuid4)
    sequence_num: Mapped[int] = mapped_column(
        BigInteger().with_variant(Integer, "sqlite"),
        nullable=False,
        unique=True,
    )
    entity_type: Mapped[str] = mapped_column(String(32), nullable=False)
    entity_id: Mapped[uuid.UUID] = mapped_column(GUID(), nullable=False)
    action: Mapped[str] = mapped_column(String(64), nullable=False)
    actor_type: Mapped[str] = mapped_column(String(24), nullable=False)
    actor_user_id: Mapped[uuid.UUID | None] = mapped_column(
        GUID(), ForeignKey("users.id"), nullable=True
    )
    actor_role: Mapped[str | None] = mapped_column(String(32), nullable=True)
    before_state_json: Mapped[dict[str, Any] | None] = mapped_column(JSONType, nullable=True)
    after_state_json: Mapped[dict[str, Any] | None] = mapped_column(JSONType, nullable=True)
    reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    prev_entry_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    entry_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
