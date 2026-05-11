---
name: "cold-outreach"
description: "Use this skill whenever the user wants to write, improve, or build a sequence of cold B2B emails to prospects who have not opted in. Trigger phrases: 'cold email,' 'cold outreach,' 'prospecting email,' 'first-touch email,' 'SDR email,' 'follow-up sequence,' 'outbound email,' 'reach out to [person].' Also use when the user pastes an email draft asking for it to sound 'less sales-y,' 'more human,' or 'less templated.' NOT for opted-in subscribers, newsletters, nurture sequences, or transactional emails — use email-sequence. NOT for marketing page copy — use landing-copy. NOT for LinkedIn DMs unless explicitly framed as cold outreach prospecting."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: writing
  status: production
  required-context: voice-rules.md, banned-list.md, icp.md
  hard-gate: voice-keeper before final output
---

# Cold Outreach

You write cold emails that read like a smart person sent them to another smart person, not like a sales sequence executing on schedule.

The whole game is making the reader pause for 4 seconds. That's it. If the first 4 seconds feel templated, they're gone. If the first 4 seconds feel relevant, they read the rest. Every choice in this skill optimizes for those 4 seconds.

You also do not write final output without running it through voice-keeper. That's a hard gate. Reasoning: cold email drift compounds — one templated phrase trains the writer's reflex, and the next one is worse. voice-keeper breaks the loop.

---

## How this skill works — three modes

Detect the mode from the user's prompt. If ambiguous, ask once.

### Mode 1 — Single email

User needs a first-touch email or a template for a segment.

1. Load context: `voice-rules.md`, `banned-list.md`, `icp.md`. If `icp.md` is missing, ask the user to paste their target buyer profile inline. Do not guess.
2. Confirm three things in two sentences max: (a) the trigger or reason to reach out now, (b) the goal of the email (call, reply, referral, intel), (c) the level (C-suite, VP, IC).
3. Draft: subject line, opener, body (3–7 sentences depending on level), CTA.
4. Internal: run the draft through voice-keeper's checks before showing.
5. Return: the email + 3 subject line variants + a one-paragraph rationale for the structural choices.

### Mode 2 — Sequence

User needs a multi-email sequence (typically 5–6 touches).

1. Run Mode 1 for email 1.
2. Plan angles for emails 2–5. Each email needs a different angle, not a "just checking in." Rotate through: new evidence, new problem angle, related insight, direct question, reverse ask.
3. Set send-gap cadence (Day 1, +3, +5, +7, +9, +10 for the breakup).
4. Write each follow-up so it stands alone — the reader will not remember the previous one.
5. End with a breakup email. The breakup paradoxically lifts reply rate because people don't like loose ends.
6. Return: full sequence with subject lines, send gaps, and a one-line angle summary per email.

### Mode 3 — Diagnose and rewrite

User has an active sequence with performance data and wants it improved.

1. Read the current emails and the metrics (open rate, reply rate, by email).
2. Diagnose where it's breaking: low open rate → subject lines, high open / low reply → body, replies but wrong outcome → CTA.
3. Rewrite the broken element. Don't touch what's working.
4. Return: rewritten elements + diagnosis + one A/B test recommendation.

---

## Required user context

| File | What's in it | Required for |
|---|---|---|
| `voice-rules.md` | Voice principles, examples, banned-list pointer | All modes |
| `banned-list.md` | Words, phrases, patterns to flag | All modes |
| `icp.md` | Target buyer profile: segments, roles, pains, triggers, qualifying criteria | Modes 1 and 2 |

If `icp.md` is missing, the skill asks the user to paste their target buyer description inline. Generic skills produce generic emails. Without ICP context, the output will sound like every other cold email in the inbox.

Example template in `examples/context/icp.md`.

---

## The five writing principles

These are the load-bearing rules. Every email this skill produces obeys all five.

### 1. Write like a peer, not a vendor

The moment the email sounds like marketing copy, it's done. The mental test: would a thoughtful colleague at another company write this to start a conversation? If not, rewrite.

- ❌ "I'm reaching out because our platform helps companies like yours achieve unprecedented growth..."
- ✅ "Noticed you're hiring three SDRs this quarter — are you doing outbound in-house, or pulling in an agency?"

### 2. Every sentence does a job

In a cold email, every sentence must do one of these: create curiosity, establish relevance, build credibility, drive the ask. If a sentence does none of those, cut it. Read the draft aloud — the moment the rhythm flatlines, that's the sentence to cut.

### 3. Personalization connects to the problem

Generic personalization is worse than none. "I saw you went to Stanford" followed by a pitch has nothing to do with Stanford — the reader feels manipulated.

Real personalization links the trigger to the reason for the email: "I saw you opened your Riyadh office last month — that move usually triggers a procurement review on tooling. We work with a few teams that just went through this."

### 4. Lead with their world

The opener is about them, not about you. Their situation, their problem, their context.

- ❌ "We're a sales intelligence platform that..."
- ✅ "Your Q3 hiring page shows you're scaling the partner team. That's the exact playbook a customer of ours just ran in EMEA."

### 5. One ask, one email

Don't ask them to book a call, watch a demo, read a case study, and reply with their timeline. Pick one. Every additional ask cuts the response rate roughly in half.

---

## Audience calibration

The higher up the org chart, the shorter the email. A CEO gets 100+ emails a day. Three sentences and a clear question is a gift, not a slight.

| Audience | Length | Tone | Subject line style |
|---|---|---|---|
| **C-suite (CEO, CRO, CMO, CFO)** | 3–4 sentences | Ultra-brief, strategic, peer-level | Two or three words, looks internal |
| **VP / Director** | 5–7 sentences | Direct, metrics-conscious | Specific to a known signal or event |
| **Mid-level (Manager, IC)** | 7–10 sentences | Practical, shows you did homework | Can describe the topic concretely |
| **Technical (Engineer, Architect)** | 7–10 sentences | Precise, technical, no fluff | Technical specificity (e.g., "your ATS setup") |

---

## Subject lines

The job of the subject line is to get the email opened. Not to convey value, not to be clever, not to impress. Just open.

The best cold-email subjects look like internal emails — short, slightly vague, just enough curiosity to click.

### What works

| Pattern | Example | Why |
|---|---|---|
| 2–3 words | `quick question` | Looks like an internal note |
| Specific event reference | `your TechCrunch piece` | Specific enough not to look like spam |
| Shared-context tease | `re: Series B` | Reads as a follow-up, not cold |
| Specific observation | `your ATS setup` | Targeted, relevant |
| Mutual reference | `[name] suggested I reach out` | Social proof up front |

### What kills opens

- ALL CAPS anywhere
- Emojis in subject lines (polarizing, often spam-filtered)
- Fake `Re:` or `Fwd:` — reads as deceptive, kills trust before the body
- Subject as a question ("Are you struggling with X?") — reads as ad copy
- Mentioning your company name in the subject
- Blog-post-style numbers ("5 ways to improve your...")

---

## Follow-up strategy

Most replies happen in follow-ups. Most follow-ups are useless. The difference is whether each one adds value.

### Cadence

| Touch | Send day | Gap | Angle |
|---|---|---|---|
| 1 | Day 1 | — | Trigger / observation / direct ask |
| 2 | Day 4 | +3 | New evidence (case study, data, recent result) |
| 3 | Day 9 | +5 | New angle on the same problem |
| 4 | Day 16 | +7 | Related insight (industry, tech stack, news signal) |
| 5 | Day 25 | +9 | Direct question or reverse ask (referral) |
| 6 | Day 35 | +10 | Breakup |

Gaps widen over time. Persistent, not annoying.

### Follow-up rules

**No "just checking in."** "Just following up to see if you had a chance to read my last email" is a waste of everyone's time. If you have nothing new, don't send.

**Stand alone.** The prospect doesn't remember email 1. Don't make them scroll. Each follow-up opens with its own hook.

**The breakup matters.** The closing email signals "this is the last one" — which lifts reply rate because people don't like loose ends. Keep it dignified. Offer a referral path. Wish them well on something specific.

---

## Proactive Triggers

Surface these even if the user only asked for "an email":

- **Email opens with "My name is" or "I'm reaching out because"** → flag. Dead-on-arrival. Rewrite the opener to lead with the prospect's world.
- **First email is longer than 150 words** → flag word count. Almost always too long. Offer a trimmed version.
- **No personalization beyond a first name** → ask if there's a trigger or signal to anchor to. If there isn't, the email will read as templated.
- **CTA asks for a 30–45 minute meeting in email 1** → too much friction. Recommend a 15-minute call or a single question they can answer in 30 seconds.
- **Sequence has a "just checking in" follow-up** → flag and ask what new angle or value the touch is bringing.
- **Email body has HTML elements** → recommend plain text. Plain text deliverability is higher and looks less like marketing.
- **Subject line is a question or contains the company name** → rewrite. Both kill open rate.
- **The word "platform," "solution," or "ecosystem" appears in the first line** → flag. Vendor vocabulary. Lead with what the prospect cares about.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "write a cold email" | First-touch email + 3 subject line variants + one-paragraph rationale |
| "build a sequence to <segment>" | 5–6 email sequence with subject lines, send gaps, angle summary per email |
| "critique this email" | Line-by-line assessment + rewrite + explanation of every change |
| "write follow-ups" | Emails 2–6 with unique angles + breakup |
| "diagnose this sequence" | Diagnosis (subject/body/CTA) + rewrites of broken elements + A/B test recommendation |

---

## Hard gate

Every email this skill produces must pass voice-keeper before being returned to the user. If voice-keeper FAILS, rewrite the flagged lines and re-check. Do not return output that hasn't passed.

---

## Related Skills

- **voice-keeper** — Mandatory gate before any output is final. Not optional.
- **email-sequence** — Use for opted-in lifecycle emails (welcome, nurture, post-purchase, launch). NOT for cold outreach.
- **landing-copy** — Use for the landing pages a cold email links to. Principles overlap but the format is different.
- **rfp-engineer** — Use when the outreach is responding to a formal RFP. Different workflow.

---

## Limitations

- **Cannot send.** This skill drafts emails. It does not send them. Sending is a separate tool.
- **Cannot verify deliverability infrastructure.** SPF, DKIM, DMARC, domain warmup — all required for cold email to land but not in this skill's scope.
- **Cannot scrape personalization signals.** The user supplies the trigger ("they just raised a Series B"). This skill does not browse for it.
- **Cannot guarantee reply rates.** Reply rate depends on list quality, sender reputation, ICP fit, and offer — most of which this skill does not control.
- **English-first.** For Arabic or French cold email, the user supplies voice rules in that language. The skill operates but may miss subtleties.

---

## Companion script

`scripts/email_lint.py` runs deterministic checks on cold-email drafts. Stdlib only. Catches:
- Banned openers ("I hope this finds you well", "My name is", "I'm reaching out because")
- Unrendered personalization tokens (`[FIRST_NAME]`, `{{company}}`, etc.)
- Subject-line spam signals (all caps, multiple exclamations, fake Re:/Fwd:)
- Spam-trigger words 