# Deliverability Basics for Lifecycle Email

Lifecycle email (welcome, nurture, post-purchase, re-engagement) has different deliverability requirements than cold outreach. Different volumes, different recipient expectations, different consequences for getting it wrong.

For cold-outreach deliverability, see `cold-outreach/references/deliverability-checklist.md`.

This file covers what's specific to lifecycle email.

---

## The fundamental difference from cold outreach

Cold outreach goes to people who haven't asked to hear from you. The whole game is making sure your one-off email lands without flag.

Lifecycle email goes to people who explicitly opted in. The game is staying welcome — staying out of "Promotions" tab, staying out of unsubscribe flows, staying out of spam complaints.

| | Cold outreach | Lifecycle |
|---|---|---|
| **Volume per day** | 50–200 per domain | 1,000–100,000+ |
| **Recipient relationship** | None | Opted in |
| **Primary deliverability risk** | Spam folder placement | Promotions tab, complaint rate, unsubscribes |
| **List hygiene matters** | High (5%+ bounce kills you) | Critical (engagement signals decay) |
| **HTML acceptable** | Plain text strongly preferred | Light HTML is fine |
| **Sending infrastructure** | Dedicated cold-email domain | Established marketing-email platform |

---

## The five things that actually matter

### 1. Engagement decay is the death of lifecycle email

Email providers (Gmail, Outlook, Apple) score your sending domain on engagement signals — opens, clicks, replies, "not spam" actions. Negative signals (deletes without reading, unsubscribes, spam complaints) drop your reputation.

**The decay pattern:**
- You start with a healthy list. Sending lands in the inbox.
- A portion of subscribers go inactive (forgot you exist, no longer relevant, life happened).
- You keep sending to them anyway.
- Their inactivity signals to Gmail/Outlook that your mail is unwanted.
- Your inbox-placement rate drops.
- Now even engaged subscribers see your mail in Promotions or Spam.

**The fix: regular list hygiene.**

| Cadence | Action |
|---|---|
| Weekly | Remove hard bounces |
| Monthly | Suppress soft bounces that recur |
| Quarterly | Run a re-engagement sequence on subscribers with 60+ days inactive; remove non-responders |
| Annually | Full audit; verify list against your CRM |

### 2. The unsubscribe link is your friend

Most lifecycle senders treat the unsubscribe link as a loss. It's the opposite — every unsubscribe is a spam complaint avoided, a sender-reputation point saved, and a list hygiene action you didn't have to make.

**Best practices:**
- One-click unsubscribe (no login, no survey, no "are you sure?")
- Easy to find (header or footer, not buried)
- Honor instantly (most platforms do this; verify yours does)
- Track unsubscribe reason if you can, but don't gate the unsubscribe on it

**Counter-intuitive:** lists with prominent unsubscribe links have **higher** deliverability than lists that hide them. Hiding the unsubscribe drives complaints instead, which is much worse.

### 3. Cadence affects deliverability

Lifecycle email programs that send daily have higher complaint rates than programs that send weekly. Programs that send weekly outperform monthly on engagement.

**Per-segment cadence targets:**

| Segment | Sending frequency |
|---|---|
| Active engaged subscribers | 1–3 per week |
| Active but light engagement | 1 per week |
| Trial users (during trial) | 1 every 2–3 days |
| Re-engagement attempts | 3 emails over 2 weeks, then stop |
| Long-term nurture | 1 per month |

**Hard rule:** Never send to the same subscriber from multiple parallel sequences at once. A subscriber receiving 4 different sequences simultaneously gets 4x the emails — and treats them all as spam.

### 4. Suppression lists are non-negotiable

Every email platform needs:
- Hard bounces auto-suppressed permanently
- Complaints auto-suppressed permanently
- Unsubscribes auto-suppressed permanently
- Manual suppressions (e.g., bad-actor accounts, legal requests) honored

**Test it:** Once a quarter, send a test email to an unsubscribed address. If it goes through, your suppression is broken — fix immediately.

### 5. Authentication matters here too

SPF, DKIM, DMARC apply to lifecycle email as much as cold outreach.

**For lifecycle:**
- SPF: include your marketing platform's sending IPs
- DKIM: enable on your marketing platform
- DMARC: at minimum `p=quarantine`, ideally `p=reject`

Most marketing platforms (Klaviyo, Customer.io, HubSpot, Mailchimp, Marketo) configure these automatically when you verify your sending domain. Verify it's actually configured — don't assume.

---

## Engagement metrics that signal trouble

| Signal | Threshold | What's happening |
|---|---|---|
| Open rate < 20% | Persistent over 3 sends | Either subject lines are weak OR you're being delivered to Promotions/Spam |
| Click rate < 1% | Across all email types | Email content isn't earning engagement OR audience is wrong |
| Spam complaint rate > 0.1% | On any send | Stop sending; investigate the trigger; clean the list |
| Unsubscribe rate > 1% on a send | Persistent | Either too-frequent sending or content mismatch with audience expectations |
| Reply rate dropping over time | 3+ months trend | Engagement is dying; consider re-engagement campaign + list cleanup |

Complaint rate above 0.1% triggers immediate intervention by email providers — you'll be deliverability-throttled.

---

## What to do when deliverability drops

**Diagnostic steps:**

1. **Check Google Postmaster Tools.** Domain reputation, IP reputation, spam rate. Live data.
2. **Check Microsoft SNDS.** Same for Outlook/Hotmail.
3. **Run mail-tester.com on a sample.** Score under 9 = problem.
4. **Check spam folder placement.** Use Inbox Insight or Litmus to test placement across major providers.
5. **Review recent content.** Did any recent send have spam-trigger words, broken images, or unusual structure?

**Fixes:**

| Symptom | Likely fix |
|---|---|
| Sending volume spiked recently | Reduce; warm up gradually |
| Sudden spam-complaint spike | Identify the send that triggered; suppress complained-against addresses |
| Open rates dropped across the board | Run re-engagement, suppress inactives, reduce volume |
| Specific provider (e.g., Gmail) deliverability tanked | Likely a domain-reputation hit on that provider; reduce sends to that provider's subscribers; warm up gradually |
| Mail going to Promotions tab in Gmail | Reduce HTML weight, increase personal-style language, reduce promotional offers |

---

## Promotions tab — the silent killer

Gmail's Promotions tab is the lifecycle email graveyard. Subscribers don't actively see emails there — they batch-check it weekly, or never.

**What pushes emails to Promotions:**
- Heavy HTML with multiple images
- "Buy now" / "Free trial" / "Save X%" language
- Multiple CTAs
- Unsubscribe link prominent (counter-intuitive but true)
- Image-to-text ratio above 40%
- Footer with full corporate addresses and legal text

**What keeps emails in Primary:**
- Plain-text-style HTML (minimal styling)
- Personal-style tone
- One clear CTA
- Less promotional-sounding subject lines
- Subscriber-personalized content

**Trade-off:** Aggressive promotional copy gets fewer opens (Promotions tab) but higher click-through-per-open. Personal-style copy gets more opens (Primary) but sometimes lower conversion-per-click. Test for your audience.

---

## When to use a transactional vs. marketing infrastructure

Some emails are transactional (password resets, receipts, order confirmations). Others are marketing (newsletters, nurture, launches).

**Transactional sending** (Postmark, SendGrid transactional, AWS SES):
- Optimized for instant delivery
- Lower deliverability risk because recipient is expecting the email
- Cannot legally include marketing content under most jurisdictions

**Marketing sending** (Klaviyo, Customer.io, Mailchimp, Marketo, HubSpot):
- Optimized for bulk delivery
- Includes unsubscribe, engagement tracking, segmentation
- Cannot legally be used for transactional-only flows that require guaranteed delivery

**Mixing them is a deliverability mistake.** Run transactional through transactional infrastructure. Run marketing through marketing infrastructure. Crossing them hurts both.

---

## List acquisition matters as much as list maintenance

A clean list comes from clean acquisition.

**Acquisition signals that produce healthy lists:**
- Confirmed double opt-in (subscriber clicks a confirmation link before being added)
- Sign-up tied to a specific content offer
- Sign-up at the moment the subscriber is most interested (e.g., from a high-intent landing page)

**Acquisition patterns that produce unhealthy lists:**
- Buying lists (always — never works)
- Pre-checked "subscribe to newsletter" boxes on purchase flows
- Adding addresses from business cards or conference scans
- Scraping addresses from social media or LinkedIn

The cheapest way to fix deliverability is to fix acquisition. A list grown from clean sources at half the speed outperforms a list grown from dirty sources at double the speed within a year.

---

## The simplest possible version

If you can't do everything:

1. **Use a real marketing platform** with auto-suppression and authentication built in.
2. **Run re-engagement quarterly** and remove non-responders.
3. **Honor unsubscribes instantly.**
4. **Don't send to people who haven't opted in.**

Those four practices alone catch 80% of deliverability problems.
