"""Deterministic protocol rules list, preview, and admin CRUD endpoints."""

import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.protocol_rule import ProtocolRule
from app.models.user import USER_ROLES, User
from app.schemas.case import (
    ProtocolPreviewRequest,
    ProtocolPreviewResponse,
    ProtocolRuleCreateRequest,
    ProtocolRuleResponse,
    ProtocolRuleUpdateRequest,
)
from app.services.audit_service import record_audit_event
from app.services.protocol_engine import evaluate_protocol_rule

router = APIRouter(prefix="/protocol-rules", tags=["protocol_rules"])


@router.get("", response_model=list[ProtocolRuleResponse])
def list_protocol_rules(
    is_active: bool | None = Query(default=None),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> list[ProtocolRuleResponse]:
    """List hospital-configured deterministic protocol rules."""
    _ = current_user
    stmt = select(ProtocolRule).order_by(
        ProtocolRule.finding_category.asc(), ProtocolRule.rule_code.asc()
    )
    if is_active is not None:
        stmt = stmt.where(ProtocolRule.is_active.is_(is_active))
    rules = db.scalars(stmt).all()
    return [ProtocolRuleResponse.model_validate(r) for r in rules]


@router.post("", response_model=ProtocolRuleResponse, status_code=status.HTTP_201_CREATED)
def create_protocol_rule(
    payload: ProtocolRuleCreateRequest,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_roles("admin")),
) -> ProtocolRuleResponse:
    """Create a new deterministic protocol rule (admin workflow)."""
    code = payload.rule_code.strip().upper()
    existing = db.scalar(select(ProtocolRule.id).where(ProtocolRule.rule_code == code))
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Protocol rule '{code}' already exists.",
        )

    if (
        payload.min_interval_days is not None
        and payload.max_interval_days is not None
        and payload.min_interval_days > payload.max_interval_days
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="min_interval_days cannot exceed max_interval_days.",
        )

    rule = ProtocolRule(
        rule_code=code,
        rule_name=payload.rule_name.strip(),
        finding_category=payload.finding_category.strip(),
        modality_filter=payload.modality_filter,
        min_interval_days=payload.min_interval_days,
        max_interval_days=payload.max_interval_days,
        priority_tier=payload.priority_tier,
        sla_due_days=payload.sla_due_days,
        anchor_basis=payload.anchor_basis,
        reminder_lead_days=payload.reminder_lead_days,
        escalation_grace_days=payload.escalation_grace_days,
        default_assigned_role=payload.default_assigned_role,
        clinical_guideline_ref=payload.clinical_guideline_ref.strip(),
        version=1,
        is_active=True,
        updated_by_user_id=admin_user.id if admin_user else None,
    )
    db.add(rule)
    db.flush()

    record_audit_event(
        db,
        entity_type="PROTOCOL_RULE",
        entity_id=rule.id,
        action="RULE_CREATED",
        actor_type="USER",
        actor_user_id=admin_user.id if admin_user else None,
        actor_role=admin_user.role if admin_user else "admin",
        after_state={
            "rule_code": rule.rule_code,
            "finding_category": rule.finding_category,
            "priority_tier": rule.priority_tier,
            "sla_due_days": rule.sla_due_days,
            "version": rule.version,
        },
    )

    db.commit()
    db.refresh(rule)
    return ProtocolRuleResponse.model_validate(rule)


@router.patch("/{rule_id}", response_model=ProtocolRuleResponse)
def update_protocol_rule(
    rule_id: uuid.UUID,
    payload: ProtocolRuleUpdateRequest,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_roles("admin")),
) -> ProtocolRuleResponse:
    """Update a protocol rule and increment its version counter."""
    rule = db.get(ProtocolRule, rule_id)
    if rule is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Protocol rule not found."
        )

    updates = payload.model_dump(exclude_unset=True)
    new_min = updates.get("min_interval_days", rule.min_interval_days)
    new_max = updates.get("max_interval_days", rule.max_interval_days)
    if new_min is not None and new_max is not None and new_min > new_max:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="min_interval_days cannot exceed max_interval_days.",
        )

    before_state = {
        "rule_name": rule.rule_name,
        "priority_tier": rule.priority_tier,
        "sla_due_days": rule.sla_due_days,
        "is_active": rule.is_active,
        "version": rule.version,
    }

    for field, value in updates.items():
        if isinstance(value, str):
            value = value.strip()
        setattr(rule, field, value)

    rule.version += 1
    rule.updated_by_user_id = admin_user.id
    db.flush()

    record_audit_event(
        db,
        entity_type="PROTOCOL_RULE",
        entity_id=rule.id,
        action="RULE_UPDATED",
        actor_type="USER",
        actor_user_id=admin_user.id if admin_user else None,
        actor_role=admin_user.role if admin_user else "admin",
        before_state=before_state,
        after_state={
            "rule_name": rule.rule_name,
            "priority_tier": rule.priority_tier,
            "sla_due_days": rule.sla_due_days,
            "is_active": rule.is_active,
            "version": rule.version,
        },
    )

    db.commit()
    db.refresh(rule)
    return ProtocolRuleResponse.model_validate(rule)


@router.post("/preview", response_model=ProtocolPreviewResponse)
def preview_protocol_rule(
    payload: ProtocolPreviewRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(*USER_ROLES)),
) -> ProtocolPreviewResponse:
    """Preview matching deterministic rule, priority tier, and calculated due date."""
    _ = current_user
    result = evaluate_protocol_rule(
        db,
        finding_category=payload.finding_category,
        modality=payload.modality,
        interval_days=payload.interval_days,
        signed_at=payload.signed_at,
    )
    return ProtocolPreviewResponse(
        matched_rule=(
            ProtocolRuleResponse.model_validate(result.matched_rule)
            if result.matched_rule is not None
            else None
        ),
        priority_tier=result.priority_tier,
        calculated_due_date=result.calculated_due_date,
        default_assigned_role=result.default_assigned_role,
        anchor_date=result.anchor_date,
        fallback_required=result.fallback_required,
        reason=result.reason,
    )
