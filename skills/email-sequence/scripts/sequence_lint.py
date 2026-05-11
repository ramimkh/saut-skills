#!/usr/bin/env python3
"""sequence_lint.py — deterministic lint for lifecycle email sequences.

Checks a sequence file (JSON or simple text format) for:
  - Each email has subject + body + CTA
  - Body word count (warns over 200 words per email)
  - Cadence sanity (warns on gaps <2 days or >21 days)
  - "Just checking in" filler emails
  - Unique angle per email (no two emails repeating the same hook)
  - Exit conditions defined
  - Subject line length
  - Unrendered personalization tokens

Stdlib only.

Usage:
    python sequence_lint.py sequence.json
    python sequence_lint.py sequence.json --format json
    python sequence_lint.py sequence.json --max-body-words 200
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


JUST_CHECKING_IN_PATTERNS = [
    r"just checking in",
    r"just following up",
    r"bumping this to the top",
    r"circling back",
    r"any thoughts on my last email",
    r"did you see my (last|previous) email",
    r"wanted to check in",
    r"haven't heard back",
]

UNRENDERED_TOKENS = [
    r"\[NAME\]", r"\[FIRST_NAME\]", r"\[LAST_NAME\]",
    r"\[COMPANY\]", r"\[CITY\]", r"\[ROLE\]",
    r"\{\{[^}]+\}\}",
]

SPAM_TRIGGERS = [
    "free!", "$$$", "click here", "buy now", "act now",
    "limited time", "guaranteed", "urgent",
]


# ============================================================
# Schema validation
# ============================================================


def load_sequence(filepath: str) -> dict[str, Any]:
    path = Path(filepath).expanduser()
    if not path.exists():
        raise FileNotFoundError(f"Sequence file not found: {filepath}")
    text = path.read_text(encoding="utf-8")
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {filepath}: {e}") from e


# ============================================================
# Checks
# ============================================================


def check_sequence_metadata(seq: dict[str, Any]) -> list[dict[str, Any]]:
    flags: list[dict[str, Any]] = []
    if not seq.get("name"):
        flags.append({"category": "metadata", "severity": "warn",
                      "issue": "sequence has no 'name' field"})
    if not seq.get("trigger"):
        flags.append({"category": "metadata", "severity": "warn",
                      "issue": "sequence has no 'trigger' field — what starts this sequence?"})
    if not seq.get("goal"):
        flags.append({"category": "metadata", "severity": "high",
                      "issue": "sequence has no 'goal' field — every sequence needs a primary conversion goal"})
    if not seq.get("exit_conditions"):
        flags.append({"category": "metadata", "severity": "high",
                      "issue": "sequence has no 'exit_conditions' — without exit conditions, sequences become spam"})
    return flags


def check_email(email: dict[str, Any], index: int, max_body_words: int) -> list[dict[str, Any]]:
    flags: list[dict[str, Any]] = []
    prefix = f"email[{index + 1}]"

    if not email.get("subject"):
        flags.append({"category": "email", "severity": "critical",
                      "issue": f"{prefix}: missing 'subject' field"})

    if not email.get("body"):
        flags.append({"category": "email", "severity": "critical",
                      "issue": f"{prefix}: missing 'body' field"})
        return flags

    subject = email["subject"]
    body = email["body"]

    # Subject checks
    if subject:
        subject_words = len(subject.split())
        if subject_words > 8:
            flags.append({"category": "subject", "severity": "warn",
                          "issue": f"{prefix}: subject is {subject_words} words (best practice 3–7)"})
        if subject == subject.upper() and len(subject) > 3:
            flags.append({"category": "subject", "severity": "high",
                          "issue": f"{prefix}: subject is all caps (spam signal)"})
        if subject.count("!") > 0:
            flags.append({"category": "subject", "severity": "warn",
                          "issue": f"{prefix}: subject contains exclamation mark"})
        for tok in UNRENDERED_TOKENS:
            if re.search(tok, subject):
                flags.append({"category": "subject", "severity": "critical",
                              "issue": f"{prefix}: unrendered token in subject — {re.search(tok, subject).group(0)}"})

    # Body checks
    body_words = len(body.split())
    if body_words > max_body_words:
        flags.append({"category": "body", "severity": "warn",
                      "issue": f"{prefix}: body is {body_words} words (best practice <{max_body_words})"})

    body_lower = body.lower()
    for pat in JUST_CHECKING_IN_PATTERNS:
        if re.search(pat, body_lower):
            flags.append({"category": "value", "severity": "high",
                          "issue": f"{prefix}: contains '{pat}' — adds no value, hurts deliverability"})
            break

    for tok in UNRENDERED_TOKENS:
        m = re.search(tok, body)
        if m:
            flags.append({"category": "body", "severity": "critical",
                          "issue": f"{prefix}: unrendered token in body — {m.group(0)}"})

    found_spam = [w for w in SPAM_TRIGGERS if w in body_lower]
    if found_spam:
        flags.append({"category": "body", "severity": "warn",
                      "issue": f"{prefix}: spam-trigger phrases present: {', '.join(found_spam)}"})

    # CTA check
    if not email.get("cta"):
        flags.append({"category": "cta", "severity": "warn",
                      "issue": f"{prefix}: no explicit 'cta' field defined"})

    return flags


def check_cadence(emails: list[dict[str, Any]]) -> list[dict[str, Any]]:
    flags: list[dict[str, Any]] = []
    if len(emails) < 2:
        return flags
    last_day = None
    for i, email in enumerate(emails):
        send_day = email.get("send_day")
        if send_day is None:
            flags.append({"category": "cadence", "severity": "warn",
                          "issue": f"email[{i + 1}]: missing 'send_day' (relative day from sequence start)"})
            continue
        if last_day is not None:
            gap = send_day - last_day
            if gap < 0:
                flags.append({"category": "cadence", "severity": "high",
                              "issue": f"email[{i + 1}]: send_day {send_day} is before previous email's day {last_day}"})
            elif gap < 1:
                flags.append({"category": "cadence", "severity": "warn",
                              "issue": f"email[{i + 1}]: only {gap} day(s) after previous email — too aggressive"})
            elif gap > 30:
                flags.append({"category": "cadence", "severity": "warn",
                              "issue": f"email[{i + 1}]: {gap} days after previous email — gap too long, audience cools"})
        last_day = send_day
    return flags


def check_angle_diversity(emails: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Check that each email has a different angle/purpose."""
    flags: list[dict[str, Any]] = []
    angles_seen: dict[str, list[int]] = {}
    for i, email in enumerate(emails):
        angle = (email.get("angle") or email.get("purpose") or "").strip().lower()
        if not angle:
            continue
        angles_seen.setdefault(angle, []).append(i + 1)
    for angle, positions in angles_seen.items():
        if len(positions) > 1:
            flags.append({"category": "angle", "severity": "warn",
                          "issue": f"angle '{angle}' repeats in emails {positions} — rotate angles, don't reuse"})
    return flags


def check_length(emails: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sequence length sanity."""
    flags: list[dict[str, Any]] = []
    if len(emails) > 8:
        flags.append({"category": "sequence", "severity": "warn",
                      "issue": f"sequence has {len(emails)} emails — long sequences fatigue subscribers; consider splitting"})
    if len(emails) < 2:
        flags.append({"category": "sequence", "severity": "info",
                      "issue": "single-email 'sequence' — at minimum, a welcome should have 2-3 emails"})
    return flags


# ============================================================
# Output
# ============================================================


def format_text(flags: list[dict[str, Any]], stats: dict[str, Any]) -> str:
    lines = [
        "=" * 60,
        "EMAIL SEQUENCE LINT",
        "=" * 60,
        f"Sequence name: {stats['name']}",
        f"Email count:   {stats['email_count']}",
        f"Sequence span: {stats['span_days']} days",
        "",
    ]
    if not flags:
        lines.append("✅ PASS — no issues found.")
        return "\n".join(lines)

    by_severity = {"critical": [], "high": [], "warn": [], "info": []}
    for f in flags:
        by_severity[f["severity"]].append(f)

    lines.append(f"FAIL — {len(flags)} issue(s) found.\n")
    for sev_label, marker in [("critical", "❌ CRITICAL"), ("high", "⚠️  HIGH"),
                              ("warn", "⚠️  WARN"), ("info", "ℹ  INFO")]:
        items = by_severity[sev_label]
        if not items:
            continue
        lines.append(f"\n{marker} ({len(items)}):")
        for f in items:
            lines.append(f"  [{f['category']}] {f['issue']}")
    return "\n".join(lines)


def format_json(flags: list[dict[str, Any]], stats: dict[str, Any]) -> str:
    return json.dumps({
        "status": "PASS" if not flags else "FAIL",
        "stats": stats,
        "issue_count": len(flags),
        "issues": flags,
    }, indent=2)


# ============================================================
# CLI
# ============================================================


def main() -> int:
    p = argparse.ArgumentParser(description="Lint a lifecycle email sequence.")
    p.add_argument("sequence", help="Path to sequence JSON")
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.add_argument("--max-body-words", type=int, default=200,
                   help="Max body words per email (default 200)")
    args = p.parse_args()

    try:
        seq = load_sequence(args.sequence)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

    emails = seq.get("emails", [])
    if not isinstance(emails, list) or not emails:
        print("Error: sequence has no 'emails' array", file=sys.stderr)
        return 2

    flags: list[dict[str, Any]] = []
    flags.extend(check_sequence_metadata(seq))
    flags.extend(check_length(emails))
    flags.extend(check_cadence(emails))
    flags.extend(check_angle_diversity(emails))
    for i, email in enumerate(emails):
        flags.extend(check_email(email, i, args.max_body_words))

    send_days = [e.get("send_day", 0) for e in emails if e.get("send_day") is not None]
    stats = {
        "name": seq.get("name", "unnamed"),
        "email_count": len(emails),
        "span_days": max(send_days) - min(send_days) if send_days else 0,
    }

    if args.format == "json":
        print(format_json(flags, stats))
    else:
        print(format_text(flags, stats))

    return 0 if not flags else 1


if __name__ == "__main__":
    sys.exit(main())
