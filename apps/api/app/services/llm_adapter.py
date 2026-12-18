"""Pluggable radiology follow-up extraction adapters (deterministic fixture + local Ollama)."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
import json
import re
import time
from typing import Any, Literal

import httpx
from pydantic import BaseModel, Field, ValidationError

from app.config import settings

PROMPT_VERSION = "v1.0-usecase-a"

SYSTEM_PROMPT = """You extract follow-up recommendations ONLY from signed radiology reports.
Return strict JSON matching the schema with keys:
actionable_finding_present (bool),
finding_summary (string|null),
finding_category ("pulmonary_nodule"|"lung_mass"|"presumptive_tb"|"pleural_effusion"|"incidental_abdominal"|"vascular_aneurysm"|"other_actionable"|"none"),
anatomical_site (string|null),
recommended_action (string|null),
quoted_timeframe_text (string|null),
parsed_interval_days (int|null),
certainty ("definite"|"hedged_uncertain"|"negated"|"unknown"),
prior_comparison ("new"|"worsening"|"stable"|"resolved"|"not_mentioned"),
verbatim_quote (string|null — MUST be an exact character-for-character substring from the report),
timeframe_quote (string|null — exact substring if timeframe stated),
ai_confidence (float 0.0-1.0).
Never invent findings, advice, or timeframes not written in the report."""


class RawExtractionPayload(BaseModel):
    """Constrained JSON payload emitted by extraction adapters."""

    actionable_finding_present: bool
    finding_summary: str | None = None
    finding_category: Literal[
        "pulmonary_nodule",
        "lung_mass",
        "presumptive_tb",
        "pleural_effusion",
        "incidental_abdominal",
        "vascular_aneurysm",
        "other_actionable",
        "none",
    ]
    anatomical_site: str | None = None
    recommended_action: str | None = None
    quoted_timeframe_text: str | None = None
    parsed_interval_days: int | None = Field(default=None, ge=0, le=3650)
    certainty: Literal["definite", "hedged_uncertain", "negated", "unknown"]
    prior_comparison: Literal["new", "worsening", "stable", "resolved", "not_mentioned"]
    verbatim_quote: str | None = None
    timeframe_quote: str | None = None
    ai_confidence: float = Field(ge=0.0, le=1.0)


@dataclass(slots=True)
class AdapterResult:
    """Result container returned by an extraction adapter."""

    payload: RawExtractionPayload | None
    raw_json: dict[str, Any]
    parse_error: str | None
    model_provider: str
    model_name: str
    prompt_version: str
    latency_ms: int


class BaseExtractorAdapter(ABC):
    """Abstract base class for report extraction adapters."""

    @abstractmethod
    def extract(self, report_text: str, modality: str, language: str) -> AdapterResult:
        """Extract structured finding and follow-up recommendation candidate."""


TIMEFRAME_PATTERNS: list[tuple[re.Pattern[str], int]] = [
    (re.compile(r"(\d+)\s*(?:days?|วัน)\b", re.IGNORECASE), 1),
    (re.compile(r"(\d+)\s*(?:weeks?|wks?|สัปดาห์)\b", re.IGNORECASE), 7),
    (re.compile(r"(\d+)\s*(?:months?|mos?|mo\b|เดือน)", re.IGNORECASE), 30),
    (re.compile(r"(\d+)\s*(?:years?|yrs?|ปี)\b", re.IGNORECASE), 365),
]

RECOMMENDATION_CUES = (
    "recommend",
    "follow up",
    "follow-up",
    "repeat",
    "advise",
    "biopsy",
    "correlate",
    "แนะนำ",
    "นัดติดตาม",
    "ตรวจซ้ำ",
    "ส่งเสมหะ",
)

NEGATIVE_FOLLOWUP_CUES = (
    "no follow-up",
    "no follow up",
    "no further follow",
    "no imaging follow",
    "not needed",
    "ไม่ต้องติดตาม",
    "ไม่ต้องนัดติดตาม",
    "ไม่ต้องตรวจติดตาม",
)

HEDGE_CUES = (
    "cannot rule out",
    "cannot exclude",
    "suspicious",
    "possible",
    "indeterminate",
    "สงสัย",
    "อาจ",
)

SITE_PATTERNS = ("RUL", "RML", "RLL", "LUL", "LLL", "ปอดขวาบน", "ปอดซ้ายบน", "ปอดขวาล่าง", "ปอดซ้ายล่าง")


def _extract_timeframe(text: str) -> tuple[str | None, int | None]:
    for pattern, multiplier in TIMEFRAME_PATTERNS:
        match = pattern.search(text)
        if match:
            value = int(match.group(1))
            return match.group(0), value * multiplier
    return None, None


class DeterministicFixtureExtractor(BaseExtractorAdapter):
    """Offline rule-based fixture extractor for zero-dependency synthetic testing."""

    def extract(self, report_text: str, modality: str, language: str) -> AdapterResult:
        started = time.perf_counter()
        segments = [seg.strip() for seg in re.split(r"(?<=[.!?])\s+|\n+", report_text) if seg.strip()]

        action_segments = [
            seg
            for seg in segments
            if any(cue in seg.lower() for cue in RECOMMENDATION_CUES)
            and not any(neg in seg.lower() for neg in NEGATIVE_FOLLOWUP_CUES)
        ]

        if not action_segments:
            lower_all = report_text.lower()
            prior = "stable" if ("stable" in lower_all or "unchanged" in lower_all or "คงเดิม" in lower_all) else "not_mentioned"
            payload = RawExtractionPayload(
                actionable_finding_present=False,
                finding_summary="No actionable finding requiring follow-up documented.",
                finding_category="none",
                anatomical_site=None,
                recommended_action=None,
                quoted_timeframe_text=None,
                parsed_interval_days=None,
                certainty="negated",
                prior_comparison=prior,
                verbatim_quote=None,
                timeframe_quote=None,
                ai_confidence=0.94,
            )
            elapsed_ms = int((time.perf_counter() - started) * 1000)
            return AdapterResult(
                payload=payload,
                raw_json=payload.model_dump(),
                parse_error=None,
                model_provider="deterministic_fixture",
                model_name="fixture-v1",
                prompt_version=PROMPT_VERSION,
                latency_ms=elapsed_ms,
            )

        quote = action_segments[0]
        lower_quote = quote.lower()
        lower_context = report_text.lower()

        if any(k in lower_quote for k in ("tb", "วัณโรค", "afb", "genexpert")) or (
            any(k in lower_context for k in ("tb", "วัณโรค", "afb", "genexpert"))
        ):
            category = "presumptive_tb"
            summary = "Presumptive TB / infectious chest abnormality requiring follow-up"
            action = "Sputum AFB/GeneXpert workup and clinical review"
        elif any(k in lower_context for k in ("nodule", "จุดผิดปกติ", "จุดในปอด")):
            category = "pulmonary_nodule"
            summary = "Pulmonary nodule requiring interval surveillance"
            action = "Follow-up chest imaging per report recommendation"
        elif any(k in lower_context for k in ("mass", "neoplasm", "ก้อน")):
            category = "lung_mass"
            summary = "Suspicious thoracic/pulmonary lesion documented"
            action = "Diagnostic CT/tissue correlation as recommended"
        elif any(k in lower_context for k in ("effusion", "น้ำในเยื่อหุ้มปอด")):
            category = "pleural_effusion"
            summary = "Pleural effusion noted with recommended follow-up"
            action = "Clinical correlation and repeat imaging"
        else:
            category = "other_actionable"
            summary = "Actionable imaging finding with follow-up recommendation"
            action = "Clinician review and recommended follow-up"

        site = next((s for s in SITE_PATTERNS if s.lower() in lower_context), None)
        tf_quote, interval_days = _extract_timeframe(quote)
        certainty: Literal["definite", "hedged_uncertain", "negated", "unknown"] = (
            "hedged_uncertain" if any(h in lower_context for h in HEDGE_CUES) else "definite"
        )
        prior_comp: Literal["new", "worsening", "stable", "resolved", "not_mentioned"] = (
            "new" if "new" in lower_quote or "ใหม่" in lower_quote else "not_mentioned"
        )

        payload = RawExtractionPayload(
            actionable_finding_present=True,
            finding_summary=summary,
            finding_category=category,
            anatomical_site=site,
            recommended_action=action,
            quoted_timeframe_text=tf_quote,
            parsed_interval_days=interval_days,
            certainty=certainty,
            prior_comparison=prior_comp,
            verbatim_quote=quote,
            timeframe_quote=tf_quote,
            ai_confidence=0.91,
        )
        elapsed_ms = int((time.perf_counter() - started) * 1000)
        return AdapterResult(
            payload=payload,
            raw_json=payload.model_dump(),
            parse_error=None,
            model_provider="deterministic_fixture",
            model_name="fixture-v1",
            prompt_version=PROMPT_VERSION,
            latency_ms=elapsed_ms,
        )


class OllamaExtractorAdapter(BaseExtractorAdapter):
    """Local Ollama adapter configured for strict JSON output."""

    def __init__(self, base_url: str, model_name: str, timeout_seconds: float = 30.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.model_name = model_name
        self.timeout_seconds = timeout_seconds

    def extract(self, report_text: str, modality: str, language: str) -> AdapterResult:
        started = time.perf_counter()
        raw_json: dict[str, Any] = {}
        try:
            response = httpx.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model_name,
                    "format": "json",
                    "stream": False,
                    "options": {"temperature": 0.0},
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {
                            "role": "user",
                            "content": (
                                f"Modality: {modality}\nLanguage: {language}\n"
                                f"Report:\n{report_text}"
                            ),
                        },
                    ],
                },
                timeout=self.timeout_seconds,
            )
            response.raise_for_status()
            body = response.json()
            content = body.get("message", {}).get("content", "")
            raw_json = json.loads(content)
            payload = RawExtractionPayload.model_validate(raw_json)
            elapsed_ms = int((time.perf_counter() - started) * 1000)
            return AdapterResult(
                payload=payload,
                raw_json=raw_json,
                parse_error=None,
                model_provider="ollama_local",
                model_name=self.model_name,
                prompt_version=PROMPT_VERSION,
                latency_ms=elapsed_ms,
            )
        except (httpx.HTTPError, json.JSONDecodeError, ValidationError, TypeError) as exc:
            elapsed_ms = int((time.perf_counter() - started) * 1000)
            return AdapterResult(
                payload=None,
                raw_json=raw_json if raw_json else {"error": str(exc)},
                parse_error=str(exc),
                model_provider="ollama_local",
                model_name=self.model_name,
                prompt_version=PROMPT_VERSION,
                latency_ms=elapsed_ms,
            )


def get_extractor_adapter() -> BaseExtractorAdapter:
    """Resolve the active extractor adapter from settings."""
    provider = settings.llm_provider.strip().lower()
    if provider == "ollama":
        return OllamaExtractorAdapter(
            base_url=settings.ollama_base_url,
            model_name=settings.ollama_model,
        )
    return DeterministicFixtureExtractor()
