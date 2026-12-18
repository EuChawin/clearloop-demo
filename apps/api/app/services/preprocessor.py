"""Input Unicode normalization, hashing, and synthetic-mode PHI tripwire."""

import hashlib
import re
import unicodedata

THAI_CITIZEN_ID_DASHED_RE = re.compile(r"(?<!\d)\d-\d{4}-\d{5}-\d{2}-\d(?!\d)")
THAI_CITIZEN_ID_COMPACT_RE = re.compile(r"(?<!\d)\d{13}(?!\d)")
THAI_MOBILE_RE = re.compile(r"(?<!\d)0[689]\d[- ]?\d{3}[- ]?\d{4}(?!\d)")


class PhiDetectedError(ValueError):
    """Raised when synthetic-mode PHI guard detects raw identifier patterns."""

    def __init__(self, findings: list[str]) -> None:
        self.findings = findings
        joined = ", ".join(findings)
        super().__init__(
            f"Potential unredacted identifier detected in synthetic mode ({joined}). "
            "Remove real patient identifiers before importing."
        )


def normalize_report_text(text: str) -> str:
    """Apply NFC Unicode normalization and standardized line endings."""
    normalized = unicodedata.normalize("NFC", text).replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        raise ValueError("Report text cannot be empty.")
    return normalized


def compute_sha256(text: str) -> str:
    """Compute SHA-256 hex digest of UTF-8 report text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_synthetic_phi_tripwire(text: str) -> list[str]:
    """Scan text for high-confidence raw Thai Citizen IDs or mobile numbers."""
    hits: list[str] = []
    if THAI_CITIZEN_ID_DASHED_RE.search(text) or THAI_CITIZEN_ID_COMPACT_RE.search(text):
        hits.append("thai_citizen_id_13_digit")
    if THAI_MOBILE_RE.search(text):
        hits.append("thai_mobile_number")
    return hits
