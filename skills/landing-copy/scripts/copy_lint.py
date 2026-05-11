#!/usr/bin/env python3
"""copy_lint.py — deterministic lint for landing-page copy drafts.

Checks landing-page copy for:
  - Banned generic phrases ("the leading platform", "world-class", etc.)
  - Weak CTAs (Submit, Sign Up, Learn More, Click Here, Get Started)
  - Passive voice constructions (heuristic)
  - "We" / company-name openers
  - Vague value props
  - Hedge language
  - Sentence-length variety
  - Missing concrete numbers per section

Stdlib only.

Usage:
    python copy_lint.py landing.txt
    python copy_lint.py landing.txt --format json
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


# Banned generic phrases — read as marketing fluff
BANNED_GENERIC = [
    "leading platform", "best-in-class", "world-class", "industry-leading",
    "next-generation", "cutting-edge", "state-of-the-art",
    "innovative solution", "powerful platform", "robust solution",
    "end-to-end solution", "one-stop shop", "complete solution",
    "holistic", "synergy", "ecosystem",
    "leverage", "streamline", "supercharge", "unlock value",
    "empower", "elevate", "unleash",
    "thought leader", "game-changer",
    "in today's fast-paced world", "we live in an era where", "now more than ever",
]

# Weak CTA verbs (full button text patterns)
WEAK_CTAS = [
    r"\bsubmit\b", r"\bsign up\b", r"\blearn more\b", r"\bclick here\b",
    r"\bget started\b(?!.*free)",  # "get started" alone is weak; "get started free" is OK
    r"\bcontinue\b", r"\bnext\b", r"\bgo\b\s*$",
]

# Passive voice heuristic patterns (imperfect but useful)
PASSIVE_PATTERNS = [
    r"\b(is|are|was|were|been|being)\s+\w+ed\b",
    r"\b(is|are|was|were)\s+being\s+\w+",
]

# Hedge language
HEDGE_PATTERNS = [
    r"\b(I think|I believe|in my opinion)\b",
    r"\b(generally|often|tends to|usually|typically|maybe|perhaps|possibly)\b",
    r"\b(sort of|kind of|somewhat|a little)\b",
    r"\b(could be|might be|may be)\b",
]

# Sentences that signal "We-first" rather than customer-first
WE_FIRST_OPENERS = [
    r"^We\s+",
    r"^Our\s+platform",
    r"^Our\s+solution",
    r"^Our\s+product",
    r"^Our\s+team",
]


# ============================================================
# Checks
# ============================================================


def split_sentences(text: str) -> list[str]:
    """Naive sentence splitter."""
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def check_banned_phrases(text: str) -> list[dict[str, Any]]:
    flags = []
    text_lower = text.lower()
    for phrase in BANNED_GENERIC:
        if phrase in text_lower:
            flags.append({"category": "generic_phrase", "severity": "high",
                          "issue": f"banned generic phrase: '{phrase}' — reads as marketing fluff"})
    return flags


def check_weak_ctas(text: str) -> list[dict[str, Any]]:
    flags = []
    for pat in WEAK_CTAS:
        for m in re.finditer(pat, text, re.IGNORECASE):
            flags.append({"category": "cta", "severity": "warn",
                          "issue": f"weak CTA verb: '{m.group(0)}' — use action-outcome format like 'Start Free Trial'"})
    return flags


def check_passive_voice(text: str) -> list[dict[str, Any]]:
    flags = []
    sentences = split_sentences(text)
    passive_count = 0
    for sent in sentences:
        for pat in PASSIVE_PATTERNS:
            if re.search(pat, sent, re.IGNORECASE):
                passive_count += 1
                break
    if passive_count > 0 and passive_count / max(len(sentences), 1) > 0.20:
        flags.append({"category": "voice", "severity": "warn",
                      "issue": f"{passive_count} of {len(sentences)} sentences appear passive — convert to active"})
    return flags


def check_we_first(text: str) -> list[dict[str, Any]]:
    flags = []
    sentences = split_sentences(text)
    if not sentences:
        return flags
    first_sentence = sentences[0]
    for pat in WE_FIRST_OPENERS:
        if re.match(pat, first_sentence, re.IGNORECASE):
            flags.append({"category": "opener", "severity": "high",
                          "issue": f"page opens with We/Our: '{first_sentence[:60]}' — lead with the customer's outcome instead"})
            break
    return flags


def check_hedge(text: str) -> list[dict[str, Any]]:
    flags = []
    found = []
    for pat in HEDGE_PATTERNS:
        for m in re.finditer(pat, text, re.IGNORECASE):
            found.append(m.group(0))
    if found:
        unique = list(set(found))
        flags.append({"category": "hedge", "severity": "warn",
                      "issue": f"hedge language present: {', '.join(unique[:5])} — landing copy needs conviction"})
    return flags


def check_sentence_variety(text: str) -> list[dict[str, Any]]:
    flags = []
    sentences = split_sentences(text)
    if len(sentences) < 4:
        return flags
    lengths = [len(s.split()) for s in sentences]
    if len(set(lengths)) == 1 or (max(lengths) - min(lengths)) < 5:
        flags.append({"category": "rhythm", "severity": "info",
                      "issue": "sentence lengths show no variation — vary short and long sentences for rhythm"})
    avg = sum(lengths) / len(lengths)
    if avg > 25:
        flags.append({"category": "rhythm", "severity": "warn",
                      "issue": f"average sentence is {avg:.1f} words — landing copy reads better at 15–20 average"})
    return flags


def check_concrete_numbers(text: str) -> list[dict[str, Any]]:
    flags = []
    # Count numerical claims (numbers, percentages, time durations)
    numbers = re.findall(r"\b\d+%?\b|\b\d+\s*(?:hours?|minutes?|seconds?|days?|weeks?|months?|years?)\b", text)
    word_count = len(text.split())
    if word_count > 200 and len(numbers) == 0:
        flags.append({"category": "specificity", "severity": "warn",
                      "issue": "no concrete numbers in 200+ words of copy — specific numbers anchor abstract claims"})
    return flags


def check_excess_exclamations(text: str) -> list[dict[str, Any]]:
    flags = []
    count = text.count("!")
    if count > 2:
        flags.append({"category": "tone", "severity": "warn",
                      "issue": f"{count} exclamation marks — overuse undermines tone"})
    return flags


# ============================================================
# Output
# ============================================================


def format_text(flags: list[dict[str, Any]], stats: dict[str, Any]) -> str:
    lines = [
        "=" * 60,
        "LANDING COPY LINT",
        "=" * 60,
        f"Word count:     {stats['word_count']}",
        f"Sentence count: {stats['sentence_count']}",
        f"Avg sentence:   {stats['avg_sentence_length']:.1f} words",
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
    p = argparse.ArgumentParser(description="Lint landing-page copy for marketing-fluff, weak CTAs, and other issues.")
    p.add_argument("draft", help="Path to copy draft (plain text)")
    p.add_argument("--format", choices=["text", "json"], default="text")
    args = p.parse_args()

    path = Path(args.draft).expanduser()
    if not path.exists():
        print(f"Error: file not found: {args.draft}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")

    all_flags = []
    all_flags.extend(check_banned_phrases(text))
    all_flags.extend(check_weak_ctas(text))
    all_flags.extend(check_passive_voice(text))
    all_flags.extend(check_we_first(text))
    all_flags.extend(check_hedge(text))
    all_flags.extend(check_sentence_variety(text))
    all_flags.extend(check_concrete_numbers(text))
    all_flags.extend(check_excess_exclamations(text))

    sentences = split_sentences(text)
    lengths = [len(s.split()) for s in sentences] if sentences else [0]
    stats = {
        "word_count": len(text.split()),
        "sentence_count": len(sentences),
        "avg_sentence_length": sum(lengths) / max(len(lengths), 1),
    }

    if args.format == "json":
        print(format_json(all_flags, stats))
    else:
        print(format_text(all_flags, stats))

    return 0 if not all_flags else 1


if __name__ == "__main__":
    sys.exit(main())
