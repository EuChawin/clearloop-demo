"""Append-only hash-chained audit logging and case status history helpers."""

import hashlib
import json
import uuid
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog
from app.models.case_status_history import CaseStatusHistory


def _canonical_json(payload: dict[str, Any] | None) -> str:
    if payload is None:
        return "null"
    return json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"), default=str)


def compute_audit_entry_hash(
    *,
    prev_entry_sha256: str | None,
    sequence_num: int,
    entity_type: str,
    entity_id: uuid.UUID,
    action: str,
    before_state_json: dict[str, Any] | None,
    after_state_json: dict[str, Any] | None,
) -> str:
    """Compute deterministic SHA-256 chain hash for an audit entry."""
    material = "|".join(
        [
            prev_entry_sha256 or "GENESIS",
            str(sequence_num),
            entity_type,
            str(entity_id),
            action,
            _canonical_json(before_state_json),
            _canonical_json(after_state_json),
        ]
    )
    return hashlib.sha256(material.encode("utf-8")).hexdigest()


def record_audit_event(
    db: Session,
    *,
    entity_type: str,
    entity_id: uuid.UUID,
    action: str,
    actor_type: str,
    actor_user_id: uuid.UUID | None = None,
    actor_role: str | None = None,
    before_state: dict[str, Any] | None = None,
    after_state: dict[str, Any] | None = None,
    reason: str | None = None,
) -> AuditLog:
    """Append a sequence-numbered, SHA-256 hash-chained row into audit_logs."""
    last_entry = db.scalar(select(AuditLog).order_by(AuditLog.sequence_num.desc()).limit(1))
    next_seq = (last_entry.sequence_num + 1) if last_entry is not None else 1
    prev_hash = last_entry.entry_sha256 if last_entry is not None else None

    entry_hash = compute_audit_entry_hash(
        prev_entry_sha256=prev_hash,
        sequence_num=next_seq,
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        before_state_json=before_state,
        after_state_json=after_state,
    )

    log_row = AuditLog(
        sequence_num=next_seq,
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        actor_type=actor_type,
        actor_user_id=actor_user_id,
        actor_role=actor_role,
        before_state_json=before_state,
        after_state_json=after_state,
        reason=reason,
        prev_entry_sha256=prev_hash,
        entry_sha256=entry_hash,
    )
    db.add(log_row)
    db.flush()
    return log_row


def record_status_history(
    db: Session,
    *,
    case_id: uuid.UUID,
    from_status: str | None,
    to_status: str,
    actor_type: str,
    changed_by_user_id: uuid.UUID | None = None,
    reason_code: str | None = None,
    note: str | None = None,
    metadata: dict[str, Any] | None = None,
) -> CaseStatusHistory:
    """Append a case lifecycle transition into case_status_history."""
    history_row = CaseStatusHistory(
        case_id=case_id,
        from_status=from_status,
        to_status=to_status,
        changed_by_user_id=changed_by_user_id,
        actor_type=actor_type,
        reason_code=reason_code,
        note=note,
        metadata_json=metadata,
    )
    db.add(history_row)
    db.flush()
    return history_row


def verify_audit_chain(db: Session) -> tuple[bool, int]:
    """Verify contiguous sequence numbers and SHA-256 chain integrity across audit_logs."""
    entries = db.scalars(select(AuditLog).order_by(AuditLog.sequence_num.asc())).all()
    expected_prev: str | None = None
    expected_seq = 1

    for entry in entries:
        if entry.sequence_num != expected_seq:
            return False, len(entries)
        if entry.prev_entry_sha256 != expected_prev:
            return False, len(entries)

        recomputed = compute_audit_entry_hash(
            prev_entry_sha256=entry.prev_entry_sha256,
            sequence_num=entry.sequence_num,
            entity_type=entry.entity_type,
            entity_id=entry.entity_id,
            action=entry.action,
            before_state_json=entry.before_state_json,
            after_state_json=entry.after_state_json,
        )
        if entry.entry_sha256 != recomputed:
            return False, len(entries)

        expected_prev = entry.entry_sha256
        expected_seq += 1

    return True, len(entries)
