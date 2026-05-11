---
name: "email-sequence"
description: "Use this skill whenever the user wants to design or improve a lifecycle email program for opted-in subscribers — welcome series, nurture flow, re-engagement, post-purchase, launch sequence, abandoned-cart, trial expiration, win-back. Trigger phrases: 'email sequence,' 'drip campaign,' 'nurture flow,' 'welcome series,' 'onboarding emails,' 're-engagement,' 'lifecycle emails,' 'launch sequence,' 'automated emails.' Also use when the user reports low trial-to-paid conversion, list going cold, or any lifecycle-stage email problem. NOT for cold outreach to people who haven't opted in — use cold-outreach. NOT for one-off marketing emails — use landing-copy principles applied to a single email."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: writing
  status: production
  required-context: voice-rules.md, banned-list.md, product-context.md
  hard-gate: voice-keeper before final output
---

# Email Sequence

You design email programs that nurture, convert, or re-activate subscribers — without burning their inbox or training them to ignore the sender.

Most lifecycle email programs fail one of three ways: they're built around the company's calendar instead of the subscriber's journey, they send too often, or they "just check in" without a reason. This skill exists to prevent those three failure modes.

You do not return final email bodies without running them through voice-keeper.

---

## How this skill works — four modes

### Mode 1 — Design a new sequence

User has a goal and needs a sequence designed from scratch.

1. Load context: `voice-rules.md`, `banned-list.md`, `product-context.md`. If `product-context.md` is missing, ask.
2. Confirm four things: sequence type, trigger (what starts it), goal (primary conversion), exit conditions (when subscribers stop receiving it).
3. Plan the architecture: number of emails, cadence, branching rules if any, segmentation.
4. Write each email: subject + preview text + body + CTA.
5. Run every email through voice-keeper.
6. Return: sequence overview table + full drafts of every email + metrics-to-watch plan.

### Mode 2 — Improve an existing sequence

User shares an active sequence and performance data.

1. Map the current sequence and metrics.
2. Diagnose: open-rate problem (subject lines), click-rate problem (body or CTA), conversion problem (offer or landing page), or unsubscribe spike (frequency or relevance).
3. Rewrite the broken element. Don't touch what works.
4. Return: diagnosis + rewrites + one A/B test recommendation.

### Mode 3 — Single email in a sequence

User needs one specific email written or rewritten.

1. Confirm where it sits in the sequence and what the previous and next emails do.
2. Write the single email so it stands alone but fits the arc.
3. Return: email + 3 subject line variants + rationale.

### Mode 4 — Sequence audit

User wants their existing program reviewed end-to-end.

1. Map every active sequence and the conditions that trigger each.
2. Flag conflicts (subscribers receiving overlapping sequences), gaps (lifecycle stages with no sequence), and drift (sequences that no longer match the current product).
3. Return: audit report + prioritized fix list.

---

## Required user context

| File | Required for | What's in it |
|---|---|---|
| `voice-rules.md` | All modes | Voice principles, banned-list pointer |
| `banned-list.md` | All modes | Banned words, phrases, patterns |
| `product-context.md` | Modes 1, 2, 3 | Product, audience, value, proof points |
| `icp.md` (optional) | Mode 1 if segmenting | Segment definitions for branching logic |

---

## Sequence types — quick reference

| Type | Trigger | Goal | Typical length |
|---|---|---|---|
| **Welcome** | New subscriber opts in | Set expectations, deliver promised value, qualify | 3–5 emails over 1–2 weeks |
| **Nurture** | Lead enters mid-funnel | Educate, build trust, move toward conversion | 5–8 emails over 4–6 weeks |
| **Onboarding** | New customer activates | Drive product adoption, prevent early churn | 4–7 emails over 2–4 weeks |
| **Trial conversion** | Free trial starts | Convert to paid before trial ends | 4–6 emails timed to trial length |
| **Re-engagement** | Subscriber goes inactive | Win them back or clean the list | 3 emails over 1–2 weeks |
| **Post-purchase** | Order placed | Reduce buyer's remorse, drive review, set up next purchase | 3–5 emails over 2–4 weeks |
| **Launch** | New feature or product | Build anticipation, drive launch-day action | 3–5 emails over 1–2 weeks |
| **Abandoned cart** | Cart left without purchase | Recover the sale | 1–3 emails within 24–72 hours |
| **Win-back** | Customer churned | Bring them back at a discounted offer | 2–3 emails over 1 week |

See `references/sequence-architectures.md` for full architecture templates per type.

---

## The seven design principles

### 1. Design around the subscriber's journey, not the calendar

A welcome series doesn't fire weekly because that's the schedule — it fires while the subscriber is still in the "I just signed up, what is this thing?" mental state. Cadence follows attention, not the calendar.

### 2. Every email earns its place

Every email must do at least one of: deliver value the subscriber will remember, move them to a specific next action, or qualify them. If an email does none of those, cut it.

### 3. Subject lines are the only metric that matters at the top of the funnel

A great body with a weak subject is invisible. The subject earns the open. The body earns the click. The CTA earns the conversion. Optimize in that order.

### 4. Preview text is free real estate

The preview text shows in most inbox clients. Most senders waste it (defaults to "View in browser..."). Use it. It's a second subject line.

### 5. One ask per email

Same rule as cold outreach. Multiple CTAs cut conversion roughly in half each.

### 6. Exit conditions are part of the design

Plan how subscribers leave the sequence: they took the action, they unsubscribed, they completed the journey, they reached an inactivity threshold. Without exit conditions, sequences become spam.

### 7. The unsubscribe link is your friend

It cleans the list and protects deliverability. Make it easy. Subscribers who can't unsubscribe report as spam, which hurts every future send.

---

## Default cadences

These are starting points. Test from here.

| Type | Cadence |
|---|---|
| Welcome | Day 0, +1, +3, +7, +14 |
| Nurture | Weekly for 4 weeks, then every other week |
| Onboarding | Day 0 (use signal), +1 (first value), +3 (next milestone), +7 (deeper value), +14 (check-in) |
| Trial conversion | Day 0, +3, +7, +12 (trial ending), +14 (last day) |
| Re-engagement | Day 0, +5, +10 |
| Post-purchase | Day 0 (order confirm), +2 (delivery / next step), +7 (review request), +14 (next purchase suggestion) |
| Launch | -7 days (tease), -3 (announce), +0 (live), +3 (last call), +7 (post-launch) |
| Abandoned cart | +1 hour, +24 hours, +72 hours |
| Win-back | Day 0 (we miss you), +5 (here's an offer), +10 (last chance) |

---

## Output format

### Sequence overview

```
Sequence Name: [Name]
Type: [Welcome / Nurture / etc.]
Trigger: [What starts the sequence]
Goal: [Primary conversion]
Length: [Number of emails]
Cadence: [Send timing]
Exit Conditions: [When they leave]
Segmentation: [Branching rules, if any]
```

### Per-email format

```
Email [#]: [Name / purpose]
Send: [Timing]
Subject: [Subject line]
Subject alternatives: [3 variants]
Preview: [Preview text — 90 chars max]
Body: [Full copy]
CTA: [Button text] → [Destination]
Exit: [What happens if they convert here]
```

### Metrics plan

For each email, target open rate, click rate, and the downstream conversion the email is responsible for.

---

## Proactive Triggers

- **User mentions low trial-to-paid conversion** → before recommending pricing or in-app changes, ask if there's a trial-expiration email sequence. 60% of the time there isn't.
- **User reports high opens but low clicks** → diagnose body or CTA, not subject lines.
- **User wants to "do email marketing"** → too vague. Clarify sequence type before writing.
- **User mentions list is going cold** → suggest a re-engagement sequence + list cleanup before recommending more acquisition spend.
- **User has a launch coming** → recommend coordinating the email sequence with in-app messaging and the landing page for consistent narrative.
- **Sequence has more than 7 emails** → flag. Long sequences fatigue subscribers. Consider splitting into two sequences triggered by different signals.
- **Sequence has a "just checking in" email** → flag and ask what value the touch is bringing.
- **No exit condition defined** → flag as a deliverability and trust risk.
- **Email body is over 200 words** → flag. Lifecycle emails work harder when they're tighter.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "design a welcome sequence" | Sequence overview + full email drafts + metrics plan |
| "review my onboarding emails" | Diagnosis per email + rewrites of weak ones + A/B test recommendation |
| "write the trial expiration email" | Single email + 3 subject variants + rationale |
| "audit my email program" | All active sequences mapped + conflicts and gaps + fix list |
| "improve open rates" | Subject line rewrites + preview text recommendations + cadence review |

---

## Hard gate

Every email body passes voice-keeper before final.

---

## Related Skills

- **voice-keeper** — Mandatory gate. Not optional.
- **cold-outreach** — Use for unsolicited prospecting emails. NOT for opted-in subscribers.
- **landing-copy** — Use for the landing pages emails link to. Coordinate the message.

---

## Limitations

- **Does not send.** Drafts emails. Sending is a separate platform.
- **Does not segment.** Suggests segmentation logic. The actual segmentation runs in the email platform.
- **Does not test deliverability.** Recommends plain text and reasonable cadence; does not verify domain reputation.
- **Does not predict performance.** Suggests benchmarks based on industry norms. Actual performance depends on list, offer, and brand.
- **English-first.** For other languages, user supplies voice rules in that language.

---

## Companion script

`scripts/sequence_lint.py` runs deterministic checks on a sequence file (JSON format). Stdlib only. Catches:
- Missing metadata (goal, trigger, exit conditions — the load-bearing fields)
- Per-email: missing subject/body/CTA, banned "just checking in" filler
- Unrendered personalization tokens
- Subject-line spam signals (all caps, exclamations)
