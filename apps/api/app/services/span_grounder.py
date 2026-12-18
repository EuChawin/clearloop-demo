"""Deterministic verbatim character-span grounding verifier."""

from dataclasses import dataclass
import re

from app.services.llm_adapter import RawExtractionPayload


@dataclass(slots=True)
class SpanGroundingResult:
    """Character-offset verification output anchored to normalized report_text."""

    status: str  # VERIFIED_EXACT | FAILED_MISMATCH | MISSING_QUOTE | NOT_APPLICABLE
    verbatim_quote: str | None = None
    quote_start_char: int | None = None
    quote_end_char: int | None = None
    timeframe_quote: str | None = None
    timeframe_start_char: int | None = None
    timeframe_end_char: int | None = None


def _locate_unique_span(report_text: str, candidate: str) -> tuple[str, int, int] | None:
    """Find an exact or whitespace-normalized unique span in report_text."""
    exact_count = report_text.count(candidate)
    if exact_count == 1:
        start = report_text.index(candidate)
        end = start + len(candidate)
        return report_text[start:end], start, end

    if exact_count > 1:
        return None

    parts = [re.escape(token) for token in candidate.split()]
    if not parts:
        return None
    pattern = re.compile(r"\s+".join(parts))
    matches = list(pattern.finditer(report_text))
    if len(matches) == 1:
        m = matches[0]
        return report_text[m.start() : m.end()], m.start(), m.end()

    return None


def ground_extraction(
    report_text: str, payload: RawExtractionPayload | None
) -> SpanGroundingResult:
    """Verify AI-extracted quote against exact UTF-8 character offsets in report_text."""
    if payload is None or not payload.actionable_finding_present:
        return SpanGroundingResult(status="NOT_APPLICABLE")

    if not payload.verbatim_quote or not payload.verbatim_quote.strip():
        return SpanGroundingResult(status="MISSING_QUOTE")

    located_main = _locate_unique_span(report_text, payload.verbatim_quote.strip())
    if located_main is None:
        return SpanGroundingResult(
            status="FAILED_MISMATCH",
            verbatim_quote=payload.verbatim_quote,
        )

    grounded_quote, start_char, end_char = located_main

    tf_quote: str | None = None
    tf_start: int | None = None
    tf_end: int | None = None
    if payload.timeframe_quote and payload.timeframe_quote.strip():
        located_tf = _locate_unique_span(report_text, payload.timeframe_quote.strip())
        if located_tf is not None:
            tf_quote, tf_start, tf_end = located_tf

    return SpanGroundingResult(
        status="VERIFIED_EXACT",
        verbatim_quote=grounded_quote,
        quote_start_char=start_char,
        quote_end_char=end_char,
        timeframe_quote=tf_quote,
        timeframe_start_char=tf_start,
        timeframe_end_char=tf_end,
    )
