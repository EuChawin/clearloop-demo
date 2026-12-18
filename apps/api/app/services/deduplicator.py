"""Deterministic 180-day duplicate case detection (never silently auto-drops)."""

from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.case import Case

TOKEN_RE = re.compile(r"[a-z0-9\u0E00-\u0E7F]+", re.IGNORECASE)


@dataclass(slots=True)
class DuplicateMatch:
    """Candidate duplicate case with deterministic similarity score."""

    case: Case
    similarity_score: float


def _as_utc(dt: datetime | None) -> datetime:
    if dt is None:
        return datetime.now(timezone.utc)
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)


def _tokenize(*texts: str | None) -> set[str]:
    tokens: set[str] = set()
    for text in texts:
        if text:
            tokens.update(TOKEN_RE.findall(text.lower()))
    return tokens


def _compute_similarity(current: Case, candidate: Case) -> float:
    score = 0.50  # Verified finding category already matches

    site_a = (current.verified_anatomical_site or "").strip().lower()
    site_b = (candidate.verified_anatomical_site or "").strip().lower()
    distinct_sites = bool(site_a and site_b and site_a != site_b)

    if site_a and site_b and site_a == site_b:
        score += 0.25

    tokens_a = _tokenize(current.verified_finding, current.verified_recommendation)
    tokens_b = _tokenize(candidate.verified_finding, candidate.verified_recommendation)
    if tokens_a and tokens_b:
        union_len = len(tokens_a | tokens_b)
        jaccard = len(tokens_a & tokens_b) / union_len if union_len else 0.0
        score += 0.25 * jaccard

    if distinct_sites:
        score = min(score, 0.70)

    return round(min(score, 1.0), 3)


def find_duplicate_candidates(
    db: Session,
    current_case: Case,
    *,
    lookback_days: int = 180,
) -> list[DuplicateMatch]:
    """Return prior non-dismissed cases sharing patient & category within lookback_days."""
    if not current_case.verified_category:
        return []

    candidates = db.scalars(
        select(Case).where(
            Case.id != current_case.id,
            Case.patient_pseudonym == current_case.patient_pseudonym,
            Case.verified_category == current_case.verified_category,
            Case.status != "DISMISSED_NO_ACTION",
        )
    ).all()

    ref_dt = _as_utc(current_case.created_at)
    matches: list[DuplicateMatch] = []

    for candidate in candidates:
        cand_ref_dt = _as_utc(candidate.completed_at or candidate.created_at)
        age_days = (ref_dt - cand_ref_dt).days
        if age_days > lookback_days:
            continue

        sim = _compute_similarity(current_case, candidate)
        matches.append(DuplicateMatch(case=candidate, similarity_score=sim))

    matches.sort(
        key=lambda m: (-m.similarity_score, _as_utc(m.case.created_at))
    )
    return matches


def flag_duplicates_for_case(
    db: Session,
    current_case: Case,
    *,
    threshold: float = 0.75,
    lookback_days: int = 180,
) -> DuplicateMatch | None:
    """Flag potential duplicate on current_case for human review when score >= threshold."""
    matches = find_duplicate_candidates(db, current_case, lookback_days=lookback_days)
    if matches and matches[0].similarity_score >= threshold:
        best = matches[0]
        current_case.duplicate_flag = True
        current_case.duplicate_of_case_id = best.case.id
        current_case.duplicate_similarity_score = Decimal(f"{best.similarity_score:.3f}")
        return best

    current_case.duplicate_flag = False
    current_case.duplicate_of_case_id = None
    current_case.duplicate_similarity_score = None
    return None
