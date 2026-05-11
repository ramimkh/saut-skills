# saut-skills

> A Claude Skills library for operators who care about voice fidelity, conversion craft, and disciplined sales workflows.

Built by [Rami Khairallah](https://linkedin.com/in/ramimkhairala).

Every skill in this repo is a framework. You bring the context. The skills do not embed any author's brand voice, banned-word list, ICP, or proprietary methodology — they expect you to supply yours at runtime. That's what makes them powerful: they personalize to *you*, not to whoever shipped them.

---

## What's inside

### Foundation skill

- **voice-keeper** — vets, scores, and rewrites any draft against the voice rules and banned-word list you supply. Required gate before any publishing skill ships output.

### Writing skills

- **cold-outreach** — drafts cold B2B emails and follow-up sequences that read like a human wrote them
- **landing-copy** — conversion copywriting for homepages, landing pages, pricing, feature, and about pages
- **email-sequence** — lifecycle, nurture, re-engagement, post-purchase, and launch email programs

### Sales engineering skills

- **sales-engineer** — technical discovery, solution architecture, demo prep, standalone POC planning, technical objection handling, competitive positioning
- **rfp-engineer** — RFP/RFI response workflow with bid/no-bid logic, coverage scoring, and gap analysis (use when there's a formal procurement document)
- **customer-pulse** — conversational front door for customer analysis. Pulls signals from Gmail, Granola, Calendar, CRM (if connected), synthesizes health + recommended actions
- **account-success** — deterministic portfolio analytics. The math engine customer-pulse hands off to. Use directly for whole-portfolio scoring.
- **revenue-operations** — pipeline analysis, forecast accuracy, GTM efficiency metrics (Magic Number, LTV:CAC, CAC payback, burn multiple)

---

## How it works — the framework + context pattern

Every skill expects two things at runtime:

1. **The skill** — the methodology, the proactive triggers, the workflow
2. **Your context** — a folder you maintain with files like `voice-rules.md`, `banned-list.md`, `icp.md`, `product-context.md`

The skill reads your context files when it runs. Without your context, the skill asks for it inline. With your context, the skill personalizes every output to your brand, your buyers, your rules.

**Default context location:**

```
~/.claude/context/
  voice-rules.md
  banned-list.md
  icp.md
  product-context.md
```

Each skill's SKILL.md tells you exactly which context files it expects.

**Example context templates** are included in `examples/context/` — generic versions you copy to `~/.claude/context/` and replace with your own.

---

## Install

### Option 1 — Claude.ai (no terminal)

1. Download the skill folder you want
2. Zip the folder (folder name = skill name)
3. Claude.ai → Settings → Customize → Skills → + → upload the zip
4. Toggle on

### Option 2 — Claude Code

```
git clone https://github.com/ramimkh/saut-skills.git ~/.claude/skills/saut-skills
```

Skills auto-load from `~/.claude/skills/`.

---

## How to use

Most skills auto-trigger on natural phrasing:

> "vet this draft" → invokes voice-keeper
> "write a cold email to a Series B founder" → invokes cold-outreach
> "help me respond to this RFP" → invokes rfp-engineer

Force-invoke by prefixing your prompt:

> "voice-keeper: check this against my banned list — ..."

---

## The quality bar

Every skill in this repo is scored against Anthropic's skill-creator rubric. Minimum bar to ship: **9.0 / 10.** See `SCORING.md` for the full rubric.

---

## Philosophy

Three things every skill in this repo enforces:

**1. The framework is generic. The context is yours.** No skill embeds anyone's brand voice or proprietary content. You bring those at runtime.

**2. Voice fidelity is non-negotiable.** Any skill that produces text routes through voice-keeper before output is final.

**3. Every rule explains itself.** No "ALWAYS do X" without a paragraph on why. Claude is smart enough to apply judgment when it knows the reasoning.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## License

MIT. See [LICENSE](LICENSE).

---

## Contact

Building skills with your own voice and brand requires context engineering more than prompt engineering. If you want to build your own context layer and don't know where to start, [DM me on LinkedIn](https://linkedin.com/in/ramimkhairala).

— Rami
