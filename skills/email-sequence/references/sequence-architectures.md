# Sequence Architectures

Full architecture templates per sequence type, with cadence, exit conditions, and email-by-email purpose.

---

## Welcome / Onboarding sequence

**Trigger:** New email subscriber opts in.
**Goal:** Deliver promised value, set expectations, qualify subscriber, build first habit.
**Length:** 3–5 emails over 1–2 weeks.

### Architecture

```
Email 1 — Day 0       — Deliver the lead magnet + set expectations
Email 2 — Day +1      — One specific tip or insight tied to the lead magnet
Email 3 — Day +3      — Story or case study showing the value
Email 4 — Day +7      — Soft pitch toward your core product + qualifying question
Email 5 — Day +14     — Final welcome email; transitions to nurture stream
```

### Per-email purpose

| Email | Subject pattern | Body purpose | CTA |
|---|---|---|---|
| 1 | `Here's <lead magnet>` | Deliver promised content; one-paragraph welcome | Open the lead magnet |
| 2 | `One thing about <topic>` | Specific tip that adds value beyond the magnet | Reply with a question (qualifier) |
| 3 | `How <customer> solved <problem>` | Story-based case study | Read full case study |
| 4 | `Have you tried <product>?` | Soft pitch + clear benefit + qualifier | See how it works |
| 5 | `Thanks for being here` | Transition into nurture; set expectations | Read your favorite recent piece |

### Exit conditions

- Subscriber takes the goal action (signs up, books a call) → exit to next sequence
- Subscriber unsubscribes → off all sends
- After Email 5 → graduate to nurture stream

---

## Nurture / Lead Nurture sequence

**Trigger:** Lead enters mid-funnel (downloaded an asset, attended a webinar, completed onboarding step).
**Goal:** Educate, build trust, move toward sales-ready.
**Length:** 5–8 emails over 4–6 weeks.

### Architecture

```
Email 1 — Day 0       — Topic intro tied to entry signal
Email 2 — Day +5      — Deep-dive on a specific subtopic
Email 3 — Day +10     — Customer story or proof point
Email 4 — Day +15     — Common objection addressed
Email 5 — Day +21     — Tactical content (worksheet, framework, template)
Email 6 — Day +28     — Direct ask: "Ready for a conversation?"
Email 7 — Day +35     — Re-engagement if no action yet (different angle)
Email 8 — Day +42     — Graduate or move to long-cycle nurture
```

### Key principle

Each email should be valuable on its own. A nurture sequence is not "let me re-pitch you 8 times." It's "let me earn the right to ask by being useful 7 times first."

### Exit conditions

- Lead takes a sales action → exit to sales sequence
- Lead unsubscribes → off all sends
- After Email 8 → graduate to monthly newsletter

---

## Trial Conversion sequence

**Trigger:** Free trial starts.
**Goal:** Convert to paid before trial ends.
**Length:** 4–6 emails timed to trial length (typically 14-day trial).

### Architecture for a 14-day trial

```
Email 1 — Day 0  (trial start)        — Welcome + first-action guidance
Email 2 — Day +2                       — First-value email: "Here's what to try first"
Email 3 — Day +5                       — Activation email: deeper feature use case
Email 4 — Day +9                       — Social proof + 5 days remaining
Email 5 — Day +12                      — Last-chance email: 2 days remaining + offer to talk
Email 6 — Day +14 (trial expires)     — Final email + upgrade CTA + offer to extend trial if needed
```

### Per-email purpose

| Email | Send | Purpose |
|---|---|---|
| 1 | Day 0 | Reduce activation friction. Show the simplest first win. |
| 2 | Day 2 | Drive feature adoption. Tie a specific feature to a benefit they care about. |
| 3 | Day 5 | Deepen usage. Show an advanced workflow. |
| 4 | Day 9 | Add social proof. Show what customers like them have achieved. |
| 5 | Day 12 | Create urgency. Offer to extend or jump on a call to discuss fit. |
| 6 | Day 14 | Last chance. Make upgrading frictionless. Offer trial extension as a fallback. |

### Exit conditions

- Upgrades to paid → exit to onboarding for paid users
- Asks for trial extension → branch to extended-trial sequence
- Doesn't upgrade → graduate to re-engagement after 30 days

---

## Re-engagement sequence

**Trigger:** Subscriber has been inactive (no opens, no clicks) for 60–90 days.
**Goal:** Win them back or clean the list.
**Length:** 3 emails over 1–2 weeks.

### Architecture

```
Email 1 — Day 0       — "We miss you" + ask if they still want to hear from you
Email 2 — Day +5      — Offer something valuable (best content, exclusive offer)
Email 3 — Day +10     — Final email: "Last call — confirm you want to stay or you'll be removed"
```

### Per-email purpose

| Email | Subject | Body purpose |
|---|---|---|
| 1 | `Are you still there?` | Acknowledge the silence. Ask directly. Provide a one-click "stay" or "unsubscribe" path. |
| 2 | `One last thing` | Give them a reason to re-engage. Best content, best offer, something fresh. |
| 3 | `Removing you next week` | Final notice. Clean unsubscribe path. Re-engagement requires a click. |

### Exit conditions

- Subscriber clicks anything → marked as engaged, return to main stream
- After Email 3 with no engagement → removed from all sends (list hygiene)

**Why this matters:** Inactive subscribers hurt deliverability more than they help reach. A 50,000-subscriber list with 30,000 actives outperforms a 50,000-subscriber list with 20,000 actives and 30,000 dead weight.

---

## Post-purchase sequence

**Trigger:** Order placed or first paid invoice.
**Goal:** Reduce buyer's remorse, drive activation, set up next purchase.
**Length:** 3–5 emails over 2–4 weeks.

### Architecture

```
Email 1 — Day 0       — Order confirmation + welcome + first-action guidance
Email 2 — Day +2      — "Here's what's next" — drive immediate value
Email 3 — Day +7      — Review request (if appropriate)
Email 4 — Day +14     — Power-user tip / advanced feature
Email 5 — Day +28     — Cross-sell or upsell suggestion based on usage
```

### Critical rule

Don't ask for a review (Email 3) until the customer has had time to actually experience value. Asking for a review on Day 1 is begging — kills response rate and brand.

---

## Launch sequence (product or feature)

**Trigger:** Confirmed launch date.
**Goal:** Build anticipation, drive launch-day action, sustain momentum.
**Length:** 3–5 emails over 1–2 weeks.

### Architecture

```
Email 1 — Day -7      — Tease: "Something big coming"
Email 2 — Day -3      — Announce: "Here's what's coming"
Email 3 — Day 0       — Launch: "It's live"
Email 4 — Day +3      — Reinforce: "X people have already tried it"
Email 5 — Day +7      — Last call: "Launch pricing ends Friday"
```

### Per-email purpose

| Email | Subject | Body purpose |
|---|---|---|
| 1 (tease) | `Something big next week` | Build anticipation; no specifics yet |
| 2 (announce) | `Here's what we built` | Reveal what it is + why; no purchase yet |
| 3 (launch day) | `It's live: <product>` | Drive immediate action; clear CTA |
| 4 (social proof) | `Day 3 update: <number> have tried it` | Reinforce momentum; show traction |
| 5 (last call) | `Launch pricing ends Friday` | Create urgency around launch-specific offer |

---

## Abandoned cart sequence

**Trigger:** Cart created, abandoned (no purchase within 1 hour).
**Goal:** Recover the sale.
**Length:** 1–3 emails within 24–72 hours.

### Architecture

```
Email 1 — +1 hour       — "Did something go wrong?" + cart link
Email 2 — +24 hours     — "Your cart is still here" + social proof + maybe small incentive
Email 3 — +72 hours     — "Last chance" + offer or expiration warning
```

### Critical rule

Cart abandonment recovers 10–30% of lost sales when done well. Don't be aggressive — three emails is the maximum. Beyond that, you train people to ignore cart-abandonment emails.

---

## Win-back sequence (churned customer)

**Trigger:** Customer cancels or subscription expires.
**Goal:** Bring them back with a discounted offer.
**Length:** 2–3 emails over 1 week.

### Architecture

```
Email 1 — Day 0         — "Sorry to see you go" + ask why + offer help if they had issues
Email 2 — Day +5        — "Want to come back?" + discount or special offer
Email 3 — Day +10       — Final offer: "Last chance — X% off if you reactivate by Friday"
```

### Per-email purpose

| Email | Purpose |
|---|---|
| 1 | Acknowledge their departure. Ask for feedback. Provide a graceful exit. |
| 2 | Offer a reason to reconsider. Discount is fine. Reframed product positioning is better. |
| 3 | Create urgency without manipulation. Honor the deadline. |

---

## Cross-sequence rules

These apply to every sequence:

### 1. One ask per email

Multiple CTAs cut conversion roughly in half each. Pick the single most important action per email.

### 2. Exit conditions are part of the architecture

Every sequence must define when subscribers exit. Sequences without exit conditions become spam.

### 3. Subject line is the only top-funnel metric

Subject earns the open. Body earns the click. CTA earns the conversion. Optimize in that order.

### 4. Cadence respects attention

Welcome sequences fire fast (the subscriber is paying attention). Nurture sequences slow down (you're not in their head every day). Re-engagement sequences are infrequent (they're checked out).

### 5. Test variations within sequences, not across them

A/B test the first email of a welcome sequence against itself, not against a different sequence's first email. Cross-sequence comparisons confound everything.

### 6. Track per-email conversion, not just sequence-level

Sequences fail at specific emails. Knowing which email loses subscribers tells you where to fix.
