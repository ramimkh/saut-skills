# Deliverability Checklist

A great email sent from a flagged domain never lands. Most cold-email failure isn't writing — it's deliverability. This is the technical baseline.

---

## The five-minute checklist

If you can't tick all five, fix before sending volume.

| # | Item | How to check |
|---|---|---|
| 1 | **SPF, DKIM, DMARC** all configured and passing | mail-tester.com — score should be 9/10 or 10/10 |
| 2 | **Dedicated sending domain** (not your primary) | Use `mail.yourdomain.com` or `outreach.yourdomain.com` |
| 3 | **Domain warmed up** — at least 4 weeks of activity | Manual warmup or a tool like Warmup Inbox / Lemwarm |
| 4 | **Email is plain text** — minimal HTML | View source: no inline images, no tracking pixels, no custom fonts |
| 5 | **List is verified** — bounce rate under 5% | Use NeverBounce / ZeroBounce / Hunter to verify addresses before sending |

---

## Why each one matters

### 1. SPF, DKIM, DMARC

**SPF** tells receiving mail servers which IPs are authorized to send mail on behalf of your domain. Without it, anyone can spoof your domain → receivers treat your real mail as suspicious.

**DKIM** signs every outgoing email cryptographically so receivers can verify it actually came from your domain. Without it, your mail can be modified in transit, and receivers downgrade trust.

**DMARC** ties SPF and DKIM together with a policy ("reject", "quarantine", or "none"). Without it, receivers have less guidance on what to do with mail that fails the other two checks.

**How to set them up:**
- SPF: add a TXT record to your domain: `v=spf1 include:_spf.google.com ~all` (adjust `include:` for your sending platform)
- DKIM: generate a key in your sending platform, add as a TXT record at `selector._domainkey.yourdomain.com`
- DMARC: add a TXT record at `_dmarc.yourdomain.com`: `v=DMARC1; p=quarantine; rua=mailto:dmarc@yourdomain.com`

Run mail-tester.com after setting these up. Target score: 9/10 or 10/10.

### 2. Dedicated sending domain

Your primary domain (where your customers email you) has accumulated reputation over years. Burning it with cold-email volume is a multi-year mistake.

**The fix:** buy a separate domain (e.g., if your primary is `acme.com`, buy `mail.acme.com` or `acmeoutreach.com`) and use that for cold email exclusively.

When the sending domain gets flagged for spam, your primary domain is unaffected. Customer email keeps working.

### 3. Domain warmup

A brand-new domain sending 100 emails on day 1 will land in spam. New domains have zero reputation. Reputation is built by:
- Sending small volume that gets opened and engaged with
- No spam complaints
- No bounces
- Replies from real humans

**Warmup plan:**
- Week 1: 10–20 emails per day, mostly to internal/personal addresses you control or to inboxes where you can confirm they were marked "not spam"
- Week 2: 30–50 per day, same pattern
- Week 3: 50–100 per day, can start mixing in real prospects
- Week 4: 100–200 per day, regular cold outreach can begin
- After week 4: scale based on engagement signals — if open rates stay above 40%, you can grow

Tools (Warmup Inbox, Lemwarm, Mailwarm) automate this by sending to a pool of cooperating inboxes that auto-reply, mark as important, and remove from spam.

### 4. Plain text, minimal HTML

Spam filters trained on years of marketing email treat HTML emails as more suspect than plain text. Visual richness signals "marketing" → filters add risk score.

**Specifically avoid:**
- Inline images (especially with `<img>` tags hosted on tracking domains)
- Custom CSS fonts
- Wide tables for layout
- Multiple links to the same destination
- "Unsubscribe" link in a fancy footer with corporate branding

**What's safe:**
- Plain text (Markdown is fine as long as it's rendered as plain text in the client)
- One or two regular HTTP links if needed
- A simple text-based signature (no logo)

If you're sending via an outreach platform (Outreach, Apollo, Lemlist, Smartlead), set the message type to "plain text" explicitly. Many platforms default to HTML.

### 5. List hygiene — bounce rate under 5%

Bounces signal "this sender doesn't know who they're emailing" → instant reputation damage. A 10% bounce rate can blacklist your domain for weeks.

**Before sending to any list:**
- Run email-verification tool (NeverBounce, ZeroBounce, Hunter, Bouncer)
- Remove every "invalid" address
- For "risky" or "catchall" addresses, decide your risk tolerance (most teams skip them)

**If you scraped the list yourself:**
- Bounce rate will be high. Always verify.
- Don't trust LinkedIn-scraped emails — they're often outdated.

**If you bought the list:**
- Verify anyway. Vendors lie.

---

## Spam-trigger word list (avoid in subject lines and body)

Spam filters use word/phrase scoring. Any one of these alone won't tank you, but stacking three or four will. Avoid these unless they're genuinely needed:

**Money-related:**
- Free, $$$, cash, earn, income, save big, no cost, no fee, special offer, discount

**Urgency:**
- Act now, hurry, expires, last chance, limited time, don't miss out

**Marketing-sales:**
- Click here, sign up free, buy now, subscribe, order now

**Hype:**
- Amazing, incredible, breakthrough, revolutionary, unprecedented, guaranteed

**Sketchy:**
- Make money fast, no risk, get rich, work from home, weight loss

**Excessive personalization tells:**
- "Dear friend" (signals templated)
- "[NAME] [COMPANY] [PRONOUN]" (broken template tokens)

---

## Volume limits per domain

| Domain age + reputation | Daily limit | Notes |
|---|---|---|
| Brand new (week 1–4) | 10–50/day | Warmup phase |
| Established 1–3 months | 100–200/day | Most cold-email work |
| Established 3+ months with strong engagement | 200–500/day | Possible but monitor bounce + complaint rates daily |
| Above 500/day from a single domain | Don't | Buy a second domain |

Sending volume above these caps spikes your spam-flag rate. Once flagged, recovery takes weeks.

---

## Monitoring after you start sending

Watch daily:

| Metric | Healthy range |
|---|---|
| Bounce rate | <5% (above 5% = stop sending and investigate) |
| Open rate | >30% (below 20% = deliverability problem, not subject line problem) |
| Reply rate | >2% (cold), >5% (warm) |
| Spam complaint rate | <0.1% (above 0.1% = stop immediately) |

If open rates drop suddenly across all sends, you're probably in spam. Check Google Postmaster Tools and mail-tester.com.

---

## Quick troubleshoot — open rate just dropped

| Symptom | Likely cause | Fix |
|---|---|---|
| Open rate dropped 20%+ in one day | Domain reputation hit | Pause sends, run mail-tester, check Postmaster |
| Open rate gradually declining over weeks | List quality degrading | Verify the list, refresh data sources |
| Replies are all "this email is in my spam folder" | Spam-flag issue | Check SPF/DKIM/DMARC, reduce volume, check spam-trigger words |
| Bounces spike on a specific day | Bad list batch | Pull the bounced addresses, verify the rest |

---

## Compliance — legally required

These aren't deliverability tips. They're laws.

| Jurisdiction | Law | Required |
|---|---|---|
| US | CAN-SPAM | Identify sender, physical address, working unsubscribe, honor unsub within 10 days |
| EU | GDPR | Cannot send to consumers without lawful basis (B2B has carve-outs, varies by country) |
| UK | UK GDPR + PECR | Similar to EU, plus consent requirements for marketing emails |
| Canada | CASL | Strict — requires implied or express consent |
| Australia | Spam Act 2003 | Consent, sender identification, working unsubscribe |
| Brazil | LGPD | Lawful-basis requirement for personal data processing |
| Japan | APPI / Specified Email Act | Sender identification, opt-out, prior consent for marketing |
| Other jurisdictions | Vary — check local | Common pattern: working unsub + sender identification + truthful subject |

**For all jurisdictions, include in every cold email:**
- Your real name and company
- A physical mailing address (PO Box is fine)
- An unsubscribe path (one click is best)
- Truthful subject line

This is non-negotiable. Skip it and you risk fines + ISP blacklisting.

---

## Bottom line

Most "my cold email isn't working" is actually "my cold email isn't landing." Before you rewrite the copy, fix the infrastructure. Once infrastructure is solid, copy starts to matter again.
