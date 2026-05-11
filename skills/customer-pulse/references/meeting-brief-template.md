# Meeting Brief Template

The Mode 3 (QBR / pre-meeting prep) output format with worked examples.

A great meeting brief makes the SE or CSM walk into the room knowing exactly what the customer cares about, what was promised last time, what hasn't been delivered, and what to ask. This template is the structure that delivers that.

---

## The structure

```
═══════════════════════════════════════════════════════════════
MEETING BRIEF — <Customer Name>
═══════════════════════════════════════════════════════════════

MEETING DATE:        <YYYY-MM-DD HH:MM>
ATTENDEES:           <Customer side: names + titles>
                     <Internal: names>
TYPE:                <Quarterly Business Review | Renewal Discussion | Escalation | Expansion Conversation | Other>
DURATION:            <minutes>

CUSTOMER CONTEXT (one paragraph)
<3-4 sentences capturing where they are right now: contract state, deal value, segment, what they bought, why they bought it.>

PULSE READ (from current data sweep)
HEALTH:              <Green | Yellow | Red>  (score: <X>/100)
CHURN RISK:          <Critical | High | Medium | Low>  (score: <X>/100)
RENEWAL:             <X> days away
NPS / CSAT (latest): <N>

WHAT'S CHANGED SINCE LAST MEETING
<Bullets, each with date and source:
 - 2026-04-22: Sponsor stopped replying to weekly status emails (Gmail)
 - 2026-04-30: Two seats removed from the account (CRM)
 - 2026-05-03: Last meeting tone shifted from collaborative to evaluative (Granola)
>

OPEN COMMITMENTS (from previous meetings)
<Bullets:
 - <Date>: We committed to <X>. Status: <delivered | in progress | not done — and why>
 - <Date>: We committed to <Y>. Status: <delivered | in progress | not done — and why>
>

WHAT THEY CARE ABOUT (top 3 themes from recent signals)
1. <Theme> — evidence: <where it came up>
2. <Theme> — evidence: <where>
3. <Theme> — evidence: <where>

PROPOSED AGENDA (your draft — flag time per item)
  5 min   — Recap of progress since last meeting
 15 min   — <Topic 1, anchored to what they care about>
 15 min   — <Topic 2>
 10 min   — Open questions and next steps
  5 min   — Calendar next touch

WHAT TO ASK
<3-5 questions designed to surface unspoken concerns:
 - "What's changed for your team since we last spoke?"
 - "What does success look like for you in the next quarter?"
 - "If we had to cut something to make budget work, what would you cut?"
>

WHAT TO AVOID
<Bullets — pitfalls to sidestep:
 - Don't pitch <feature X> — they pushed back on it in the last meeting
 - Don't reference <competitor Y> by name — sponsor is sensitive
 - Don't make new commitments until <open commitment Z> is resolved
>

EXPANSION HOOKS (if any)
<Specific signals that suggest expansion conversations the customer is ready for>

RISK FLAGS (if any)
<Specific signals to handle carefully — sponsor change, budget cut, competitor mention>

YOUR ONE GOAL FOR THIS MEETING
<One sentence — what does success look like for you walking out?>

═══════════════════════════════════════════════════════════════
DATA SOURCES USED:   <list>
DATA SOURCES MISSING:<list — if relevant>
BRIEF GENERATED:     <timestamp>
═══════════════════════════════════════════════════════════════
```

---

## Worked example — Northwind QBR

```
═══════════════════════════════════════════════════════════════
MEETING BRIEF — Northwind Logistics
═══════════════════════════════════════════════════════════════

MEETING DATE:        2026-05-15 14:00 (customer timezone)
ATTENDEES:           Customer: Jordan Chen (VP Sales, Sponsor), Pat Morgan (Director RevOps), Sam Reyes (Sales Ops Manager)
                     Internal: Alex Diaz (Account Lead), Robin Park (SE)
TYPE:                Quarterly Business Review
DURATION:            60 minutes

CUSTOMER CONTEXT
Northwind Logistics is a logistics SaaS company we onboarded in 2025-Q3. They run our Professional tier
at $240k ARR across 50 seats. Jordan Chen was the original champion; the deal was won on
"granular permissions + flexible export formats." Contract renews 2026-09-15 — four months out.

PULSE READ
HEALTH:              Green  (score: 84/100, trend: +6.5 over previous period)
CHURN RISK:          Low    (score: 0.4/100)
RENEWAL:             123 days
NPS / CSAT:          NPS +45, CSAT 4.5

WHAT'S CHANGED SINCE LAST MEETING (2026-02-10)
 - 2026-03-15: Pat added as second sponsor (CRM activity log)
 - 2026-04-02: Jordan accepted an exec briefing invite — first time in 6 months (Calendar)
 - 2026-04-20: Feature request thread on automation_module (Gmail — Jordan to product team)
 - 2026-05-01: NPS moved from +35 to +45 (CSAT survey)
 - Meeting tone in last 3 calls: collaborative, forward-looking (transcripts)

OPEN COMMITMENTS (from previous meetings)
 - 2026-02-10: We committed to shipping advanced export formats by 2026-Q2. Status: delivered 2026-04-08.
 - 2026-02-10: We committed to a customer-success workshop. Status: not done — scheduling conflict, reschedule needed.

WHAT THEY CARE ABOUT
1. Time-to-value for new RevOps hires — Pat mentioned onboarding pain in 2 of last 3 meetings
2. Automation_module adoption — Jordan's feature request signals genuine product interest
3. Renewal terms — Pat asked about multi-year discounting in last call (transcript)

PROPOSED AGENDA
  5 min — Progress recap: export formats shipped, NPS trend, expansion activity
 15 min — Their priorities for the next quarter (open question, listen mode)
 15 min — Automation_module adoption — demo + scope a 4-week activation sprint
 10 min — Renewal: address multi-year discount question, propose terms
  5 min — Open commitments cleanup (reschedule the CS workshop)
  5 min — Next steps + book follow-up

WHAT TO ASK
 - "What's working really well that you want to do more of in Q3?"
 - "Where is your team most stuck right now — what would unblock them?"
 - "If we made one improvement to the product before renewal, what should it be?"
 - "What does your board want to see from this investment by year-end?"

WHAT TO AVOID
 - Don't oversell the AI features — Jordan is allergic to AI marketing language
 - Don't reference competitor by name — Pat mentioned <competitor> in March but in a neutral context
 - Don't make new product commitments before checking with the product team — last meeting we promised dates and missed them

EXPANSION HOOKS
 - Automation_module not adopted but Jordan wants it: potential +$36k ARR
 - Marketing department was identified as a potential new buying center: potential +$96k ARR
 - 48/50 seats licensed at 96% utilization: room for seat expansion

RISK FLAGS
 - The CS workshop reschedule has slipped twice; close the loop this meeting or it becomes a trust issue
 - Renewal is in 4 months — start the commercial conversation now, not in month 3

YOUR ONE GOAL
Walk out with Jordan verbally committing to a multi-year renewal at the higher tier, contingent on
automation_module activation by end of Q3.

═══════════════════════════════════════════════════════════════
DATA SOURCES USED:    Gmail, meeting transcripts, Calendar, CRM
DATA SOURCES MISSING: Slack (no customer-specific channel)
BRIEF GENERATED:      2026-05-11 06:30
═══════════════════════════════════════════════════════════════
```

---

## How to use this template

1. **Brief should fit on one screen.** If yours is longer, you're padding. Cut.
2. **Every claim in "WHAT'S CHANGED" has a date and source.** Specificity is the point.
3. **"YOUR ONE GOAL" forces clarity.** If you can't write it in one sentence, you don't have a goal.
4. **"WHAT TO AVOID" is the most useful section.** Most reps walk into meetings without it.
5. **Send the brief to internal attendees 24h before the meeting.** Multi-threading on your side matters as much as theirs.

---

## When the customer is HEALTHY

The template still works. Adjust emphasis:

- "RISK FLAGS" becomes "MOMENTUM TO PROTECT"
- "WHAT TO AVOID" becomes "WHERE TO PUSH"
- "EXPANSION HOOKS" gets longer

A healthy customer meeting that has no agenda is a wasted meeting. Use the time to push for expansion or extract a case study.

## When the customer is AT RISK

- "YOUR ONE GOAL" usually becomes "diagnose the dominant churn driver"
- Spend less time on agenda, more time on open questions
- Bring more internal stakeholders to the meeting (multi-threading is a churn defense)
- Have a backup plan: if the meeting goes poorly, what's the escalation path?
