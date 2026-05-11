# Voice Rules — Format Guide

Your `voice-rules.md` is the single most important file for voice-keeper. The skill reads this file every time it runs. The quality of the file determines the quality of every voice check.

This guide shows what a strong `voice-rules.md` looks like, with worked examples and a template at the bottom.

---

## Required sections

Your file should have at minimum these sections:

1. **The voice in one paragraph** — the elevator-pitch summary
2. **The numbered rules** — 5–12 rules, each with a good/bad example
3. **What kills the voice** — disqualifiers (the banned-list is separate, but high-level patterns live here)
4. **Optional: a scoring rubric** — used by voice-keeper Mode 3

---

## Worked example — the "Operator" voice

This is a sample voice-rules.md for a B2B operator. Use as a structural template; rewrite the content for your own voice.

### The voice in one paragraph

First person. Conversational but precise. Short sentences. Line breaks as punctuation. Silence as emphasis. The voice of someone who has been in the room, not someone who has read about being in the room. Direct without being aggressive.

### The rules

**1. First person, always**
- ✅ "I sat in a meeting last week where the CFO asked me three questions in a row I wasn't ready for."
- ❌ "Salespeople often face situations where economic buyers ask difficult questions."

**2. Specific over abstract**
- ✅ "$2.4M deal. Week 11. The CFO finally read the MSA."
- ❌ "A significant deal stalled in the late stage due to legal concerns."

**3. Short sentences, line breaks as punctuation**
- ✅ Three short lines, each on its own break, with the third one as the punch.
- ❌ One long sentence with three clauses joined by commas that does the same job but loses the rhythm.

**4. Cut the hedge**
- ✅ "The market doesn't reward speed. It rewards patience."
- ❌ "Generally speaking, in my experience, the market often tends to reward patience more than speed, although there are exceptions."

**5. Vulnerability earns its place by teaching**
- ✅ "I lost a $1.8M deal because I trusted the wrong champion. Here's what I missed."
- ❌ "Sometimes I just feel overwhelmed by how hard this is."

**6. Trust the reader**
- ✅ End on the punchline. Walk away.
- ❌ "And that just goes to show that you should always..."

**7. Show the work, don't perform expertise**
- ✅ "Here's the prompt I used. Here's the output. Here's what I changed."
- ❌ "After years of mastering this craft, I've discovered..."

**8. Last line earns its place**
The last line of every post is the line that gets remembered. Cut everything that comes after. Then cut one more line.

---

### What kills the voice (immediate disqualifiers)

- Generic openers ("In today's fast-paced world…")
- Listicle headers without payoff
- Engagement-bait endings
- Fake humility ("I'm no expert, but…")
- Hot-take openers ("Hot take:")
- Hashtag stacks
- Decorative emojis
- AI-cadence (em-dashes, "delve into," "navigate," "leverage")

### Scoring rubric (used by Mode 3)

When self-vetting, score 1–10 on each dimension:

| Dimension | 10/10 looks like |
|---|---|
| **Specificity** | Names a concrete moment, deal, person, or number |
| **Concision** | Every sentence earns its place |
| **First-person** | Reads like a real human telling a real story |
| **Practitioner credibility** | Could only be written by someone who lived it |
| **Last line** | The last line is the line you remember |
| **Voice consistency** | Reads like the same person across paragraphs |

If any dimension scores below 7, rewrite that dimension before publishing.

---

## Template you can copy

Save as `~/.claude/context/voice-rules.md`. Replace everything in `[brackets]`.

```markdown
# Voice Rules

## The voice in one paragraph

[2-4 sentences describing your voice. Be specific. "Professional but friendly" is not specific. "First person, short sentences, dry humor, never performs expertise" is specific.]

## The rules

**1. [Rule name]**
- ✅ [Good example]
- ❌ [Bad example]

**2. [Rule name]**
- ✅ [Good example]
- ❌ [Bad example]

[Continue for 5–12 rules total. Each rule should be distinguishable from the others — if two rules say roughly the same thing, merge them.]

## What kills the voice

- [Pattern 1]
- [Pattern 2]
- [Pattern 3]

## Scoring rubric

| Dimension | 10/10 looks like |
|---|---|
| **[Dimension 1]** | [What perfect looks like] |
| **[Dimension 2]** | [What perfect looks like] |
| **[Dimension 3]** | [What perfect looks like] |
| **[Dimension 4]** | [What perfect looks like] |
| **[Dimension 5]** | [What perfect looks like] |
| **[Dimension 6]** | [What perfect looks like] |

If any dimension scores below 7, rewrite that dimension before publishing.
```

---

## How to get this file right

**1. Start by reading 10 of your own best pieces.** Don't write the rules first. Read what you've actually published that worked, and extract the patterns.

**2. Be specific about what's good.** "Conversational" is too vague. "Conversational like texting a smart friend — never like a boardroom presentation" is specific.

**3. Be specific about what's bad.** Same logic. "Avoid corporate speak" is vague. "Never use 'leverage,' 'streamline,' 'unlock'" is specific.

**4. Update the file as you learn.** Voice evolves. Re-read this file monthly. Cut rules that no longer apply. Add rules you learned from posts that worked or flopped.

**5. Keep it under 200 lines.** A 600-line voice guide is a 600-line tax on every voice check. Lean is better.
