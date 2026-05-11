#!/usr/bin/env python3
"""revops_analyzer.py — revenue operations metrics.

Three jobs in one CLI tool:
  - pipeline:  coverage, stage conversion, velocity, deal aging
  - forecast:  MAPE, bias, accuracy trend
  - gtm:       Magic Number, LTV:CAC, CAC payback, burn multiple
  - all:       run all three (if input data supports it)

Stdlib only.

Usage:
    python revops_analyzer.py pipeline_data.json --job pipeline
    python revops_analyzer.py financial_data.json --job forecast
    python revops_analyzer.py financial_data.json --job gtm
    python revops_analyzer.py financial_data.json --job all --format json
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


# ============================================================
# Pipeline analysis
# ============================================================


def run_pipeline(data: dict[str, Any]) -> dict[str, Any]:
    deals = data.get("deals", [])
    quota = data.get("quota", 0)
    historical_avg_age = data.get("historical_avg_age_by_stage", {})

    total_pipeline = sum(d.get("value", 0) for d in deals)
    coverage_ratio = total_pipeline / quota if quota > 0 else 0

    # Stage breakdown
    by_stage: dict[str, dict[str, float]] = {}
    for d in deals:
        stage = d.get("stage", "unknown")
        s = by_stage.setdefault(stage, {"count": 0, "value": 0.0, "ages": []})
        s["count"] += 1
        s["value"] += d.get("value", 0)
        s["ages"].append(d.get("age_days", 0))

    for stage, s in by_stage.items():
        s["avg_age"] = round(sum(s["ages"]) / len(s["ages"]), 1) if s["ages"] else 0
        del s["ages"]
        s["value"] = round(s["value"], 2)

    # Stuck deals (>2x historical average age in current stage)
    stuck = []
    for d in deals:
        stage = d.get("stage", "unknown")
        baseline = historical_avg_age.get(stage, 0)
        if baseline and d.get("age_days", 0) > 2 * baseline:
            stuck.append(
                {
                    "deal_id": d.get("deal_id"),
                    "stage": stage,
                    "value": d.get("value"),
                    "age_days": d.get("age_days"),
                    "baseline_avg": baseline,
                }
            )

    # Single-threaded deals
    single_threaded = [
        {"deal_id": d.get("deal_id"), "value": d.get("value")}
        for d in deals
        if d.get("contact_count", 1) <= 1
    ]
    single_threaded_value = sum(d["value"] or 0 for d in single_threaded)
    single_threaded_pct = (single_threaded_value / total_pipeline * 100) if total_pipeline else 0

    # Sales velocity (simplified): pipeline × win rate ÷ cycle days
    win_rate = data.get("win_rate", 0.25)
    avg_cycle_days = data.get("avg_cycle_days", 90)
    sales_velocity = (total_pipeline * win_rate / avg_cycle_days) if avg_cycle_days else 0

    # Verdict
    verdicts = []
    if coverage_ratio < 3.0:
        verdicts.append(f"Coverage at {coverage_ratio:.1f}x quota — below 3x healthy minimum")
    if single_threaded_pct > 30:
        verdicts.append(f"{single_threaded_pct:.0f}% of pipeline is single-threaded — concentration risk")
    if len(stuck) > 0:
        verdicts.append(f"{len(stuck)} deals are aging >2x historical baseline — likely slipping")

    return {
        "total_pipeline_value": round(total_pipeline, 2),
        "quota": quota,
        "coverage_ratio": round(coverage_ratio, 2),
        "by_stage": by_stage,
        "stuck_deals": stuck,
        "single_threaded_count": len(single_threaded),
        "single_threaded_pct": round(single_threaded_pct, 1),
        "sales_velocity_per_day": round(sales_velocity, 2),
        "verdicts": verdicts,
    }


# ============================================================
# Forecast accuracy
# ============================================================


def run_forecast(data: dict[str, Any]) -> dict[str, Any]:
    periods = data.get("periods", [])
    errors = []
    bias_values = []

    for p in periods:
        actual = p.get("actual", 0)
        forecast = p.get("forecast", 0)
        if actual:
            err = abs(actual - forecast) / actual
            errors.append(err)
            bias_values.append((forecast - actual) / actual)

    if not errors:
        return {
            "error": "No periods with non-zero actuals — cannot compute MAPE",
            "verdicts": ["Cannot compute forecast accuracy with zero actuals"],
        }

    mape = sum(errors) / len(errors)
    bias = sum(bias_values) / len(bias_values) if bias_values else 0

    # Verdict
    verdicts = []
    if mape > 0.20:
        verdicts.append(f"MAPE at {mape:.1%} — forecast is broken; board-level concern")
    elif mape > 0.10:
        verdicts.append(f"MAPE at {mape:.1%} — concerning; investigate per-rep and per-segment")
    elif mape > 0.05:
        verdicts.append(f"MAPE at {mape:.1%} — usable for planning")
    else:
        verdicts.append(f"MAPE at {mape:.1%} — forecast is highly reliable")

    if abs(bias) > 0.10:
        direction = "over-forecasting" if bias > 0 else "under-forecasting"
        verdicts.append(f"Chronic {direction} ({bias:+.1%}) — calibration cycle recommended")

    return {
        "mape": round(mape, 4),
        "mape_pct": round(mape * 100, 2),
        "bias": round(bias, 4),
        "bias_pct": round(bias * 100, 2),
        "bias_direction": "over" if bias > 0.02 else ("under" if bias < -0.02 else "balanced"),
        "period_count": len(periods),
        "verdicts": verdicts,
    }


# ============================================================
# GTM efficiency
# ============================================================


def run_gtm(data: dict[str, Any]) -> dict[str, Any]:
    net_new_arr = data.get("net_new_arr", 0)
    sm_spend = data.get("sm_spend", 0)
    cac = data.get("cac", 0)
    ltv = data.get("ltv", 0)
    gross_margin_pct = data.get("gross_margin_pct", 0.75)
    monthly_recurring_revenue_per_customer = data.get("monthly_arpu", 0)
    net_burn = data.get("net_burn", 0)

    magic_number = (net_new_arr * 4) / sm_spend if sm_spend > 0 else 0
    ltv_cac = ltv / cac if cac > 0 else 0
    cac_payback_months = cac / (monthly_recurring_revenue_per_customer * gross_margin_pct) if monthly_recurring_revenue_per_customer > 0 else 0
    burn_multiple = net_burn / net_new_arr if net_new_arr > 0 else 0

    # Verdict per metric
    verdicts = []
    if magic_number < 0.5:
        verdicts.append(f"Magic Number {magic_number:.2f} — GTM model breaking; board-level issue")
    elif magic_number < 0.75:
        verdicts.append(f"Magic Number {magic_number:.2f} — below healthy 0.75 threshold")
    elif magic_number > 1.0:
        verdicts.append(f"Magic Number {magic_number:.2f} — excellent; consider increasing S&M investment")
    else:
        verdicts.append(f"Magic Number {magic_number:.2f} — healthy range")

    if ltv_cac < 3.0:
        verdicts.append(f"LTV:CAC {ltv_cac:.1f}x — below 3:1 minimum; unit economics weak")
    else:
        verdicts.append(f"LTV:CAC {ltv_cac:.1f}x — within healthy band")

    if cac_payback_months > 24:
        verdicts.append(f"CAC payback {cac_payback_months:.1f} months — too long; cash efficiency concern")
    elif cac_payback_months > 18:
        verdicts.append(f"CAC payback {cac_payback_months:.1f} months — long; monitor closely")
    else:
        verdicts.append(f"CAC payback {cac_payback_months:.1f} months — healthy")

    if burn_multiple > 1.5:
        verdicts.append(f"Burn multiple {burn_multiple:.2f} — burning >1.5x of net new ARR; inefficient")
    elif burn_multiple > 1.0:
        verdicts.append(f"Burn multiple {burn_multiple:.2f} — healthy")
    else:
        verdicts.append(f"Burn multiple {burn_multiple:.2f} — best-in-class efficiency")

    return {
        "magic_number": round(magic_number, 2),
        "ltv_cac": round(ltv_cac, 2),
        "cac_payback_months": round(cac_payback_months, 1),
        "burn_multiple": round(burn_multiple, 2),
        "verdicts": verdicts,
    }


# ============================================================
# Output formatting
# ============================================================


def format_text(output: dict[str, Any]) -> str:
    lines = []
    if "pipeline" in output:
        p = output["pipeline"]
        lines.append("=" * 60)
        lines.append("PIPELINE ANALYSIS")
        lines.append("=" * 60)
        lines.append(f"Total pipeline:    ${p['total_pipeline_value']:,.0f}")
        lines.append(f"Quota:             ${p['quota']:,.0f}")
        lines.append(f"Coverage ratio:    {p['coverage_ratio']:.2f}x")
        lines.append(f"Sales velocity:    ${p['sales_velocity_per_day']:,.0f}/day")
        lines.append(f"Single-threaded:   {p['single_threaded_count']} deals ({p['single_threaded_pct']:.1f}% of value)")
        lines.append(f"Stuck deals:       {len(p['stuck_deals'])} (aging >2x baseline)")
        lines.append("\nBy stage:")
        for stage, s in p["by_stage"].items():
            lines.append(f"  {stage:<20} count: {int(s['count']):3}   value: ${s['value']:>12,.0f}   avg age: {s['avg_age']:.0f}d")
        if p["verdicts"]:
            lines.append("\nVerdicts:")
            for v in p["verdicts"]:
                lines.append(f"  ⚠️  {v}")
        lines.append("")

    if "forecast" in output:
        f = output["forecast"]
        lines.append("=" * 60)
        lines.append("FORECAST ACCURACY")
        lines.append("=" * 60)
        if "error" in f:
            lines.append(f"Error: {f['error']}")
        else:
            lines.append(f"MAPE:              {f['mape_pct']:.2f}%")
            lines.append(f"Bias:              {f['bias_pct']:+.2f}% ({f['bias_direction']})")
            lines.append(f"Periods analyzed:  {f['period_count']}")
        lines.append("\nVerdicts:")
        for v in f["verdicts"]:
            lines.append(f"  • {v}")
        lines.append("")

    if "gtm" in output:
        g = output["gtm"]
        lines.append("=" * 60)
        lines.append("GTM EFFICIENCY")
        lines.append("=" * 60)
        lines.append(f"Magic Number:      {g['magic_number']:.2f}")
        lines.append(f"LTV:CAC:           {g['ltv_cac']:.1f}x")
        lines.append(f"CAC payback:       {g['cac_payback_months']:.1f} months")
        lines.append(f"Burn multiple:     {g['burn_multiple']:.2f}")
        lines.append("\nVerdicts:")
        for v in g["verdicts"]:
            lines.append(f"  • {v}")
        lines.append("")

    return "\n".join(lines)


# ============================================================
# CLI
# ============================================================


def main() -> int:
    parser = argparse.ArgumentParser(description="Revenue operations analyzer.")
    parser.add_argument("data", help="Path to data JSON file")
    parser.add_argument(
        "--job",
        choices=["pipeline", "forecast", "gtm", "all"],
        default="all",
    )
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()

    path = Path(args.data).expanduser()
    if not path.exists():
        print(f"Error: file not found: {args.data}", file=sys.stderr)
        return 2

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Error: invalid JSON: {e}", file=sys.stderr)
        return 2

    output: dict[str, Any] = {}
    if args.job in ("pipeline", "all") and ("deals" in data or "pipeline" in data):
        output["pipeline"] = run_pipeline(data.get("pipeline", data))
    if args.job in ("forecast", "all") and ("periods" in data or "forecast" in data):
        output["forecast"] = run_forecast(data.get("forecast", data))
    if args.job in ("gtm", "all") and ("net_new_arr" in data or "gtm" in data):
        output["gtm"] = run_gtm(data.get("gtm", data))

    if not output:
        print("Error: input data does not contain the expected fields for the requested job", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(output, indent=2))
    else:
        print(format_text(output))

    return 0


if __name__ == "__main__":
    sys.exit(main())
