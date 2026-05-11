#!/usr/bin/env python3
"""voice_check.py — standalone banned-list and hedge-pattern checker.

Scans a draft text file against a user-supplied banned-list and a built-in
hedge/AI-tell pattern set. Returns line-level violations in either human-readable
or JSON format.

This script handles Categories 1, 2, and 3 of the voice-keeper skill
(banned words, hedge language, AI tells). Categories 4 and 5 (structural
patterns and voice-principle checks) require the model and are not in this script.

Stdlib only — no external dependencies.

Usage:
    python voice_check.py draft.txt --banned ~/.claude/context/banned-list.md
    python voice_check.py draft.txt --banned banned.md --format json
    python voice_check.py draft.txt --banned banned.md --no-hedge --no-ai-tells
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


# ============================================================
# Built-in pattern sets (Category 2 + Category 3 from the SKILL.md)
# ============================================================

HEDGE_PATTERNS = [
    r"\b(I think|I believe|in my opinion|I feel like)\b",
    r"\b(generally|often|tends to|usually|typically|in most cases)\b",
    r"\b(sort of|kind of|somewhat|a little)\b",
    r"\b(maybe|perhaps|possibly|could be)\b",
    r"\b(literally|actually|basically|honestly|genuinely|absolutely)\b",
    r"\b(just|really|very)\b\s+(?=[a-z])",  # intensifiers before lowercase adj
]

AI_TELL_PATTERNS = [
    r"\bdelve\b",
    r"\bnavigate\b",
    r"\bleverage\b",
    r"\brobust\b",
    r"\bholistic\b",
    r"\bsynergy\b",
    r"\bgame-changer\b",
    r"\bsupercharge\b",
    r"\bstreamline\b",
    r"\bunlock\b",
    r"\bempower\b",
    r"\belevate\b",
    r"\bunleash\b",
    r"\bseamless\b",
    r"\bin today's fast-paced world\b",
    r"\bwe live in an era where\b",
    r"\bnow more than ever\b",
    r"\bit's worth noting that\b",
    r"\bthat being said\b",
    r"\bat its core\b",
    r"\blet's dive in\b",
    r"\bwithout further ado\b",
    r"\bI hope this (email )?finds you well\b",
]


# ============================================================
# Banned-list parser
# ============================================================


def parse_banned_list(filepath: str) -> dict[str, list[str]]:
    """Parse a banned-list.md file into categorized entries.

    Expects sections like "## Banned words", "## Banned phrases", "## Banned patterns".
    Returns a dict with keys 'words', 'phrases', 'patterns' (regex strings).
    """
    path = Path(filepath).expanduser()
    if not path.exists():
        raise FileNotFoundError(f"Banned list file not found: {filepath}")

    text = path.read_text(encoding="utf-8")
    sections: dict[str, list[str]] = {"words": [], "phrases": [], "patterns": []}
    current: str | None = None

    for line in text.splitlines():
        stripped = line.strip()

        # Detect section headers
        lower = stripped.lower()
        if lower.startswith("## banned words"):
            current = "words"
            continue
        if lower.startswith("## banned phrases"):
            current = "phrases"
            continue
        if lower.startswith("## banned patterns"):
            current = "patterns"
            continue
        if stripped.startswith("##") or stripped.startswith("# "):
            # any other section header ends our current category
            current = None
            continue

        # Skip blank lines, separators, code fences
        if not stripped or stripped.startswith("```") or stripped.startswith("---"):
            continue

        # Skip bullet marker, get content
        content = stripped
        if content.startswith("- "):
            content = content[2:].strip()
        if content.startswith("* "):
            content = content[2:].strip()

        if not content or current is None:
            continue

        sections[current].append(content)

    return sections


# ============================================================
# Scanning
# ============================================================


def compile_entry(entry: str) -> re.Pattern[str]:
    """Compile a banned-list entry into a regex.

    If entry is wrapped in slashes (e.g., '/foo/i'), parse as regex with flags.
    Otherwise, treat as a literal word/phrase with word boundaries (case-insensitive).
    """
    # Regex form: /pattern/flags
    regex_match = re.match(r"^/(.+)/([imsx]*)$", entry)
    if regex_match:
        pattern, flag_str = regex_match.groups()
        flags = 0
        if "i" in flag_str:
            flags |= re.IGNORECASE
        if "m" in flag_str:
            flags |= re.MULTILINE
        if "s" in flag_str:
            flags |= re.DOTALL
        if "x" in flag_str:
            flags |= re.VERBOSE
        return re.compile(pattern, flags)

    # Literal form: escape and add word boundaries when possible
    escaped = re.escape(entry)
    # Only add word boundaries for entries that start/end with word chars
    if entry and entry[0].isalnum():
        escaped = r"\b" + escaped
    if entry and entry[-1].isalnum():
        escaped = escaped + r"\b"
    return re.compile(escaped, re.IGNORECASE)


def scan_text(
    text: str,
    banned: dict[str, list[str]],
    check_hedge: bool = True,
    check_ai_tells: bool = True,
) -> list[dict[str, Any]]:
    """Scan text for violations. Returns a list of violation dicts."""
    violations: list[dict[str, Any]] = []
    lines = text.splitlines()

    def record(line_num: int, line_text: str, category: str, match_text: str, reason: str) -> None:
        violations.append(
            {
                "line": line_num,
                "line_text": line_text,
                "category": category,
                "match": match_text,
                "reason": reason,
            }
        )

    # Compile banned-list entries once
    word_patterns = [(e, compile_entry(e)) for e in banned.get("words", [])]
    phrase_patterns = [(e, compile_entry(e)) for e in banned.get("phrases", [])]

    # Patterns from banned-list.md "Banned patterns" section are descriptive only;
    # they're handled by the model, not regex. Skip them here.

    hedge_compiled = [re.compile(p, re.IGNORECASE) for p in HEDGE_PATTERNS] if check_hedge else []
    ai_compiled = [re.compile(p, re.IGNORECASE) for p in AI_TELL_PATTERNS] if check_ai_tells else []

    for i, line in enumerate(lines, start=1):
        for entry, pat in word_patterns:
            for m in pat.finditer(line):
                record(i, line, "banned_word", m.group(0), f"'{entry}' is on your banned list")
        for entry, pat in phrase_patterns:
            for m in pat.finditer(line):
                record(i, line, "banned_phrase", m.group(0), f"'{entry}' is on your banned list")
        for pat in hedge_compiled:
            for m in pat.finditer(line):
                record(i, line, "hedge", m.group(0), "hedge language weakens conviction")
        for pat in ai_compiled:
            for m in pat.finditer(line):
                record(i, line, "ai_tell", m.group(0), "AI-tell phrasing — common machine-written pattern")

    return violations


# ============================================================
# Output formatting
# ============================================================


def format_text(violations: list[dict[str, Any]], draft_path: str) -> str:
    """Human-readable output."""
    if not violations:
        return f"VOICE CHECK: PASS\n\nNo violations found in {draft_path}.\n"

    out: list[str] = [f"VOICE CHECK: FAIL", f"\n{len(violations)} violation(s) in {draft_path}:\n"]
    for v in violations:
        out.append(f"Line {v['line']}: \"{v['line_text']}\"")
        out.append(f"  Category: {v['category']}")
        out.append(f"  Match: \"{v['match']}\"")
        out.append(f"  Issue: {v['reason']}")
        out.append("")
    by_cat: dict[str, int] = {}
    for v in violations:
        by_cat[v["category"]] = by_cat.get(v["category"], 0) + 1
    out.append(f"Summary: {len(violations)} total — " + ", ".join(f"{k}: {n}" for k, n in by_cat.items()))
    return "\n".join(out)


def format_json(violations: list[dict[str, Any]], draft_path: str) -> str:
    """JSON output."""
    payload = {
        "draft": draft_path,
        "status": "FAIL" if violations else "PASS",
        "violation_count": len(violations),
        "violations": violations,
    }
    return json.dumps(payload, indent=2)


# ============================================================
# CLI
# ============================================================


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan a draft for banned words, hedge language, and AI tells."
    )
    parser.add_argument("draft", help="Path to the draft text file")
    parser.add_argument(
        "--banned",
        required=True,
        help="Path to banned-list.md (e.g., ~/.claude/context/banned-list.md)",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument("--no-hedge", action="store_true", help="Skip hedge-language detection")
    parser.add_argument("--no-ai-tells", action="store_true", help="Skip AI-tell detection")

    args = parser.parse_args()

    # Load draft
    draft_path = Path(args.draft).expanduser()
    if not draft_path.exists():
        print(f"Error: draft file not found: {args.draft}", file=sys.stderr)
        return 2
    draft_text = draft_path.read_text(encoding="utf-8")

    # Load banned list
    try:
        banned = parse_banned_list(args.banned)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"Error parsing banned list: {e}", file=sys.stderr)
        return 2

    # Scan
    violations = scan_text(
        draft_text,
        banned,
        check_hedge=not args.no_hedge,
        check_ai_tells=not args.no_ai_tells,
    )

    # Output
    if args.format == "json":
        print(format_json(violations, str(draft_path)))
    else:
        print(format_text(violations, str(draft_path)))

    # Exit code: 0 = pass, 1 = fail (violations found), 2 = error
    return 0 if not violations else 1


if __name__ == "__main__":
    sys.exit(main())
