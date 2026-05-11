# Demo Script Patterns

How to structure a technical demo so it actually moves a deal. Most SE demos lose the customer in the first 5 minutes by demoing too much, too fast, before earning the right.

This file is the structural playbook.

---

## The four-part demo structure

Every demo, regardless of product, follows this shape:

```
1. Frame    — 3-5 min — Set up why we're here, what you'll see
2. Beat 1   — 5-10 min — The single most important capability for THIS customer
3. Beats 2-3 — 10-15 min — Supporting capabilities tied to their priorities
4. Close    — 5-10 min — Recap, address objections, agree on next step
```

A 45-minute demo has at most **3 beats**. More than 3 dilutes the message and exhausts the audience.

---

## Part 1 — The frame (3–5 minutes)

The frame is where most demos die.

**Bad frame** (the default):
- "Thanks for having us. Let me share my screen."
- "Quick intro: we're [Company], founded in [year], we have [N] customers..."
- "Here's the product login page..."

This loses the room. The customer's already seen vendor intros. They want to know what you'll show and why it matters.

**Good frame:**
- "Based on our discovery, the three things that matter most for your team are [X, Y, Z]."
- "What I'll show you in the next 35 minutes is exactly how we handle those three."
- "Pause me anytime — this works best as a conversation."
- "And before we start, can each of you tell me what success looks like for this hour?"

The good frame:
- References discovery (proves you listened)
- Sets time expectations (lowers anxiety)
- Invites interruption (signals you're not on autopilot)
- Asks what success looks like (calibrates in real time)

---

## Part 2 — Beat 1: the keystone

Beat 1 is the most important capability for this specific customer, demonstrated end-to-end.

**Critical rule:** This is NOT a feature tour. This is a workflow tour.

Walk through how the customer's specific use case plays out in the product, from input to outcome. Use their data structures, their terminology, their workflow.

### Worked example

**Scenario:** Sales analytics tool. Customer's #1 priority from discovery: "real-time pipeline visibility."

**Bad demo (feature tour):**
- "Here's the pipeline dashboard. You can filter by stage, by rep, by region..."
- "Here's our reporting builder. You can drag and drop fields..."
- "And here's the alerts system. You can configure thresholds..."

**Good demo (workflow tour):**
- "Let me show you how your Monday morning would change."
- [Opens dashboard pre-populated with sample data matching the customer's structure]
- "Your team has 80 active deals. Here are the 12 that changed value over the weekend — those are the ones you'd want to dig into first."
- [Clicks into a deal]
- "Here's the activity feed for this deal — every email, meeting, and stage change since last Monday. Your rep doesn't have to remember anything; the system replayed it."
- "And before your 9 AM team meeting, the system has already generated this brief for you to use as the agenda."

Same product. Same features. Completely different impact. The workflow tour shows the customer what their world looks like — not what your product does.

---

## Part 3 — Beats 2 and 3: supporting capabilities

Each subsequent beat ties to another priority from discovery. Same workflow-tour pattern.

**Beat 2** — typically the second-most-important capability
**Beat 3** — typically a "wow" moment or a differentiator

For Beat 3 specifically, consider showing something the competitor can't do — but only if it maps to a customer priority. A differentiator that doesn't connect to a stated priority is irrelevant.

---

## Part 4 — Close (5–10 minutes)

The close has three jobs:

### 1. Recap

Briefly recap the three beats and tie back to discovery:

- "You said the three priorities were [X, Y, Z]."
- "We just walked through how each one works."
- "What other questions do you have on those?"

### 2. Address objections

Most demos surface objections during the walkthrough. The close is where you handle them explicitly. Three response strategies (see `objection-response-frameworks.md`):
- Acknowledge and redirect
- Reframe the requirement
- Address the root cause

### 3. Agree on next steps

End with a specific, mutually-agreed next step:
- "Based on what we just covered, what's the right next step?"
- "Would a deeper dive on [specific area] be useful, or are we ready to talk about a POC?"
- "Who else on your team should see this before we move forward?"

Never end a demo with "let us know what you think." That's not a next step. It's the customer's job to push the deal forward, which they won't.

---

## Stakeholder-specific talking points

Different attendees in the room care about different things. Calibrate beats to the room.

| Stakeholder | What they care about | Demo emphasis |
|---|---|---|
| **CEO / executive sponsor** | Business outcome, ROI, strategic fit | Lead with outcomes, brief on workflows |
| **CRO / VP Sales** | Rep productivity, pipeline visibility, forecast | Show how reps' lives change; show forecast accuracy |
| **CTO / VP Engineering** | Architecture, security, performance, extensibility | Spend time on integration; show API; show security model |
| **Operations / RevOps** | Process automation, data quality, reporting | Show end-to-end workflows; show admin interface |
| **End user (IC)** | Time saved, ease of use, fit with current habits | Walk through their literal day; show shortcuts |
| **Procurement / Legal** | Contract terms, deployment options, compliance | Brief on deployment, security; have a one-pager ready |

If multiple stakeholder types are in the room, structure beats to give each type one moment. A demo where the CEO sees zero outcomes and the IC sees zero workflows is a demo where neither champions the deal afterward.

---

## Objection-handling within the demo

Objections come up live. Don't deflect them — handle them or commit to handling them.

| Objection type | In-demo response |
|---|---|
| "We need [feature X], do you support it?" | Pull it up; show it; if you don't have it, acknowledge and pivot. Don't fake. |
| "How does this compare to [competitor]?" | Brief honest comparison; redirect to the customer's specific priority. Avoid trash-talk. |
| "What about [edge case]?" | Acknowledge the edge case; commit to a specific follow-up if you can't demo live |
| "Will this work at our scale?" | Show real numbers from customers at similar scale; commit to performance benchmarks in a POC |
| "Can we customize [X]?" | Show the customization model; be honest about what requires development vs. configuration |

The pattern: acknowledge, address what you can, commit to specific follow-up for what you can't. Never bluff.

---

## Failure-mode playbook

What to do when things go wrong mid-demo.

### Demo environment breaks

- Stay calm. "Let me try this one more time — the demo environment is acting up. While it loads, let me describe what you would see..."
- Have a video backup ready for the most important beats
- Pre-record the keystone workflow as insurance for high-stakes demos

### Hostile question lands

- Don't defend immediately. "That's a fair question — let me make sure I understand what you're asking..."
- Restate the underlying concern in your own words
- Answer the real question, not the surface question

### Customer is silent / disengaged

- Stop demoing. "I'm noticing the room got quiet. Is what I'm showing you matching what you're looking for?"
- Ask a direct question
- Be willing to pivot mid-demo if the prepared script isn't landing

### Running out of time

- Cut beats, never compress the close. The close is where deals advance.
- "We have 10 minutes left. I want to make sure we end with clear next steps. Let me skip [the planned third beat] unless someone wants to see it, and go to the recap."

### Customer asks you to demo something you didn't plan

- Take the request seriously
- If you can show it live, show it
- If you can't, commit to a specific follow-up: "I want to give that a real answer instead of guessing. Let me follow up by Thursday with a specific walkthrough."

---

## What to avoid

| Anti-pattern | Why it fails |
|---|---|
| Feature-by-feature tour | Customer remembers nothing; no connection to their world |
| Demoing every product capability | Diluted message; some features actively confuse the picture |
| "Magic moment" demos that don't tie to priorities | Impressive but irrelevant |
| Reading the screen ("And here you can see the dashboard, which shows...") | Patronizing; customer can read |
| Skipping discovery review at the start | Wastes the work you already did; customer feels unheard |
| Demoing without rehearsing | Stumbles destroy credibility |
| Closing without a specific next step | Deal stalls; you've lost momentum |

---

## Rehearsal — the difference between good and great

The best SE demos look effortless. They aren't. They're rehearsed three times before the first customer sees them.

**Pre-demo rehearsal checklist:**
- Walk through the demo end-to-end at full speed, on your own
- Time each beat — cut if you're over
- Test every click, every screen, every transition
- Have your data prepared (don't show "test_user_123" — show realistic data)
- Backup video of the keystone workflow ready
- Browser tabs cleaned up — no other tools, no notifications, no distractions

For high-stakes demos (above your average deal size), rehearse with a colleague playing the customer's role.

---

## After the demo — within 24 hours

Send:
- A recap email of what you covered
- Answers to any unanswered questions
- A proposed next step with a date
- Any materials you committed to share

The follow-up is part of the demo. Skipping it leaves a great demo on the table.
