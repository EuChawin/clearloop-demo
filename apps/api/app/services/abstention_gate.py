"""Fail-closed abstention gate separating verified candidates from manual review."""

from dataclasses import dataclass

from app.services.llm_adapter import AdapterResult
from app.services.span_grounder import SpanGroundingResult

DEFAULT_CONFIDENCE_THRESHOLD = 0.70

FOLLOWUP_CONFLICT_CUES = (
    "recommend",
    "follow up",
    "follow-up",
    "repeat",
    "นัดติดตาม",
    "แนะนำ",
)


@dataclass(slots=True)
class AbstentionDecision:
    """Deterministic routing result from the abstention gate."""

    abstention_status: str  # ACCEPTED_FOR_REVIEW | ABSTAINED_MANUAL_REVIEW | NO_FINDING
    abstention_reason: str | None
    report_processing_status: str  # EXTRACTED | ABSTAINED_MANUAL_REVIEW | NO_ACTIONABLE_FINDING
    case_status: str | None  # PENDING_VERIFICATION | ABSTAINED_MANUAL_REVIEW | None
    next_required_action: str | None


def evaluate_abstention(
    adapter_result: AdapterResult,
    grounding: SpanGroundingResult,
    confidence_threshold: float = DEFAULT_CONFIDENCE_THRESHOLD,
) -> AbstentionDecision:
    """Evaluate extraction output and grounding invariants; fail closed on uncertainty."""
    payload = adapter_result.payload
    if adapter_result.parse_error or payload is None:
        return AbstentionDecision(
            abstention_status="ABSTAINED_MANUAL_REVIEW",
            abstention_reason="malformed_llm_output",
            report_processing_status="ABSTAINED_MANUAL_REVIEW",
            case_status="ABSTAINED_MANUAL_REVIEW",
            next_required_action="Manual report review required (AI output invalid)",
        )

    combined_action_text = " ".join(
        part for part in (payload.recommended_action, payload.verbatim_quote) if part
    ).lower()
    if payload.certainty == "negated" and any(
        cue in combined_action_text for cue in FOLLOWUP_CONFLICT_CUES
    ):
        return AbstentionDecision(
            abstention_status="ABSTAINED_MANUAL_REVIEW",
            abstention_reason="negation_conflict",
            report_processing_status="ABSTAINED_MANUAL_REVIEW",
            case_status="ABSTAINED_MANUAL_REVIEW",
            next_required_action="Manual report review required (negation vs follow-up conflict)",
        )

    if not payload.actionable_finding_present:
        return AbstentionDecision(
            abstention_status="NO_FINDING",
            abstention_reason=None,
            report_processing_status="NO_ACTIONABLE_FINDING",
            case_status=None,
            next_required_action=None,
        )

    if grounding.status == "MISSING_QUOTE":
        return AbstentionDecision(
            abstention_status="ABSTAINED_MANUAL_REVIEW",
            abstention_reason="missing_quote",
            report_processing_status="ABSTAINED_MANUAL_REVIEW",
            case_status="ABSTAINED_MANUAL_REVIEW",
            next_required_action="Manual span selection required (missing verbatim quote)",
        )

    if grounding.status != "VERIFIED_EXACT":
        return AbstentionDecision(
            abstention_status="ABSTAINED_MANUAL_REVIEW",
            abstention_reason="span_grounding_failed",
            report_processing_status="ABSTAINED_MANUAL_REVIEW",
            case_status="ABSTAINED_MANUAL_REVIEW",
            next_required_action="Manual span verification required (quote mismatch)",
        )

    if payload.ai_confidence < confidence_threshold:
        return AbstentionDecision(
            abstention_status="ABSTAINED_MANUAL_REVIEW",
            abstention_reason="low_confidence",
            report_processing_status="ABSTAINED_MANUAL_REVIEW",
            case_status="ABSTAINED_MANUAL_REVIEW",
            next_required_action="Manual review required (low extraction confidence)",
        )

    if (
        payload.certainty == "hedged_uncertain"
        and payload.recommended_action
        and payload.parsed_interval_days is None
        and not payload.quoted_timeframe_text
    ):
        return AbstentionDecision(
            abstention_status="ABSTAINED_MANUAL_REVIEW",
            abstention_reason="ambiguous_timeframe",
            report_processing_status="ABSTAINED_MANUAL_REVIEW",
            case_status="ABSTAINED_MANUAL_REVIEW",
            next_required_action="Manual interval confirmation required (hedged timeframe)",
        )

    return AbstentionDecision(
        abstention_status="ACCEPTED_FOR_REVIEW",
        abstention_reason=None,
        report_processing_status="EXTRACTED",
        case_status="PENDING_VERIFICATION",
        next_required_action="Verify extracted finding and supporting quote",
    )
