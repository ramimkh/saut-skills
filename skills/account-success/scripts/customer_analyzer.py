#!/usr/bin/env python3
"""customer_analyzer.py — multi-dimensional customer portfolio analysis.

Three jobs in one CLI tool:
  - health:    multi-dimensional health scoring (Green/Yellow/Red classification)
  - churn:     behavioral churn risk scoring (Critical/High/Medium/Low tiers)
  - expansion: identify upsell/cross-sell/expansion opportunities, ranked
  - all:       run all three jobs

Stdlib only.

Usage:
    python customer_analyzer.py customer_data.json --job health
    python customer_analyzer.py customer_data.json --job churn --format json
    python customer_analyzer.py customer_data.json --job expansion
    python customer_analyzer.py customer_data.json --job all
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


# ============================================================
# Health scoring
# ============================================================

HEALTH_WEIGHTS = {
    "usage": 0.30,
    "engagement": 0.25,
    "support": 0.20,
    "relationship": 0.25,
}


def score_dimension_0_to_100(data: dict[str, float], dimension: str) -> float:
    """Score one dimension on a 0-100 scale. Returns 0 if data is missing."""
    if not data:
        return 0.0

    if dimension == "usage":
        # Higher login_frequency, feature_adoption, dau_mau is better
        login_norm = min(data.get("login_frequency", 0) / 20.0, 1.0) * 100
        adoption_norm = min(data.get("feature_adoption", 0), 1.0) * 100
        dau_mau_norm = min(data.get("dau_mau_ratio", 0), 1.0) * 100
        return (login_norm + adoption_norm + dau_mau_norm) / 3

    if dimension == "engagement":
        # NPS and CSAT: higher = better. Ticket volume: moderate = better
        nps = data.get("nps_score", 0)
        nps_norm = ((nps + 100) / 200) * 100  # NPS is -100 to +100
        csat = data.get("csat_score", 0)
        csat_norm = csat * 20 if csat <= 5 else csat  # 1-5 scale → 0-100
        meeting = min(data.get("meeting_attendance", 0), 1.0) * 100
        return (nps_norm + csat_norm + meeting) / 3

    if dimension == "support":
        # Lower open tickets, escalations, resolution time = better
        open_tickets = data.get("open_tickets", 0)
        open_norm = max(0, 100 - open_tickets * 10)
        escalation_rate = data.get("escalation_rate", 0)
        escalation_norm = max(0, 100 - escalation_rate * 100)
        avg_res = data.get("avg_resolution_hours", 0)
        res_norm = max(0, 100 - avg_res * 2)
        return (open_norm + escalation_norm + res_norm) / 3

    if dimension == "relationship":
        sponsor = min(data.get("executive_sponsor_engagement", 0), 1.0) * 100
        threading = min(data.get("multi_threading_depth", 0) / 5.0, 1.0) * 100
        sentiment = data.get("renewal_sentiment", 0.5)
        sentiment_norm = sentiment * 100
        return (sponsor + threading + sentiment_norm) / 3

    return 0.0


def classify_health(score: float) -> str:
    if score >= 75:
        return "Green"
    if score >= 50:
        return "Yellow"
    return "Red"


def run_health(customers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    results = []
    for c in customers:
        dim_scores = {
            d: score_dimension_0_to_100(c.get(d, {}), d) for d in HEALTH_WEIGHTS
        }
        total = sum(dim_scores[d] * HEALTH_WEIGHTS[d] for d in HEALTH_WEIGHTS)
        prev_total = None
        if "previous_period" in c and isinstance(c["previous_period"], dict):
            prev_dims = {
                d: score_dimension_0_to_100(c["previous_period"].get(d, {}), d)
                for d in HEALTH_WEIGHTS
            }
            prev_total = sum(prev_dims[d] * HEALTH_WEIGHTS[d] for d in HEALTH_WEIGHTS)
        trend = (total - prev_total) if prev_total is not None else None
        results.append(
            {
                "customer_id": c.get("customer_id"),
                "name": c.get("name"),
                "segment": c.get("segment"),
                "arr": c.get("arr"),
                "dimension_scores": {k: round(v, 1) for k, v in dim_scores.items()},
                "health_score": round(total, 1),
                "classification": classify_health(total),
                "trend": round(trend, 1) if trend is not None else None,
            }
        )
    return results


# ============================================================
# Churn risk scoring
# ============================================================

CHURN_WEIGHTS = {
    "usage_decline": 0.30,
    "engagement_drop": 0.25,
    "support_issues": 0.20,
    "relationship_signals": 0.15,
    "commercial_factors": 0.10,
}


def score_churn_signal_0_to_100(data: dict[str, float], signal: str) -> float:
    if not data:
        return 0.0
    if signal == "usage_decline":
        login_drop = data.get("login_drop_pct", 0)
        feature_drop = data.get("feature_adoption_change_pct", 0) * -1
        dau_drop = data.get("dau_mau_change_pct", 0) * -1
        avg = (login_drop + feature_drop + dau_drop) / 3
        return min(max(avg, 0), 100)
    if signal == "engagement_drop":
        meetings_cancelled = data.get("meetings_cancelled_pct", 0)
        response_delay = data.get("response_time_increase_pct", 0)
        nps_drop = data.get("nps_change", 0) * -2.5
        avg = (meetings_cancelled + response_delay + max(nps_drop, 0)) / 3
        return min(max(avg, 0), 100)
    if signal == "support_issues":
        escalations = data.get("open_escalations", 0) * 25
        unresolved_critical = data.get("unresolved_critical", 0) * 30
        sat_drop = max(0, data.get("satisfaction_change_pct", 0) * -1)
        avg = (escalations + unresolved_critical + sat_drop) / 3
        return min(max(avg, 0), 100)
    if signal == "relationship_signals":
        score = 0.0
        if data.get("champion_left"):
            score += 50
        if data.get("sponsor_change"):
            score += 30
        if data.get("competitor_mentioned"):
            score += 20
        return min(score, 100)
    if signal == "commercial_factors":
        score = 0.0
        if data.get("pricing_complaints"):
            score += 40
        if data.get("budget_cuts"):
            score += 40
        if data.get("contract_type") == "month-to-month":
            score += 20
        return min(score, 100)
    return 0.0


def classify_churn(score: float) -> str:
    if score >= 80:
        return "Critical"
    if score >= 60:
        return "High"
    if score >= 40:
        return "Medium"
    return "Low"


def run_churn(customers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    results = []
    for c in customers:
        signal_scores = {
            s: score_churn_signal_0_to_100(c.get(s, {}), s) for s in CHURN_WEIGHTS
        }
        total = sum(signal_scores[s] * CHURN_WEIGHTS[s] for s in CHURN_WEIGHTS)
        dominant_signal = max(signal_scores.items(), key=lambda kv: kv[1])
        results.append(
            {
                "customer_id": c.get("customer_id"),
                "name": c.get("name"),
                "segment": c.get("segment"),
                "arr": c.get("arr"),
                "contract_end_date": c.get("contract_end_date"),
                "signal_scores": {k: round(v, 1) for k, v in signal_scores.items()},
                "risk_score": round(total, 1),
                "tier": classify_churn(total),
                "dominant_signal": dominant_signal[0],
                "dominant_signal_score": round(dominant_signal[1], 1),
            }
        )
    return results


# ============================================================
# Expansion opportunity
# ============================================================


def score_expansion(c: dict[str, Any]) -> list[dict[str, Any]]:
    """Return ranked list of expansion opportunities for a customer."""
    opps: list[dict[str, Any]] = []
    contract = c.get("contract", {})
    usage = c.get("product_usage", {})
    departments = c.get("departments", {})
    arr = c.get("arr", 0)

    # Seat expansion
    licensed = contract.get("licensed_seats", 0)
    active = contract.get("active_seats", 0)
    if licensed and active / max(licensed, 1) > 0.85:
        # Customer is at 85%+ seat utilization
        additional_seats = max(int(licensed * 0.3), 1)
        seat_arpu = arr / max(licensed, 1)
        opps.append(
            {
                "type": "Seat Expansion",
                "estimated_arr": round(additional_seats * seat_arpu, 2),
                "priority_score": 75,
                "rationale": f"At {active}/{licensed} licensed seats ({active/max(licensed,1):.0%}). Add {additional_seats} seats.",
            }
        )

    # Tier upsell
    tier = contract.get("plan_tier")
    available = contract.get("available_tiers", [])
    if tier and available:
        higher = [t for t in available if t.get("rank", 0) > 0]
        if higher:
            next_tier = min(higher, key=lambda t: t.get("rank", 99))
            tier_delta = next_tier.get("price_uplift_pct", 0.25)
            opps.append(
                {
                    "type": "Tier Upsell",
                    "estimated_arr": round(arr * tier_delta, 2),
                    "priority_score": 65,
                    "rationale": f"Upgrade from {tier} to {next_tier.get('name','next tier')}.",
                }
            )

    # Cross-sell — unadopted modules
    for module, adopted in usage.items():
        if adopted is False or (isinstance(adopted, dict) and not adopted.get("adopted", True)):
            opps.append(
                {
                    "type": "Cross-Sell",
                    "module": module,
                    "estimated_arr": round(arr * 0.15, 2),
                    "priority_score": 55,
                    "rationale": f"{module} module not adopted.",
                }
            )

    # Department expansion
    current_depts = set(departments.get("current", []))
    potential_depts = set(departments.get("potential", []))
    new_depts = potential_depts - current_depts
    for dept in new_depts:
        opps.append(
            {
                "type": "Department Expansion",
                "department": dept,
                "estimated_arr": round(arr * 0.4, 2),
                "priority_score": 60,
                "rationale": f"{dept} identified as potential new buying center.",
            }
        )

    return sorted(opps, key=lambda o: o["estimated_arr"], reverse=True)


def run_expansion(customers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    results = []
    for c in customers:
        opps = score_expansion(c)
        total_arr = sum(o["estimated_arr"] for o in opps)
        results.append(
            {
                "customer_id": c.get("customer_id"),
                "name": c.get("name"),
                "segment": c.get("segment"),
                "current_arr": c.get("arr"),
                "opportunities": opps,
                "total_expansion_arr": round(total_arr, 2),
                "opp_count": len(opps),
            }
        )
    return sorted(results, key=lambda r: r["total_expansion_arr"], reverse=True)


# ============================================================
# Output formatting
# ============================================================


def format_health_text(results: list[dict[str, Any]]) -> str:
    lines = ["=" * 60, "CUSTOMER HEALTH SCORES", "=" * 60, ""]
    counts = {"Green": 0, "Yellow": 0, "Red": 0}
    for r in results:
        counts[r["classification"]] += 1
    lines.append(f"Portfolio summary: Green: {counts['Green']}  Yellow: {counts['Yellow']}  Red: {counts['Red']}")
    lines.append("")
    for r in sorted(results, key=lambda x: x["health_score"]):
        trend_str = f"  trend: {r['trend']:+.1f}" if r["trend"] is not None else ""
        lines.append(f"[{r['classification']}] {r['name']:<30} score: {r['health_score']:5.1f}{trend_str}")
        dims = r["dimension_scores"]
        lines.append(f"    usage: {dims['usage']:.0f}  engagement: {dims['engagement']:.0f}  support: {dims['support']:.0f}  relationship: {dims['relationship']:.0f}")
    return "\n".join(lines)


def format_churn_text(results: list[dict[str, Any]]) -> str:
    lines = ["=" * 60, "CHURN RISK ANALYSIS", "=" * 60, ""]
    tiers = {"Critical": [], "High": [], "Medium": [], "Low": []}
    for r in results:
        tiers[r["tier"]].append(r)
    for tier in ["Critical", "High", "Medium", "Low"]:
        lines.append(f"\n{tier} risk ({len(tiers[tier])}):")
        for r in sorted(tiers[tier], key=lambda x: -x["risk_score"]):
            lines.append(
                f"  {r['name']:<30} score: {r['risk_score']:5.1f}  dominant: {r['dominant_signal']}  ARR: ${r['arr']:,}"
            )
    return "\n".join(lines)


def format_expansion_text(results: list[dict[str, Any]]) -> str:
    lines = ["=" * 60, "EXPANSION OPPORTUNITIES", "=" * 60, ""]
    total = sum(r["total_expansion_arr"] for r in results)
    lines.append(f"Total expansion ARR across portfolio: ${total:,.2f}")
    lines.append("")
    for r in results[:10]:
        if not r["opportunities"]:
            continue
        lines.append(f"\n{r['name']} (current ARR: ${r['current_arr']:,})")
        for opp in r["opportunities"]:
            lines.append(f"  → {opp['type']:<24} +${opp['estimated_arr']:>10,.0f}  | {opp['rationale']}")
    return "\n".join(lines)


# ============================================================
# CLI
# ============================================================


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Customer portfolio analysis: health, churn, expansion."
    )
    parser.add_argument("data", help="Path to customer data JSON")
    parser.add_argument(
        "--job",
        choices=["health", "churn", "expansion", "all"],
        default="all",
        help="Which analysis to run (default: all)",
    )
    parser.add_argument("--format", choices=["text", "json"], default="text")

    args = parser.parse_args()

    path = Path(args.data).expanduser()
    if not path.exists():
        print(f"Error: data file not found: {args.data}", file=sys.stderr)
        return 2

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Error: invalid JSON: {e}", file=sys.stderr)
        return 2

    customers = data.get("customers", []) if isinstance(data, dict) else data
    if not customers:
        print("Error: no customers found in input", file=sys.stderr)
        return 2

    output: dict[str, Any] = {}
    if args.job in ("health", "all"):
        output["health"] = run_health(customers)
    if args.job in ("churn", "all"):
        output["churn"] = run_churn(customers)
    if args.job in ("expansion", "all"):
        output["expansion"] = run_expansion(customers)

    if args.format == "json":
        print(json.dumps(output, indent=2))
    else:
        if "health" in output:
            print(format_health_text(output["health"]))
            print()
        if "churn" in output:
            print(format_churn_text(output["churn"]))
            print()
        if "expansion" in output:
            print(format_expansion_text(output["expansion"]))
            print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
