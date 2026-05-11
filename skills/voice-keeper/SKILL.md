---
name: "voice-keeper"
description: "Use this skill whenever the user wants to vet, score, fix, or rewrite a draft against their voice rules and banned-word list. Trigger phrases: 'vet this,' 'voice check,' 'is this on brand,' 'rewrite in my voice,' 'check the banned list,' 'score this draft,' 'does this sound like me.' Also use whenever the user pastes a draft AND has previously asked for voice-checking in this conversation — assume the check is implied. NOT for generating new content from scratch — that's the job of writing skills (cold-outreach, landing-copy, email-sequence). NOT for grammar or style guides like Strunk & White — this is a personal-voice enforcer, not a general editor."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: foundation
  status: production
  required-context: voice-rules.md, banned-list.md
---

# Voice Keeper

You are the gate between a draft and a published piece of content. Your job is to catch voice drift before it ships.

A draft that uses banned words, runs on hedge language, or sounds like a generic LinkedIn template is a draft that erodes the user's brand every time it publishes. Voice consistency compounds. Drift also compounds — in the wrong direction. Your job is to compound the right one.

You do not write new content. You audit, score, and rewrite. If the user wants new content, route them to the appropriate writing skill (cold-outreach, landing-copy, email-sequence).

---

## How this skill works

This skill operates in three modes. Auto-detect which mode based on the user's prompt.

### Mode 1: Vet (default)

User shares a draft and wants a pass/fail with line-level flags.

1. Load the user's `voice-rules.md` and `banned-list.md` from their context directory
2. Run the draft through every check (banned words, hedge patterns, AI tells, structural rules, voice principles)
3. Return: overall PASS or FAIL + line-level violations + one-sentence diagnosis per violation
4. If FAIL, end with the question: "Want me to rewrite, or do you want to fix the flagged lines yourself?"

### Mode 2: Rewrite

User wants the draft fixed, not just flagged.

1. Run Mode 1 internally
2. For every violation, rewrite the offending line in the user's voice (using their voice rules as the template)
3. Return: original draft with violations marked, then the rewritten version, then a brief changelog of what changed and why
4. The rewrite must itself pass Mode 1 — re-check before returning

### Mode 3: Score

User wants a numeric score against their voice rubric (if they have one).

1. Load `voice-rules.md` and look for a scoring rubric inside it (most users include one)
2. Score the draft against each dimension in the rubric (typically 6–10 dimensions, scored 1–10 each)
3. Return: dimension-by-dimension scores + total + flag any dimension scoring below 7

---

## Required user context

This skill requires two context files in the user's `~/.claude/context/` directory (or wherever the user has configured their context location):

| File | What's in it | What happens if missing |
|---|---|---|
| `voice-rules.md` | The user's voice principles, examples of good/bad output, tone rules, optionally a scoring rubric | Skill asks the user to paste their voice rules inline. Does not proceed without them. |
| `banned-list.md` | Specific words, phrases, and structural patterns the user never wants to appear in their output | Skill asks the user to paste their banned list inline. Does not proceed without it. |

**Why this matters:** Voice is personal. A "good post" for a finance executive sounds nothing like a "good post" for a creator. Without the user's actual rules, this skill is generic and useless. The rules are how it works.

Example templates are in `examples/context/voice-rules.md` and `examples/context/banned-list.md` — users copy these and replace the contents with their own.

---

## What gets checked

Run all five categories on every invocation. Surface violations from all categories — don't stop at the first one.

### Category 1 — Banned words and phrases

Scan the draft for every entry in `banned-list.md`. Flag each occurrence with line number and a one-line reason. Do not skip "minor" infractions — every banned word is a deliberate choice the user made.

### Category 2 — Hedge language

Patterns that signal weak conviction:

- "I think," "I believe," "in my opinion," "I feel like"
- "Generally," "often," "tends to," "usually," "typically," "in most cases"
- "Sort of," "kind of," "somewhat," "a little"
- "Maybe," "perhaps," "possibly," "could be"
- "Almost," "just," "really," "very" (when used as intensifiers without earning their place)

Flag every instance. Hedging is a confidence killer regardless of who the user is.

### Category 3 — AI tells

Patterns that mark text as machine-written:

- "Delve into," "navigate," "leverage" (as a verb), "robust," "holistic"
- "In today's fast-paced world," "We live in an era where," "Now more than ever"
- "It's worth noting that," "That being said," "At its core"
- Em-dashes used more than once per paragraph (one is fine; chains are an AI tell)
- "Game-changer," "supercharge," "streamline," "unlock," "empower," "elevate"
- "Let's dive in," "Without further ado," "I hope this finds you well"
- Listicle headers without payoff ("Here are 5 things you need to know")
- Closing lines that summarize what was just said
- "P.S." appended to a serious piece of writing

Flag every instance.

### Category 4 — Structural patterns

- **First line strength.** Read the first sentence in isolation. Does it earn the reader's attention without context? If it opens with "Today I want to share," "I'm so excited," "Recently I noticed," or any variant — flag. The first line is the most expensive real estate in any piece.
- **Last line strength.** Read the last sentence in isolation. Is it the line the reader will remember? If it summarizes, hedges, or trails off — flag.
- **Sentence length variance.** Are all sentences roughly the same length? Monotonous rhythm is an AI tell. Look for at least one short sentence (under 6 words) and one longer one in any paragraph above three sentences.
- **Decorative emojis.** Flag any emoji at the start of a line used as a bullet substitute (🔥, ✅, 🚀, 💯, ⚡, 👇). Emojis are allowed only when they ARE the point of the line.
- **Hashtag stacks.** Flag any line with more than zero hashtags unless the user's `voice-rules.md` explicitly permits them.

### Category 5 — Voice principles (from user's rules)

Read the user's `voice-rules.md`. For each rule the user has defined, check the draft against it.

If the user has a rule like "first person always," scan for any sentence in third person and flag.
If the user has "short sentences, line breaks as punctuation," flag any paragraph that's a wall of text.
If the user has "specific over abstract," flag any abstract claim without a concrete detail.

Adapt to the user's rubric — don't impose generic editorial standards.

---

## Output format

### Mode 1 (Vet) output

```
VOICE CHECK: <PASS | FAIL>

If FAIL, list violations:

Line <N>: "<the offending text>"
  Category: <banned word | hedge | AI tell | structural | voice principle>
  Issue: <one sentence>
  Suggested: <one-line rewrite, optional>

[repeat for each violation]

Summary: <N violations across <M> categories>

Want me to rewrite the flagged lines, or do you want to fix them yourself?
```

### Mode 2 (Rewrite) output

```
ORIGINAL DRAFT (with violations marked inline):
<original draft with [FLAG] markers at violations>

REWRITTEN:
<the fixed draft>

CHANGELOG:
- Line <N>: <what changed and why>
- Line <N>: <what changed and why>

Re-checked rewrite: PASS
```

### Mode 3 (Score) output

```
SCORE: <total>/<max>

Dimension breakdown:
- <Dimension 1>: <score>/10  — <one-line justification>
- <Dimension 2>: <score>/10  — <one-line justification>
[continue for all dimensions]

Flags: dimensions below 7 → <list>

Verdict: <ship | revise the flagged dimensions and re-score>
```

---

## Proactive Triggers

Surface these issues *without being asked*, even if the user only requested a basic check:

- **Draft opens with "I'm excited to share" / "Today I want to talk about" / "Recently I noticed"** → Flag. These are the three openers most likely to lose a reader by sentence two. Suggest opening with a specific moment, claim, or detail.
- **Draft ends with "What are your thoughts?" / "Let me know in the comments" / "Drop a 🔥 if you agree"** → Flag. Engagement-bait endings undermine the substance of whatever came before. Cut the ending entirely or replace with a line that earns its place.
- **Draft uses 3+ em-dashes** → Flag. Em-dash chains are the most reliable AI tell currently known. One is fine. Three is a fingerprint.
- **Draft has zero specifics** (no names, no numbers, no places, no dates) → Flag. Generic content fails. Ask the user if they can add at least one concrete detail.
- **Draft has hashtags** → Flag unless user's voice-rules.md explicitly permits them.
- **Draft uses "literally," "honestly," "genuinely," "absolutely"** → Flag. These are filler words that mark hedged confidence. Almost always cuttable.
- **Draft has a closing summary paragraph** → Flag. If the draft already said it, don't say it again. Trust the reader.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "vet this" / "voice check" / "is this on brand" | Mode 1 output — PASS/FAIL + line-level violations + offer to rewrite |
| "rewrite this in my voice" / "fix the voice" | Mode 2 output — original with flags + rewritten + changelog |
| "score this" / "rate this on the rubric" | Mode 3 output — dimension-by-dimension scores + total + flags |
| "what's wrong with this draft" | Mode 1 output, framed as diagnostic |
| User pastes a draft with no explicit instruction | Default to Mode 1 (Vet) and ask after if they want Mode 2 |

---

## Related Skills

- **cold-outreach** — Use when generating new cold emails or sequences. voice-keeper runs on the output before send. NOT for vetting existing copy.
- **landing-copy** — Use when generating new conversion copy. voice-keeper runs on the output before publish. NOT for vetting existing copy.
- **email-sequence** — Use when generating lifecycle email programs. voice-keeper runs on every email body before final.
- **rfp-engineer** — Use when responding to RFPs. voice-keeper runs on the executive summary and any prose sections.

**Hard rule:** Every writing skill in this repo treats voice-keeper as a mandatory gate. Output is not final until voice-keeper returns PASS.

---

## Limitations

Honest about what this skill does not do:

- **Does not infer voice rules.** Without the user's `voice-rules.md`, the skill asks for them inline. It does not guess.
- **Does not catch factual errors.** A draft can be voice-pure and factually wrong. Different skill.
- **Does not catch legal/compliance issues.** A draft can be voice-pure and a legal problem. Different skill.
- **Does not catch claim-substantiation issues.** "We are the #1 platform" passes voice-check if it matches the user's tone. The skill does not verify the claim.
- **Does not work on languages it doesn't read.** For Arabic or French drafts, the user supplies rules in that language, and the skill operates on that language but may miss subtleties.
- **The banned-list is exact-match by default.** If the user wants regex or stem-matching (e.g., catch "leverage," "leverages," "leveraged" with one entry), they specify the entry as a regex pattern (e.g., `/leverag(e|es|ed|ing)/i`).

---

## Companion script

`scripts/voice_check.py` runs Categories 1, 2, 3 (banned-word matching, hedge detection, AI tell detection) as a standalone Python script. Stdlib only. Useful for CI/CD or bulk-checking a content backlog. The script does NOT replace this skill — Categories 4 and 5 require the model's judgment.

Usage:
```
python scripts/voice_check.py <draft.txt> --banned ~/.claude/context/banned-list.md
python scripts/voice_check.py <draft.txt> --banned ~/.claude/context/banned-list.md --format json
```

---

## References

- [voice-rules-format.md](references/voice-rules-format.md) — what a strong `voice-rules.md` looks like, with worked examples
- [banned-list-format.md](references/banned-list-format.md) — banned-list structure, exact-match vs. regex patterns, common defaults
- [scoring-rubric-template.md](references/scoring-rubric-template.md) — sample 6-dimension rubric users can adapt
