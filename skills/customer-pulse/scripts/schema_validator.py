#!/usr/bin/env python3
"""schema_validator.py — validate a customer_data.json against the signal schema.

Used by customer-pulse before invoking customer_analyzer.py. Catches schema
errors early so the analyzer doesn't crash on malformed input.

Stdlib only.

Usage:
    python schema_validator.py customer_data.json
    python schema_validator.py customer_data.json --format json
    python schema_validator.py customer_data.json --strict  # fail on warnings
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


REQUIRED_PER_CUSTOMER = ["customer_id", "name", "arr"]

OPTIONAL_TOP_LEVEL_GROUPS = [
    "usage", "engagement", "support", "relationship",
    "previous_period",
    "usage_decline", "engagement_drop", "support_issues",
    "relationship_signals", "commercial_factors",
    "contract", "product_usage", "departments",
]

USAGE_FIELDS = ["login_frequency", "feature_adoption", "dau_mau_ratio"]
ENGAGEMENT_FIELDS = ["support_ticket_volume", "meeting_attendance", "nps_score", "csat_score"]
SUPPORT_FIELDS = ["open_tickets", "escalation_rate", "avg_resolution_hours"]
RELATIONSHIP_FIELDS = ["executive_sponsor_engagement", "multi_threading_depth", "renewal_sentiment"]

NUMERIC_FIELDS_0_TO_1 = [
    "feature_adoption", "dau_mau_ratio", "meeting_attendance",
    "executive_sponsor_engagement", "renewal_sentiment", "escalation_rate",
]

VALID_SEGMENTS = ["Enterprise", "Mid-Market", "SMB"]


def validate_customer(customer: dict[str, Any], index: int) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    prefix = f"customers[{index}]"

    # Required fields
    for field in REQUIRED_PER_CUSTOMER:
        if field not in customer:
            issues.append({"severity": "critical", "category": "missing",
                           "issue": f"{prefix}: missing required field '{field}'"})

    # Type checks for required
    if "arr" in customer and not isinstance(customer["arr"], (int, float)):
        issues.append({"severity": "critical", "category": "type",
                       "issue": f"{prefix}.arr: must be number, got {type(customer['arr']).__name__}"})

    if "name" in customer and not isinstance(customer["name"], str):
        issues.append({"severity": "high", "category": "type",
                       "issue": f"{prefix}.name: must be string"})

    # Segment value check
    if "segment" in customer:
        if customer["segment"] not in VALID_SEGMENTS:
            issues.append({"severity": "warn", "category": "value",
                           "issue": f"{prefix}.segment: '{customer['segment']}' not in {VALID_SEGMENTS}"})

    # Check 0.0-1.0 fields are in range
    def walk_dict(d: dict[str, Any], path: str) -> None:
        for k, v in d.items():
            current_path = f"{path}.{k}"
            if isinstance(v, dict):
                walk_dict(v, current_path)
            elif isinstance(v, (int, float)) and k in NUMERIC_FIELDS_0_TO_1:
                if v < 0 or v > 1:
                    issues.append({
                        "severity": "warn", "category": "range",
                        "issue": f"{prefix}.{current_path.lstrip('.')}: value {v} should be in 0.0–1.0 range"
                    })

    walk_dict(customer, "")

    # NPS check (allowed -100 to +100)
    nps = customer.get("engagement", {}).get("nps_score") if isinstance(customer.get("engagement"), dict) else None
    if nps is not None:
        if not isinstance(nps, (int, float)):
            issues.append({"severity": "high", "category": "type",
                           "issue": f"{prefix}.engagement.nps_score: must be number"})
        elif nps < -100 or nps > 100:
            issues.append({"severity": "warn", "category": "range",
                           "issue": f"{prefix}.engagement.nps_score: {nps} outside -100 to +100"})

    # CSAT check (1-5 typical, 0-100 also acceptable)
    csat = customer.get("engagement", {}).get("csat_score") if isinstance(customer.get("engagement"), dict) else None
    if csat is not None:
        if not isinstance(csat, (int, float)):
            issues.append({"severity": "high", "category": "type",
                           "issue": f"{prefix}.engagement.csat_score: must be number"})

    # At least one signal group present
    signal_groups_present = [g for g in OPTIONAL_TOP_LEVEL_GROUPS if g in customer]
    if not signal_groups_present:
        issues.append({"severity": "high", "category": "completeness",
                       "issue": f"{prefix}: no signal groups present — health/churn/expansion all will be 0"})

    # Contract date format check
    if "contract_end_date" in customer:
        date_str = customer["contract_end_date"]
        if not isinstance(date_str, str):
            issues.append({"severity": "high", "category": "type",
                           "issue": f"{prefix}.contract_end_date: must be string"})
        elif not _looks_like_date(date_str):
            issues.append({"severity": "warn", "category": "format",
                           "issue": f"{prefix}.contract_end_date: '{date_str}' should be YYYY-MM-DD"})

    return issues


def _looks_like_date(s: str) -> bool:
    if len(s) != 10:
        return False
    parts = s.split("-")
    if len(parts) != 3:
        return False
    return all(p.isdigit() for p in parts) and len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2


def validate_root(data: Any) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    if not isinstance(data, dict):
        if isinstance(data, list):
            issues.append({"severity": "info", "category": "structure",
                           "issue": "input is a bare array — recommend wrapping in {'customers': [...]} for consistency"})
        else:
            issues.append({"severity": "critical", "category": "structure",
                           "issue": "root must be object or array"})
    elif "customers" not in data:
        if not isinstance(data, list):
            issues.append({"severity": "critical", "category": "structure",
                           "issue": "root object missing 'customers' field"})
    return issues


def format_text(issues: list[dict[str, Any]], stats: dict[str, Any]) -> str:
    lines = [
        "=" * 60,
        "CUSTOMER DATA SCHEMA VALIDATION",
        "=" * 60,
        f"Customers validated: {stats['customer_count']}",
        "",
    ]
    if not issues:
        lines.append("✅ PASS — schema valid; safe to feed to customer_analyzer.py")
        return "\n".join(lines)

    by_severity = {"critical": [], "high": [], "warn": [], "info": []}
    for f in issues:
        by_severity[f["severity"]].append(f)

    critical_count = len(by_severity["critical"])
    high_count = len(by_severity["high"])

    if critical_count > 0:
        lines.append(f"❌ FAIL — {critical_count} critical issue(s); analyzer will likely crash")
    elif high_count > 0:
        lines.append(f"⚠️  ISSUES — {len(issues)} issue(s); analyzer will run but results may be incomplete")
    else:
        lines.append(f"ℹ  INFO — {len(issues)} non-blocking issue(s)")

    for sev_label, marker in [("critical", "❌ CRITICAL"), ("high", "⚠️  HIGH"),
                              ("warn", "⚠️  WARN"), ("info", "ℹ  INFO")]:
        items = by_severity[sev_label]
        if not items:
            continue
        lines.append(f"\n{marker} ({len(items)}):")
        for f in items:
            lines.append(f"  [{f['category']}] {f['issue']}")
    return "\n".join(lines)


def format_json(issues: list[dict[str, Any]], stats: dict[str, Any]) -> str:
    critical = sum(1 for i in issues if i["severity"] == "critical")
    return json.dumps({
        "status": "FAIL" if critical > 0 else ("WARN" if issues else "PASS"),
        "stats": stats,
        "issue_count": len(issues),
        "critical_count": critical,
        "issues": issues,
    }, indent=2)


def main() -> int:
    p = argparse.ArgumentParser(description="Validate customer_data.json against signal schema.")
    p.add_argument("data", help="Path to customer data JSON")
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.add_argument("--strict", action="store_true",
                   help="Fail (exit 1) on any issue, not just critical")
    args = p.parse_args()

    path = Path(args.data).expanduser()
    if not path.exists():
        print(f"Error: file not found: {args.data}", file=sys.stderr)
        return 2

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Error: invalid JSON: {e}", file=sys.stderr)
        return 2

    issues = validate_root(data)
    customers = data.get("customers", []) if isinstance(data, dict) else data
    if isinstance(customers, list):
        for i, c in enumerate(customers):
            if isinstance(c, dict):
                issues.extend(validate_customer(c, i))
            else:
                issues.append({"severity": "critical", "category": "type",
                               "issue": f"customers[{i}]: must be object, got {type(c).__name__}"})

    stats = {"customer_count": len(customers) if isinstance(customers, list) else 0}

    if args.format == "json":
        print(format_json(issues, stats))
    else:
        print(format_text(issues, stats))

    critical = sum(1 for i in issues if i["severity"] == "critical")
    if args.strict and issues:
        return 1
    return 0 if critical == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
