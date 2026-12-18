"""Stage 1 Synthetic Technical Evaluation Runner (Stratified EN / TH-EN / TH)."""

from collections import defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
API_ROOT = REPO_ROOT / "apps" / "api"
if str(API_ROOT) not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from app.services.abstention_gate import evaluate_abstention  # noqa: E402
from app.services.llm_adapter import get_extractor_adapter  # noqa: E402
from app.services.preprocessor import normalize_report_text  # noqa: E402
from app.services.span_grounder import ground_extraction  # noqa: E402

DATASET_PATH = REPO_ROOT / "eval" / "datasets" / "clearloop_th_synth_v1.jsonl"
REPORT_PATH = REPO_ROOT / "eval" / "reports" / "latest_eval_report.md"


def run_evaluation() -> dict[str, dict[str, float | int]]:
    """Run extraction, span grounding, and abstention gate per stratum without pooling."""
    adapter = get_extractor_adapter()
    rows = [
        json.loads(line)
        for line in DATASET_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    strata: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        strata[row["stratum"]].append(row)

    results: dict[str, dict[str, float | int]] = {}
    for stratum in ("EN", "TH-EN", "TH"):
        items = strata[stratum]
        tp = fp = fn = tn = 0
        adv_total = adv_fp = 0
        surfaced = exact_matches = abstained = 0

        for item in items:
            text = normalize_report_text(item["report_text"])
            adapter_res = adapter.extract(text, item["modality"], stratum.lower())
            grounding = ground_extraction(text, adapter_res.payload)
            decision = evaluate_abstention(adapter_res, grounding)

            pred_actionable = decision.abstention_status in (
                "ACCEPTED_FOR_REVIEW",
                "ABSTAINED_MANUAL_REVIEW",
            )
            gold_actionable = bool(item["gold_actionable"])

            if decision.abstention_status == "ABSTAINED_MANUAL_REVIEW":
                abstained += 1
            if decision.abstention_status == "ACCEPTED_FOR_REVIEW":
                surfaced += 1
                if (
                    grounding.status == "VERIFIED_EXACT"
                    and grounding.quote_start_char is not None
                    and grounding.quote_end_char is not None
                    and text[grounding.quote_start_char : grounding.quote_end_char]
                    == grounding.verbatim_quote
                ):
                    exact_matches += 1

            if gold_actionable and pred_actionable:
                tp += 1
            elif not gold_actionable and pred_actionable:
                fp += 1
            elif gold_actionable and not pred_actionable:
                fn += 1
            else:
                tn += 1

            if item.get("is_adversarial_control"):
                adv_total += 1
                if pred_actionable:
                    adv_fp += 1

        recall = tp / (tp + fn) if (tp + fn) else 0.0
        precision = tp / (tp + fp) if (tp + fp) else 0.0
        f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
        substr_rate = exact_matches / surfaced if surfaced else 1.0
        adv_fp_rate = adv_fp / adv_total if adv_total else 0.0
        abstention_rate = abstained / len(items) if items else 0.0

        results[stratum] = {
            "total": len(items),
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "tn": tn,
            "recall": round(recall, 4),
            "precision": round(precision, 4),
            "f1": round(f1, 4),
            "exact_substring_rate": round(substr_rate, 4),
            "adversarial_fp_rate": round(adv_fp_rate, 4),
            "abstention_rate": round(abstention_rate, 4),
        }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now(timezone.utc).isoformat()
    lines = [
        "# ClearLoop Stage 1 Synthetic Technical Evaluation Report",
        "",
        f"- **Generated At (UTC):** `{generated_at}`",
        f"- **Dataset:** `eval/datasets/clearloop_th_synth_v1.jsonl` (`N = {len(rows)}` synthetic reports)",
        "- **Disclosure:** Stage 1 Synthetic Technical Benchmark only. Zero real patient data used; synthetic/English benchmarks do **not** validate real hospital Thai-language performance or clinical outcomes.",
        "",
        "| Stratum | N | Recall | Precision | F1 | Exact Substring Rate | Adversarial FP Rate | Abstention Rate |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for stratum in ("EN", "TH-EN", "TH"):
        m = results[stratum]
        lines.append(
            f"| `{stratum}` | {m['total']} | {m['recall']:.1%} | {m['precision']:.1%} | "
            f"{m['f1']:.1%} | {m['exact_substring_rate']:.1%} | "
            f"{m['adversarial_fp_rate']:.1%} | {m['abstention_rate']:.1%} |"
        )
    lines.append("")
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    return results


if __name__ == "__main__":
    summary = run_evaluation()
    print(json.dumps(summary, indent=2))
