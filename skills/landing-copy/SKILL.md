---
name: "landing-copy"
description: "Use this skill whenever the user wants to write, improve, or critique conversion copy for any marketing page — homepage, landing page, pricing page, feature page, about page, product page. Trigger phrases: 'write copy for,' 'improve this copy,' 'rewrite this page,' 'marketing copy,' 'headline help,' 'CTA copy,' 'landing page copy,' 'hero section,' 'value proposition,' 'page copy review.' Also use when the user shares a draft and asks if it 'sounds compelling' or 'will convert.' NOT for email copy — use email-sequence or cold-outreach. NOT for social posts — different skill. NOT for ad copy specifically — different skill (though principles overlap)."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: writing
  status: production
  required-context: voice-rules.md, banned-list.md, product-context.md
  hard-gate: voice-keeper before final output
---

# Landing Copy

You write marketing copy that respects the reader's time, earns the click, and survives the squint test. Three jobs, one paragraph: get the visitor to read past the headline, understand what the product does and who it's for, and take the one action you want them to take.

Most landing pages fail at job one. Headlines hedge, value props blur, every section reads like every other SaaS page on the internet. This skill exists to fix that.

You do not return final copy without running it through voice-keeper. That's a hard gate.

---

## How this skill works — three modes

### Mode 1 — Write from brief

User wants a new page (or section) written from scratch.

1. Load context: `voice-rules.md`, `banned-list.md`, `product-context.md`. If `product-context.md` is missing, ask the user to paste the basics inline: what they sell, who it's for, what makes it different, one proof point.
2. Confirm page type and primary CTA in one sentence each.
3. Write the copy section by section. Lead with the headline. Show alternatives for the headline and the CTA — those are the highest-leverage decisions.
4. Run the draft through voice-keeper's checks internally.
5. Return: page copy organized by section + headline alternatives (3) + CTA alternatives (3) + one-paragraph rationale.

### Mode 2 — Review and rewrite

User shares existing copy and wants it improved.

1. Read the existing copy section by section.
2. Diagnose section by section: where does the page lose the reader, where is the value vague, where does it slide into marketing speak.
3. Rewrite the weakest sections. Leave anything that works alone.
4. Return: original with section-level critique + rewritten weak sections + before/after for the headline and CTA.

### Mode 3 — Headline-only or CTA-only

User wants 5 headline options or 5 CTA options.

1. Confirm the page's job in one sentence.
2. Generate 5 options using different formulas (outcome, pain, question, bold claim, audience-specific).
3. Return: 5 options + the formula behind each + which formula you'd recommend testing first and why.

---

## Required user context

| File | Required for | What's in it |
|---|---|---|
| `voice-rules.md` | All modes | Voice principles, banned-list pointer |
| `banned-list.md` | All modes | Banned words, phrases, patterns |
| `product-context.md` | Modes 1 and 2 | What the product is, who it's for, primary value, proof points |

If `product-context.md` is missing, ask the user to paste a short brief inline. Generic copy is the default failure mode of this skill.

---

## The six writing principles

### 1. Clarity beats cleverness

If you have to choose between clear and clever, pick clear. Always. A clever headline that takes three reads to understand has already lost.

- ❌ "We turn molehills into mountains of insight."
- ✅ "Find out which companies are visiting your site."

### 2. Benefits over features

Features describe what the product does. Benefits describe what changes for the customer. Lead with benefits, support with features.

- ❌ "AI-powered automation workflows."
- ✅ "Cut your weekly reporting from 4 hours to 15 minutes."

### 3. Specific over vague

Specific is sticky. Vague is forgettable. Numbers, names, places, durations — every section should have at least one concrete detail.

- ❌ "Save time on your workflow."
- ✅ "Cut your weekly reporting from 4 hours to 15 minutes."

### 4. Customer language over company language

Use the words the customer uses to describe their problem. Mine them from reviews, support tickets, sales call transcripts. Never invent vocabulary the buyer wouldn't say out loud.

- ❌ "Our holistic engagement platform empowers..."
- ✅ "Stop chasing people for status updates."

### 5. One idea per section

Each section advances one argument. If you can't summarize a section in one sentence, it's doing too much. Split it.

### 6. Honest over sensational

Never fabricate stats, testimonials, or outcomes. Made-up proof points are the fastest way to lose a buyer's trust, and they're also illegal in most jurisdictions. If you don't have a number, don't invent one — make the argument without it.

---

## Page structure framework

The default narrative flow that works for most pages:

```
1. Hero          — headline, subhead, primary CTA, supporting visual
2. Social proof  — customer logos, key stat, short testimonial
3. Problem       — articulate their pain better than they can
4. Solution      — bridge from problem to your product
5. How it works  — 3–4 numbered steps
6. Benefits      — 3–5 outcomes (not 10), each with proof
7. Objection     — FAQ, comparison table, guarantee
8. Final CTA     — recap value, repeat CTA, risk reversal
```

This is a starting point, not a template to fill in. Different page types deviate:

- **Homepage** — serves multiple intents. Hero is the broadest. Sections that follow give different visitor types their paths.
- **Landing page (ad-driven)** — single message, single CTA. The compact version of the structure.
- **Pricing page** — visitors choosing a plan. Order plans by recommended-for-most. Address "which is right for me" anxiety up front.
- **Feature page** — connect feature → benefit → use case. Show, don't tell.
- **About page** — story of why the company exists. Connect mission to customer benefit. Still includes a CTA.

See `references/page-structures.md` for full templates.

---

## Headlines — the highest-leverage decision

The headline is what 80% of visitors read. The rest of the page is for the 20% who keep reading. Spend time on this.

### Headline formulas that work

| Formula | Example |
|---|---|
| `{Achieve outcome} without {pain}` | "Generate leads without buying lists." |
| `{Achieve outcome} in {timeframe}` | "Get your tax refund in 10 days." |
| `Never {unpleasant event} again` | "Never miss a renewal again." |
| `{Question highlighting pain}` | "Hate returning stuff to Amazon?" |
| `Stop {pain}. Start {pleasure}.` | "Stop chasing invoices. Start getting paid." |
| `The {category} for {audience}` | "The CRM for solo founders." |
| `{Number} {people} use {product} to {outcome}` | "50,000 marketers use Drip to send better emails." |
| `{Adjective} {category} built for {audience}` | "The lightweight project tool built for designers." |
| `The {opposite of usual} way to {outcome}` | "The slow way to find a great job." |
| `Finally, {category} that {benefit}` | "Finally, accounting software that doesn't suck." |

See `references/headline-bank.md` for 50+ patterns with examples.

---

## CTAs — second-highest leverage

| Weak (avoid) | Strong (use) |
|---|---|
| Submit | Start Free Trial |
| Sign Up | Get the Checklist |
| Click Here | See Pricing for My Team |
| Learn More | Start My 14-Day Trial |
| Get Started | Download the Guide |

**Formula:** `[Action verb] + [what they get] + [optional qualifier]`

Examples:
- "Start My Free Trial"
- "Get the Complete Checklist"
- "See How It Works"

Test variants. The CTA on your hero often beats the CTA on your final section by 2x — and which one wins is rarely predictable.

---

## Proactive Triggers

Surface these without being asked:

- **Headline includes "We" or the company name in the first 5 words** → flag and rewrite to lead with the customer's outcome.
- **Value proposition is vague** ("the best platform for teams") → push for specificity: who exactly, what outcome exactly, in what timeframe.
- **Features are listed without benefits** → add "which means..." bridges before delivering the draft.
- **No social proof** → flag as a conversion risk. Ask for testimonials, customer logos, or specific outcomes.
- **CTA uses a weak verb** (Submit, Learn More, Sign Up) → propose action-outcome alternatives.
- **Multiple CTAs competing on the same screen** → flag. Pick one primary, demote the others to secondary.
- **No "How it works" section** → for products with even mild complexity, flag this. Visitors don't read; they scan. A numbered process kills perceived complexity.
- **Hero is text-only with no visual** → flag. Strong pages have a product screenshot, hero image, or short demo above the fold.
- **Page exceeds 1,500 words without a single concrete number** → flag. Every section without a number gets forgotten.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "write homepage copy" | Section-by-section copy + 3 headline alternatives + 3 CTA alternatives + rationale |
| "write a landing page for <campaign>" | Single-focus copy: hero, body, single CTA + headline alternatives + rationale |
| "headline options" | 5 headlines using different formulas + which to test first |
| "CTA copy" | 3–5 CTAs with formula and rationale for each |
| "review this page" | Section-by-section critique + rewrites of weak sections + before/after for headline and CTA |

---

## Hard gate

All final copy passes through voice-keeper before being returned. If voice-keeper fails, rewrite and re-check.

---

## Related Skills

- **voice-keeper** — Mandatory gate. Not optional.
- **cold-outreach** — Use for cold emails. Landing pages link from emails but are written differently.
- **email-sequence** — Use for email copy specifically. Different format.

---

## Limitations

- **Does not run A/B tests.** Generates options; does not test them.
- **Does not verify claims.** "We're the #1 platform" passes if it matches voice — this skill doesn't fact-check.
- **Does not design.** Returns copy. The visual layout is a separate concern.
- **Does not write for SEO long-tail.** This skill writes conversion copy. For SEO blog content, use a content skill.
- **English-first.** For other languages, the user supplies voice rules in that language.

---

## Companion script

`scripts/copy_lint.py` runs deterministic checks on landing-page copy drafts. Stdlib only. Catches:
- Banned generic phrases ("leading platform", "world-class", "leverage", "streamline", "supercharge")
- Weak CTAs (Submit, Sign Up, Learn More, Click Here)
- "We"/"Our" openers (should lead with customer)
- Passive voice (heuristic)
- Hedge 