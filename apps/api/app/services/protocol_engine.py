"""Deterministic hospital protocol rule matcher and SLA due-date calculator."""

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.protocol_rule import ProtocolRule


@dataclass(slots=True)
class RuleEvaluationResult:
    """Deterministic rule evaluation output (zero AI involvement)."""

    matched_rule: ProtocolRule | None
    priority_tier: str | None
    calculated_due_date: date | None
    default_assigned_role: str | None
    anchor_date: date | None
    fallback_required: bool
    reason: str


def _rule_matches(
    rule: ProtocolRule,
    *,
    modality: str,
    interval_days: int | None,
) -> bool:
    if rule.modality_filter is not None and rule.modality_filter != modality:
        return False

    if interval_days is None:
        return rule.min_interval_days is None and rule.max_interval_days is None

    if rule.min_interval_days is not None and interval_days < rule.min_interval_days:
        return False
    if rule.max_interval_days is not None and interval_days > rule.max_interval_days:
        return False
    return True


def _tie_break_key(rule: ProtocolRule) -> tuple[int, int, int, int, str]:
    """Sort candidates deterministically by specificity, span width, version, and code."""
    modality_rank = 0 if rule.modality_filter is not None else 1

    has_bounds = rule.min_interval_days is not None or rule.max_interval_days is not None
    bounds_rank = 0 if has_bounds else 1

    if rule.min_interval_days is not None and rule.max_interval_days is not None:
        span_width = rule.max_interval_days - rule.min_interval_days
    elif has_bounds:
        span_width = 10_000
    else:
        span_width = 100_000

    return (modality_rank, bounds_rank, span_width, -rule.version, rule.rule_code)


def evaluate_protocol_rule(
    db: Session,
    *,
    finding_category: str,
    modality: str,
    interval_days: int | None,
    signed_at: datetime,
    verified_at: datetime | None = None,
) -> RuleEvaluationResult:
    """Match the most specific active protocol rule and compute deterministic due date."""
    candidates = db.scalars(
        select(ProtocolRule).where(
            ProtocolRule.is_active.is_(True),
            ProtocolRule.finding_category == finding_category,
        )
    ).all()

    matching = [
        rule for rule in candidates if _rule_matches(rule, modality=modality, interval_days=interval_days)
    ]

    if not matching:
        return RuleEvaluationResult(
            matched_rule=None,
            priority_tier=None,
            calculated_due_date=None,
            default_assigned_role=None,
            anchor_date=None,
            fallback_required=True,
            reason=(
                f"No active protocol rule matched category='{finding_category}', "
                f"modality='{modality}', interval_days={interval_days}."
            ),
        )

    best_rule = min(matching, key=_tie_break_key)

    if best_rule.anchor_basis == "case_verified_at":
        ref_dt = verified_at or datetime.now(timezone.utc)
        anchor_date = ref_dt.date()
    else:
        anchor_date = signed_at.date()

    due_date = anchor_date + timedelta(days=best_rule.sla_due_days)
    return RuleEvaluationResult(
        matched_rule=best_rule,
        priority_tier=best_rule.priority_tier,
        calculated_due_date=due_date,
        default_assigned_role=best_rule.default_assigned_role,
        anchor_date=anchor_date,
        fallback_required=False,
        reason=f"Matched rule {best_rule.rule_code} (v{best_rule.version}).",
    )
