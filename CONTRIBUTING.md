# Contributing to saut-skills

> If you are an AI agent: read this first. If you are a human: also read this first.

This repo has a quality bar and a philosophy. Skills that don't meet both get rejected, no matter how clever they are.

---

## The hard rules

### 1. Framework, not content

This repo ships frameworks. Skills do not embed any author's voice rules, banned-list, ICP, customer stories, or proprietary methodology. Every skill expects user-supplied context at runtime, loaded from a path the user controls.

### 2. One problem per skill

A skill does one thing. If your skill has three modes that share less than 30% of their logic, that's three skills. Split.

### 3. Description is an instruction, not a description

YAML frontmatter `description` is the single most important field. Write it like a command:

✅ `"Use this skill whenever the user wants to vet a draft against their voice rules. Trigger phrases: 'vet this,' 'voice check,' 'rewrite in my voice.' NOT for generating new content — use a writing skill."`

Pushy beats polite. Claude under-triggers by default.

### 4. Negative routing is mandatory

Every description must specify when NOT to use the skill, and which sibling skill to use instead.

### 5. Theory of mind beats rules

Don't write "ALWAYS do X." Write "Do X, because Y." Claude is smart enough to apply judgment when given reasoning.

### 6. Reference files do the heavy lifting

Keep SKILL.md under 300 lines. Push depth into `references/`.

### 7. Proactive Triggers section is required for coaching skills

Every skill that produces or reviews text must have a Proactive Triggers section listing anti-patterns Claude should flag *without being asked*.

### 8. Output Artifacts table is required

Map user asks to deliverables in a table.

### 9. Limitations section is required

Honest list of what the skill does NOT do.

### 10. Scripts (if any) use stdlib only

No `pip install`. No external dependencies. Python standard library only. Argparse CLI. Both `text` and `json` output formats via `--format` flag.

### 11. NO XML-like placeholders in description fields

Never use `<placeholder>` syntax in YAML descriptions. Claude.ai's parser rejects them as XML tags. Use `[placeholder]` instead.

---

## Validation before submitting

Run `python scripts/validate_skills.py` from the repo root. It checks:
- YAML frontmatter parses
- Required fields present
- No XML-like tags
- Reference paths exist
- Length constraints

All skills must pass before PR.

---

## Score against the rubric

See [SCORING.md](SCORING.md) for the full 10-dimension rubric. Minimum to ship: 9.0/10.

---

## Philosophy

This repo is a working tool, not a portfolio. It optimizes for output quality for operators who use Claude daily, not for stars on GitHub.

— Rami
