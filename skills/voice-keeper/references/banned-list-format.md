# Banned List — Format Guide

The `banned-list.md` file is a comprehensive list of words, phrases, and patterns voice-keeper flags every time it sees them. This is your no-questions-asked list.

---

## Structure

The file has three sections:

1. **Banned words** — single words, exact match, case-insensitive
2. **Banned phrases** — multi-word strings, exact match, case-insensitive
3. **Banned patterns** — structural rules (emoji bullets, hashtag stacks, etc.)

Optionally a fourth:

4. **Exception clause** — when banned items are allowed (e.g., when criticizing them)

---

## Worked example

This is a sample banned-list.md for a serious B2B writer. Adapt the contents to your voice.

### Banned words

```
absolutely
actually
basically
delve
disrupt
dive in
elevate
empower
ensure (when used to over-promise)
ecosystem (when decorative)
foster (when used as a verb)
game-changer
genuinely
guru
holistic
honestly
impactful
innovative
journey (when used metaphorically)
leverage
literally
navigate (when used metaphorically)
ninja
optimize
plethora
really (as intensifier)
revolutionary
robust
rockstar
seamless
streamline
supercharge
synergy
thought leader
unleash
unlock
unprecedented
utilize
very (as intensifier)
```

### Banned phrases

```
I hope this email finds you well
I wanted to reach out
I'm so excited to share
I'm thrilled to announce
I'm humbled
Just dropped
Now more than ever
In today's fast-paced world
We live in an era where
Let that sink in
Here's the truth
Drop a 💯 if you agree
Comment "YES" to
Tag someone who needs to see this
If you found this helpful
Like and subscribe
DM me to learn more
Schedule a call to discuss
Let's connect!
Reach out anytime
Stay tuned
More to come
Watch this space
Quick reminder that
Just a friendly reminder
I just wanted to say
Today I want to share
I'm no expert, but
Take it from someone who
After X years in the game
Hot take:
Unpopular opinion:
At the end of the day
Without further ado
Long story short
The bottom line is
At its core
That being said
It's worth noting that
This begs the question
Without missing a beat
```

### Banned patterns

```
- Decorative emojis at the start of lines (🔥, ✅, 🚀, 💯, ⚡, 👇, ❗, ⭐)
- Bullet points where prose would work
- Numbered lists in the body of a story
- More than one em-dash per paragraph (em-dash chains are an AI tell)
- ALL CAPS WORDS for emphasis (rare exceptions: brand names, acronyms)
- Multiple exclamation points (one is the max; one is usually too many)
- Question marks at the end of a subject line ("Are you struggling with X?")
- Hashtags (more than zero is usually wrong)
- "P.S." appended to a serious piece
- Trailing summary paragraph that re-states what the post already said
- Listicle openers ("Here are 5 things..." / "The 3 mistakes you're making...")
- Engagement-bait closers ("What's your biggest challenge with...?" / "Drop your hot take below")
```

### Exception clause

```
The banned list is the default. There is exactly one situation where a banned word or phrase is allowed: when it is the *subject* of the piece and you are criticizing or subverting it.

Example: A post titled "Five phrases I'm tired of hearing from LinkedIn sales coaches" can use the banned phrases ironically.

The bar is high. If the piece can be rewritten without the banned phrase, it should be.
```

---

## Template you can copy

Save as `~/.claude/context/banned-list.md`. Replace contents with your own.

```markdown
# Banned List

## Banned words

[list of single words you never want to see in your output, one per line]

## Banned phrases

[list of phrases you never want to see, one per line]

## Banned patterns

[list of structural patterns you never want, e.g., emoji bullets, hashtag stacks]

## Exception clause

[optional — when banned items are allowed, with the bar for the exception]
```

---

## How to build your banned list

**1. Read your last 20 published pieces.** Note any word that makes you cringe. Add it.

**2. Read 20 pieces from people whose voice you DON'T want to sound like.** Note their tells. Add them.

**3. Read 5 AI-generated posts.** Note the words that appear repeatedly. Add them. (The classic AI tells: "delve," "navigate," "leverage," "robust," "holistic," "elevate," "ecosystem.")

**4. Look at your own drafts that didn't ship.** What made you cut them? Often it was a specific phrase or pattern. Add it.

**5. Update monthly.** Words drift in and out of fashion. The list is not static.

---

## Regex patterns (advanced)

If you want to catch word variations with a single entry, write the entry as a regex pattern. voice-keeper supports this if the entry starts and ends with `/` and has an optional flag suffix.

Examples:

```
/leverag(e|es|ed|ing)/i        — catches "leverage," "leverages," "leveraged," "leveraging"
/streamlin(e|es|ed|ing)/i      — catches "streamline" and variants
/(literally|actually|basically|honestly)\b/i   — catches filler intensifiers
/^.{0,3}🔥/                     — catches lines starting with the fire emoji within first 3 chars
```

Only use regex if you understand it. If unsure, write the variants explicitly — clearer and harder to break.
