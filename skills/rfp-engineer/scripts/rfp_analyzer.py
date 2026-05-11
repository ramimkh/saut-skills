#!/usr/bin/env python3
"""rfp_analyzer.py — score RFP/RFI coverage, identify gaps, recommend bid/no-bid.

Reads an RFP data JSON file with requirements. Each requirement has a priority
(must-have / should-have / nice-to-have) and a coverage classification
(full / partial / planned / gap). Computes weighted coverage, lists must-have
gaps, and returns a bid/no-bid recommendation.

Stdlib only.

Usage:
    python rfp_analyzer.py rfp_data.json
    python rfp_analyzer.py rfp_data.json --format json
    python rfp_analyzer.py rfp_data.json --threshold 0.65
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


# Coverage classification → score
COVERAGE_SCORES: dict[str, float] = {
    "full": 1.0,
    "partial": 0.5,
    "planned": 0.25,
    "gap": 0.0,
}

# Priority → weight
PRIORITY_WEIGHTS: dict[str, float] = {
    "must-have": 3.0,
    "should-have": 2.0,
    "nice-to-have": 1.0,
}

# Default bid thresholds
DEFAULT_BID_THRESHOLD = 0.70
DEFAULT_CONDITIONAL_THRESHOLD = 0.50
DEFAULT_MAX_MUST_HAVE_GAPS = 3


def load_rfp_data(filepath: str) -> dict[str, Any]:
    """Load and parse RFP data JSON file."""
    path = Path(filepath).expanduser()
    if not path.exists():
        raise FileNotFoundError(f"RFP data file not found: {filepath}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {filepath}: {e}") from e


def normalize_requirement(req: dict[str, Any]) -> dict[str, Any]:
    """Normalize a requirement dict — lowercase priority/coverage, fill defaults."""
    priority = str(req.get("priority", "nice-to-have")).lower().strip()
    coverage = str(req.get("coverage", "gap")).lower().strip()
    if priority not in PRIORITY_WEIGHTS:
        priority = "nice-to-have"
    if coverage not in COVERAGE_SCORES:
        coverage = "gap"
    return {
        "id": req.get("id", "?"),
        "text": req.get("text", req.get("requirement", "")),
        "priority": priority,
        "coverage": coverage,
        "notes": req.get("notes", ""),
    }


def score_requirements(requirements: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute weighted coverage score and category breakdown."""
    if not requirements:
        return {
            "weighted_score": 0.0,
            "weighted_max": 0.0,
            "coverage_ratio": 0.0,
            "by_priority": {},
            "by_coverage": {},
            "must_have_gaps": [],
        }

    weighted_score = 0.0
    weighted_max = 0.0
    by_priority: dict[str, dict[str, int]] = {}
    by_coverage: dict[str, int] = {c: 0 for c in COVERAGE_SCORES}
    must_have_gaps: list[dict[str, Any]] = []

    for req in requirements:
        weight = PRIORITY_WEIGHTS[req["priority"]]
        cov_score = COVERAGE_SCORES[req["coverage"]]
        weighted_score += weight * cov_score
        weighted_max += weight

        by_priority.setdefault(req["priority"], {"count": 0, "covered": 0.0})
        by_priority[req["priority"]]["count"] += 1
        by_priority[req["priority"]]["covered"] += cov_score

        by_coverage[req["coverage"]] += 1

        if req["priority"] == "must-have" and req["coverage"] == "gap":
            must_have_gaps.append(req)

    coverage_ratio = weighted_score / weighted_max if weighted_max > 0 else 0.0

    return {
        "weighted_score": round(weighted_score, 2),
        "weighted_max": round(weighted_max, 2),
        "coverage_ratio": round(coverage_ratio, 4),
        "by_priority": by_priority,
        "by_coverage": by_coverage,
        "must_have_gaps": must_have_gaps,
    }


def recommend_bid(
    coverage_ratio: float,
    must_have_gap_count: int,
    bid_threshold: float,
    conditional_threshold: float,
    max_must_have_gaps: int,
) -> tuple[str, str]:
    """Return (recommendation, rationale)."""
    if coverage_ratio >= bid_threshold and must_have_gap_count <= max_must_have_gaps:
        return (
            "BID",
            f"Coverage {coverage_ratio:.0%} ≥ {bid_threshold:.0%} threshold and must-have gaps ({must_have_gap_count}) within tolerance ({max_must_have_gaps}).",
        )
    if coverage_ratio < conditional_threshold or must_have_gap_count > max_must_have_gaps:
        return (
            "NO-BID",
            f"Coverage {coverage_ratio:.0%} below {conditional_threshold:.0%} threshold OR must-have gaps ({must_have_gap_count}) exceed tolerance ({max_must_have_gaps}). Recommend declining or escalating.",
        )
    return (
        "CONDITIONAL BID",
        f"Coverage {coverage_ratio:.0%} between {conditional_threshold:.0%}–{bid_threshold:.0%} OR borderline must-have gaps. Document what would need to change to make this winnable before proceeding.",
    )


def format_text(result: dict[str, Any]) -> str:
    """Human-readable output."""
    lines = []
    lines.append("=" * 60)
    lines.append(f"RFP COVERAGE ANALYSIS")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"Recommendation: {result['recommendation']}")
    lines.append(f"Rationale: {result['rationale']}")
    lines.append("")
    lines.append(f"Weighted coverage: {result['weighted_score']} / {result['weighted_max']} ({result['coverage_ratio']:.1%})")
    lines.append("")
    lines.append("By priority:")
    for prio in ["must-have", "should-have", "nice-to-have"]:
        if prio in result["by_priority"]:
            data = result["by_priority"][prio]
            avg = data["covered"] / data["count"] if data["count"] else 0
            lines.append(f"  {prio.ljust(14)} count: {data['count']:3}   avg coverage: {avg:.1%}")
    lines.append("")
    lines.append("By coverage status:")
    for status in ["full", "partial", "planned", "gap"]:
        count = result["by_coverage"].get(status, 0)
        lines.append(f"  {status.ljust(10)} {count}")
    lines.append("")
    if result["must_have_gaps"]:
        lines.append(f"Must-have GAPS ({len(result['must_have_gaps'])}):")
        for gap in result["must_have_gaps"]:
            lines.append(f"  [{gap['id']}] {gap['text']}")
            if gap.get("notes"):
                lines.append(f"      notes: {gap['notes']}")
    else:
        lines.append("Must-have gaps: NONE")
    lines.append("")
    return "\n".join(lines)


def format_json(result: dict[str, Any]) -> str:
    return json.dumps(result, indent=2)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score RFP/RFI coverage and recommend bid/no-bid."
    )
    parser.add_argument("rfp_data", help="Path to RFP data JSON file")
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=DEFAULT_BID_THRESHOLD,
        help=f"Coverage ratio threshold for BID (default: {DEFAULT_BID_THRESHOLD})",
    )
    parser.add_argument(
        "--conditional-threshold",
        type=float,
        default=DEFAULT_CONDITIONAL_THRESHOLD,
        help=f"Coverage ratio threshold for CONDITIONAL BID (default: {DEFAULT_CONDITIONAL_THRESHOLD})",
    )
    parser.add_argument(
        "--max-must-have-gaps",
        type=int,
        default=DEFAULT_MAX_MUST_HAVE_GAPS,
        help=f"Max must-have gaps for BID (default: {DEFAULT_MAX_MUST_HAVE_GAPS})",
    )

    args = parser.parse_args()

    try:
        data = load_rfp_data(args.rfp_data)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

    raw_requirements = data.get("requirements", [])
    if not raw_requirements:
        print("Error: no requirements found in input data", file=sys.stderr)
        return 2

    requirements = [normalize_requirement(r) for r in raw_requirements]
    scoring = score_requirements(requirements)

    recommendation, rationale = recommend_bid(
        scoring["coverage_ratio"],
        len(scoring["must_have_gaps"]),
        args.threshold,
        args.conditional_threshold,
        args.max_must_have_gaps,
    )

    result = {
        **scoring,
        "recommendation": recommendation,
        "rationale": rationale,
        "rfp_name": data.get("name", "unnamed RFP"),
        "requirement_count": len(requirements),
    }

    if args.format == "json":
        print(format_json(result))
    else:
        print(format_text(result))

    return 0 if recommendation == "BID" else 1


if __name__ == "__main__":
    sys.exit(main())
