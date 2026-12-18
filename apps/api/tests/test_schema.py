"""Database schema, CHECK constraint, and append-only trigger tests."""

import uuid

import pytest
from sqlalchemy import inspect, text
from sqlalchemy.exc import DatabaseError, IntegrityError
from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog
from app.models.user import User

EXPECTED_TABLES = {
    "users",
    "reports",
    "extractions",
    "protocol_rules",
    "cases",
    "case_status_history",
    "audit_logs",
}


def test_all_tables_exist(test_engine) -> None:
    inspector = inspect(test_engine)
    table_names = set(inspector.get_table_names())
    assert EXPECTED_TABLES.issubset(table_names)


def test_user_role_check_constraint(db_session: Session) -> None:
    bad_user = User(
        username="bad_role_user",
        display_name="Invalid Role User",
        email="bad_role@clearloop.local",
        password_hash="!test",
        role="super_invalid_role",
    )
    db_session.add(bad_user)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_audit_logs_append_only_triggers(db_session: Session) -> None:
    entry_id = uuid.uuid4()
    entity_id = uuid.uuid4()
    entry = AuditLog(
        id=entry_id,
        sequence_num=1,
        entity_type="REPORT",
        entity_id=entity_id,
        action="SYNTHETIC_TEST_CREATED",
        actor_type="SYSTEM_RULE_ENGINE",
        entry_sha256="a" * 64,
    )
    db_session.add(entry)
    db_session.commit()

    with pytest.raises(DatabaseError):
        db_session.execute(
            text("UPDATE audit_logs SET action = 'TAMPERED' WHERE id = :id"),
            {"id": str(entry_id)},
        )
        db_session.commit()
    db_session.rollback()

    with pytest.raises(DatabaseError):
        db_session.execute(
            text("DELETE FROM audit_logs WHERE id = :id"),
            {"id": str(entry_id)},
        )
        db_session.commit()
    db_session.rollback()
