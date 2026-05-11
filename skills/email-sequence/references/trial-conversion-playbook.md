# Trial Conversion Playbook

Deep dive on trial-to-paid email sequences. The single highest-leverage lifecycle email program for most B2B SaaS products.

A 14-day trial without a structured email sequence converts at 5–10%. The same trial with a well-designed sequence converts at 20–35%. The difference is the sequence.

---

## The five emails that matter most

Most trial sequences over-engineer the early emails and under-engineer the late ones. The truth is the opposite — trial conversion is won or lost in the last 72 hours.

| Email | Timing | Importance | What it does |
|---|---|---|---|
| Activation | Day 0 + Day 1 | Critical | First-win drive. Without activation, nothing else matters. |
| Mid-trial | Day 5–7 | Medium | Drive deeper feature use, surface stuck users. |
| Trial-ending warning | Day -3 | Critical | Most conversions happen here. |
| Last-day urgency | Day -1 or Day 0 (expiry) | Critical | The "I forgot" save. Converts 30–50% of those who'd otherwise let trial lapse. |
| Post-expiry recovery | Day +1 to +7 | Medium | Some users let trial expire intentionally. A clean recovery email gets a portion back. |

---

## The activation problem

Most trials fail not because the product is wrong, but because the user never experienced value.

**Define activation specifically:** The single action that, once a trial user takes it, predicts paid conversion. This varies by product.

Examples:
- Slack: "Send 2,000 messages in a team" — strongest predictor of conversion
- Dropbox: "Save one file from a second device" — confirms multi-device use case
- Hubspot: "Connect a CRM" — signals integration commitment
- Linear: "Create three issues across two cycles" — signals workflow adoption

**Find yours:** Run a cohort analysis. What did your converters do in their first 7 days that non-converters didn't? The behavior that splits the cohorts is your activation metric.

### Email 1 — Day 0 (activation email)

**Subject:** `Welcome — here's the fastest way to <get value>`

**Body:**
- One paragraph welcome
- The single most important first action ("Here's what to do in the next 5 minutes")
- A direct link or button to take that action
- One sentence on what they'll see when they complete it

**What to avoid:**
- Listing every feature
- Linking to documentation
- Asking the user to choose their own adventure

The first email's only job is to drive the activation action. Everything else dilutes.

### Email 2 — Day 1 (activation follow-up)

If the user activated in Day 0, this email reinforces and pushes deeper.
If the user didn't activate, this email re-pitches the activation action with a different angle.

**Branching logic:**

| User state | Email content |
|---|---|
| Activated | "Now that you've done X, here's the next high-leverage thing." |
| Not activated | "Most users do X in their first day. Here's why it matters." |

Most platforms support this branching. If yours doesn't, send the "not activated" version to everyone — it's the higher-leverage email for the at-risk segment.

---

## The mid-trial slump

Days 4–9 of a 14-day trial are when users go quiet. They've done their initial exploration, gotten busy with work, and either fallen in love or fallen off.

The mid-trial email's job is to surface the silent users and re-engage them.

### Email 3 — Day 5–7

**Subject options:**
- `One thing you might've missed`
- `Most users find this in week 2`
- `<Power-user tip>`

**Body:**
- Acknowledge the trial is half over
- Offer a specific high-value action they haven't taken yet (use product analytics if you have them)
- Make it explicit: "If you have 10 minutes today, try this."
- Provide a clear path: button to the feature, or a calendar link to a 15-min onboarding call

**Branching by usage:**

| User state | Email content |
|---|---|
| High engagement | Highlight an advanced feature; foreshadow paid-tier benefits |
| Medium engagement | Surface the next-most-important action |
| Low engagement | "Stuck? Here's a 15-min call with our team." |

---

## The trial-ending push (Days -3 to 0)

This is where most conversions are won.

### Email 4 — Day -3

**Subject:** `Your trial ends in 3 days — quick check`

**Body:**
- State the deadline plainly
- Recap what they've done in the trial (use product data if available)
- Show what they'd lose access to when trial ends
- Frame the decision: "If you're ready, here's how to keep going. If you have questions, just reply."

**Critical:** Do not be aggressive. The user already knows the deadline. Your job is to be helpful, not pushy.

### Email 5 — Day -1 (24 hours out)

**Subject:** `Trial ends tomorrow`

**Body:**
- Stark and short
- Direct CTA to upgrade
- Offer a 15-min call as alternative ("If you're not sure, let's talk before the trial closes")
- One specific value lost on expiry

This email converts a surprising number of "I forgot the trial was ending" users. It's the lowest-cost-highest-return email in the sequence.

### Email 6 — Day 0 (expiry day)

**Subject:** `Last day of your trial — keep going?`

**Body:**
- Final reminder
- Clear two-path CTA: upgrade or extend
- Some products offer one-time trial extension on this day to recover late deciders

Trial-extension as a CTA at expiry recovers 5–15% of otherwise-lost users. Worth offering for trials over $50/month.

---

## Post-expiry recovery (Days +1 to +7)

A surprising number of users let trials expire — not because they didn't like the product, but because they got busy.

### Email 7 — Day +2

**Subject:** `Your trial ended — want to pick up where you left off?`

**Body:**
- Acknowledge the trial expired
- Show specific value the user had been getting (use product data)
- Offer one-click reactivation
- Some products offer a small incentive here (extended trial, first month discount)

### Email 8 — Day +7

**Subject:** `Last call to reactivate <product>`

**Body:**
- Final message in the immediate-recovery flow
- If no response, graduate to long-term nurture (monthly newsletter)

After Email 8, the user enters the nurture stream. Some convert months later when the timing is right.

---

## A/B test priorities

Trial conversion sequences are high-leverage to optimize. Test in this order:

| Test variant | Why |
|---|---|
| Subject line on Email 4 (Day -3) | This email earns the largest single conversion bump in the sequence |
| Activation action in Email 1 | Wrong activation = entire downstream fails |
| Offer of trial extension on Day 0 | 5–15% recovery is real |
| Branching logic on Email 2 | Activated vs. not-activated need different framing |
| Personalization with usage data | "You did X" outperforms generic by 20–40% |

---

## Common mistakes

### 1. Sending the same trial-ending email to everyone

Highly-engaged trial users need a different message than low-engagement users. Same email kills conversion on both ends.

### 2. Making upgrade require a long form

If upgrading takes more than 60 seconds, you lose conversions on the deadline day. Make the upgrade path one click.

### 3. Not handling the "I want to talk before upgrading" segment

For deals above $X/month, some users want a conversation before paying. Offer a calendar link. Without this, you lose the larger-ARR conversions.

### 4. Aggressive deadline framing

"YOUR TRIAL EXPIRES TODAY!! ACT NOW!!" trains users to ignore future emails. Calm, clear framing converts better than urgent yelling.

### 5. Treating trial extension as failure

A 7-day extension that converts to paid in week 3 is a win, not a failure. Build the extension path into the sequence intentionally.

### 6. Forgetting to send the expiry confirmation

Users who let trials expire deserve a clear confirmation. Without it, they wonder if they're still being charged. Customer-success cost down the line.

---

## Metrics to track

| Metric | Healthy band |
|---|---|
| Trial-to-paid conversion | 15–25% (typical SaaS) |
| Activation rate (Day 7) | 60%+ of trial signups |
| Email 4 (Day -3) open rate | 50%+ |
| Email 4 (Day -3) click rate | 15%+ |
| Trial-end-day upgrade rate | 25%+ of trial users who haven't already upgraded |
| Post-expiry recovery rate | 5–10% of expired trials |

Track each separately. A sequence with high opens but low upgrades has a body/CTA problem. A sequence with high upgrades but low opens is leaving money on the table at the top.

---

## The simplest possible version

If you can't build the full 8-email sequence, build this 4-email version:

1. Day 0: Welcome + activation drive
2. Day 5: Mid-trial check-in
3. Day -3: Trial ending in 3 days
4. Day -1: Trial ends tomorrow

These four emails alone capture ~80% of the conversion lift from a full sequence. Don't let perfect be the enemy of good — ship the minimum, iterate from there.
