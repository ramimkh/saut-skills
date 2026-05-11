# Scoring Rubric

How every skill in this repo is evaluated before it ships. Minimum bar: **9.0 / 10**.

This is the same rubric Anthropic's `skill-creator` skill teaches.

---

## The ten dimensions

Each scored 1–10.

### 1. Description triggering
The `description` field in YAML frontmatter is the only thing standing between Claude and a mis-trigger. Must be specific, pushy, and include real trigger phrases.

### 2. Negative routing
Must explicitly tell Claude when to use a different skill instead. Prevents collisions.

### 3. Theory of mind
Every rule explains its reasoning. Heavy-handed musts produce edge-case failures.

### 4. Proactive triggers section
Surfaces anti-patterns without being asked. The difference between passive helper and active editor.

### 5. Output artifacts table
Maps every user ask to a specific deliverable.

### 6. Reference architecture
SKILL.md stays lean. Depth lives in `references/`. Progressive disclosure.

### 7. Honest limitations section
What the skill does NOT do is stated explicitly. Builds user trust.

### 8. Reusability
Framework-only. Does not embed author's brand voice, customer names, or proprietary content.

### 9. Domain accuracy
Frameworks, formulas, best practices match real-world domain knowledge.

### 10. Length efficiency
No dead weight. Every line earns its place.

---

## How to score

1. Read the SKILL.md end to end.
2. Score each dimension 1–10 with a one-sentence justification.
3. Compute average.
4. If average ≥ 9.0, ships. If below, identify lowest dimensions, rewrite.

Don't average away weaknesses. A skill with one 4/10 dimension and nine 10/10 dimensions has a real problem — even though average is 9.4.

---

## Validation before shipping

Run `python scripts/validate_skills.py` to catch parser-level issues (XML tags, broken refs, encoding) that fail uploads to Claude.ai. All skills must pass validation regardless of rubric score.
