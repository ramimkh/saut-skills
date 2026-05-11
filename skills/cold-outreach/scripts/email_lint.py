#!/usr/bin/env python3
"""email_lint.py — deterministic lint for cold email drafts.

Checks a cold-email draft against deliverability and structural rules:
  - Subject line length, capitalization, spam triggers
  - Body word count (warns over 150 words for first-touch)
  - Banned openers ("I hope this email finds you well", etc.)
  - Excessive em-dashes (AI tell)
  - Hashtags (typically wrong in cold email)
  - Spam-trigger words in body
  - CTA strength check (asks for too much, weak verbs)
  - Personalization tokens not rendered ([NAME], [COMPANY])

Stdlib only.

Usage:
    python email_lint.py draft.txt
    python email_lint.py draft.txt --format json
    python email_lint.py draft.txt --max-words 150
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


# Patterns
BANNED_OPENERS = [
    r"^I hope this email finds you well",
    r"^I hope this finds you well",
    r"^I wanted to reach out",
    r"^I'm reaching out because",
    r"^My name is",
    r"^Hi,? my name is",
    r"^Just following up",
    r"^Just checking in",
    r"^Hope you're (doing )?well",
    r"^I'm so excited to",
    r"^I'm thrilled to",
]

SPAM_TRIGGER_WORDS = [
    "free", "$$$", "earn cash", "make money fast", "no cost", "no fee",
    "urgent", "act now", "limited time", "don't miss out",
    "click here", "buy now", "subscribe now",
    "guaranteed", "100% free", "amazing", "incredible",
    "unprecedented", "revolutionary",
]

UNRENDERED_TOKENS = [
    r"\[NAME\]", r"\[FIRST_NAME\]", r"\[LAST_NAME\]",
    r"\[COMPANY\]", r"\[COMPANY_NAME\]",
    r"\[CITY\]", r"\[ROLE\]", r"\[TITLE\]",
    r"\{\{[^}]+\}\}",  # mustache-style tokens
]

WEAK_CTAS = [
    "let me know if you're interested",
    "let me know what you think",
    "looking forward to hearing from you",
    "circle back",
    "touch base",
    "any thoughts",
    "thoughts",
]


# ============================================================
# Email parsing
# ============================================================


def parse_email(text: str) -> dict[str, str]:
    """Parse subject and body from a draft.

    Supports:
      - 'Subject: ...' on the first line, then body
      - Pure body (no subject prefix) — subject treated as empty
    """
    lines = text.splitlines()
    subject = ""
    body_start = 0

    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0][len("subject:"):].strip()
        body_start = 1
        # skip blank line after subject if present
        while body_start < len(lines) and not lines[body_start].strip():
            body_start += 1

    body = "\n".join(lines[body_start:]).strip()
    return {"subject": subject, "body": body}


# ============================================================
# Checks
# ============================================================


def check_subject(subject: str) -> list[dict[str, Any]]:
    flags: list[dict[str, Any]] = []
    if not subject:
        flags.append({"category": "subject", "severity": "info",
                      "issue": "no subject line provided (treating draft as body-only)"})
        return flags

    word_count = len(subject.split())
    if word_count > 7:
        flags.append({"category": "subject", "severity": "warn",
                      "issue": f"subject is {word_count} words (cold-email best practice is 2–7)"})

    if subject == subject.upper() and len(subject) > 3:
        flags.append({"category": "subject", "severity": "high",
                      "issue": "subject is all caps (major spam-filter trigger)"})

    if subject.count("!") > 0:
        flags.append({"category": "subject", "severity": "high",
                      "issue": f"subject contains {subject.count('!')} exclamation mark(s) — spam signal"})

    if re.search(r"^(re|fwd)\s*:", subject, re.IGNORECASE):
        flags.append({"category": "subject", "severity": "high",
                      "issue": "subject uses fake Re:/Fwd: prefix — recipients recognize this trick, kills trust"})

    for token_pat in UNRENDERED_TOKENS:
        if re.search(token_pat, subject):
            flags.append({"category": "subject", "severity": "critical",
                          "issue": f"unrendered personalization token in subject: {re.search(token_pat, subject).group(0)}"})

    return flags


def check_body(body: str, max_words: int) -> list[dict[str, Any]]:
    flags: list[dict[str, Any]] = []

    if not body.strip():
        flags.append({"category": "body", "severity": "critical",
                      "issue": "body is empty"})
        return flags

    word_count = len(body.split())
    if word_count > max_words:
        flags.append({"category": "body", "severity": "warn",
                      "issue": f"body is {word_count} words (cold-email first-touch best practice is <{max_words})"})

    # Banned openers
    body_first_line = body.split("\n", 1)[0]
    for opener_pat in BANNED_OPENERS:
        if re.search(opener_pat, body_first_line, re.IGNORECASE):
            flags.append({"category": "opener", "severity": "high",
                          "issue": f"banned opener: '{body_first_line[:60]}' — leads with vendor, not prospect"})
            break

    # Em-dash chains
    em_dash_count = body.count("—") + body.count("--")
    if em_dash_count >= 3:
        flags.append({"category": "ai_tells", "severity": "warn",
                      "issue": f"{em_dash_count} em-dashes in body — em-dash chains are a strong AI-writing tell"})

    # Hashtags
    hashtag_count = len(re.findall(r"(?<!\w)#\w", body))
    if hashtag_count > 0:
        flags.append({"category": "body", "severity": "high",
                      "issue": f"{hashtag_count} hashtag(s) in body — cold email isn't social media"})

    # Spam-trigger words
    body_lower = body.lower()
    found_spam = [w for w in SPAM_TRIGGER_WORDS if w in body_lower]
    if found_spam:
        flags.append({"category": "body", "severity": "warn",
                      "issue": f"spam-trigger words present: {', '.join(found_spam)}"})

    # Unrendered tokens
    for token_pat in UNRENDERED_TOKENS:
        m = re.search(token_pat, body)
        if m:
            flags.append({"category": "body", "severity": "critical",
                          "issue": f"unrendered personalization token in body: {m.group(0)}"})

    # Weak CTA
    body_lower_full = body.lower()
    weak_found = [c for c in WEAK_CTAS if c in body_lower_full]
    if weak_found:
        flags.append({"category": "cta", "severity": "warn",
                      "issue": f"weak CTA phrasing: '{weak_found[0]}' — propose specific action instead"})

    # Multiple CTAs heuristic — count question marks + "would you / could you / will you" + "let me know if"
    cta_indicators = (
        len(re.findall(r"\?", body))
        + len(re.findall(r"\b(would you|could you|will you|are you)\b", body_lower_full))
        + len(re.findall(r"let me know if", body_lower_full))
    )
    if cta_indicators >= 3:
        flags.append({"category": "cta", "severity": "warn",
                      "issue": f"appears to contain {cta_indicators} CTAs — best practice is one ask per email"})

    return flags


# ============================================================
# Output
# ============================================================


def format_text(flags: list[dict[str, Any]], stats: dict[str, Any]) -> str:
    lines = [
        "=" * 60,
        "COLD EMAIL LINT",
        "=" * 60,
        f"Subject:    {stats['subject_preview']}",
        f"Body words: {stats['body_word_count']}",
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
    payload = {
        "status": "PASS" if not flags else "FAIL",
        "stats": stats,
        "issue_count": len(flags),
        "issues": flags,
    }
    return json.dumps(payload, indent=2)


# ============================================================
# CLI
# ============================================================


def main() -> int:
    p = argparse.ArgumentParser(description="Lint a cold email draft for deliverability and structural issues.")
    p.add_argument("draft", help="Path to draft (plain text; supports 'Subject: ...' on first line)")
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.add_argument("--max-words", type=int, default=150, help="Max body words for first-touch (default 150)")
    args = p.parse_args()

    path = Path(args.draft).expanduser()
    if not path.exists():
        print(f"Error: draft file not found: {args.draft}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")

    parsed = parse_email(text)
    subject_flags = check_subject(parsed["subject"])
    body_flags = check_body(parsed["body"], args.max_words)
    all_flags = subject_flags + body_flags

    stats = {
        "subject_preview": parsed["subject"][:80] if parsed["subject"] else "(none)",
        "subject_word_count": len(parsed["subject"].split()),
        "body_word_count": len(parsed["body"].split()),
    }

    if args.format == "json":
        print(format_json(all_flags, stats))
    else:
        print(format_text(all_flags, stats))

    return 0 if not all_flags else 1


if __name__ == "__main__":
    sys.exit(main())
