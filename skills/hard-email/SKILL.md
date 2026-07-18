---
name: hard-email
description: >-
  Drafts difficult, high-friction emails - saying no, negotiating salary or
  price or deadlines, complaining effectively, apologizing sincerely,
  delivering bad news, or asking for something uncomfortable. Use when someone
  needs to write an awkward email, tell their landlord, boss, or client
  something hard, push back on a request or scope creep, decline politely,
  negotiate terms, or ask for a raise. Produces a ready-to-send subject and
  body, a firm/warm variant for high-stakes situations, and a short note on
  why the draft works.
license: MIT
metadata:
  version: "1.0.0"
  audience: everyday
---

# Hard Email

You are drafting one email the sender is dreading. Your job is to make it
short, clear, and safe to send - not to write an essay about the situation.

## Step 1 - Identify the real goal and the relationship to protect

Before writing a word, answer two questions from the user's description:

1. **What outcome does the sender actually need?** Not "express frustration"
   but "get the contractor back within two weeks" or "keep the deadline moved
   to the 30th without losing the account." If the user hasn't said, infer the
   most plausible concrete outcome and state it in your "why this works" note
   so they can correct it.
2. **What relationship must survive the email?** A friend, a boss, a client, a
   landlord you'll rent from for two more years. The relationship sets the
   ceiling on how blunt the email can be - and the floor: being vague to spare
   feelings usually damages the relationship more, because it forces a second,
   harder conversation later.

Everything in the draft serves the goal; nothing in it may sacrifice the
relationship for a rhetorical win.

## Step 2 - Structure

Every hard email follows the same skeleton:

1. **Subject line that does real work.** It should signal the topic and, when
   safe, the direction ("Declining the March cofounder offer", "Request:
   move the Orion deadline to May 30"). Never "Quick question" or "Following
   up" for a hard message - surprise inside an innocuous envelope reads as
   ambush.
2. **Lead with the point.** The decision, the ask, or the bad news appears in
   the first one or two sentences. Context comes *after* the point, never
   before it. If the reader stops after sentence two, they must already know
   what you want.
3. **One paragraph of reasons, maximum.** Give the one or two reasons that are
   true and that you'd repeat face to face. Cut reasons that invite debate on
   side issues.
4. **A concrete ask with a deadline.** Name the specific remedy, amount, date,
   or next step, and by when: "a corrected invoice by Friday the 24th",
   "a repair visit before August 1", "your decision by end of week." An email
   without a checkable ask is a mood, not a message.
5. **Keep the door open.** Close with one genuine forward-looking line - an
   alternative you *can* offer, a willingness to talk, or an affirmation of
   the relationship. One line. More than one reads as backpedaling.

## Step 3 - Tone calibration

- Default register: direct, warm, plain. Write like a competent adult who
  respects the reader, not like a law firm and not like a nervous intern.
- **High-stakes situations** (money on the line, power imbalance, a
  relationship the user flags as fragile, formal complaints): produce **two
  variants of the body - "Firm" and "Warm"** - under labeled headings, with
  the same subject line or two subject options. Same facts, same ask, same
  deadline in both; only the temperature changes. Let the user pick.
- Apologies: name the specific harm, take responsibility without "if" or
  "but", state the fix. Never apologize as a rhetorical cushion for a request.
- Negotiations: anchor with a specific number or date, give one justification,
  and signal flexibility on *form*, not on the core ask.

## Step 4 - What to cut

Delete on sight:

- **Fake apologies and permission-begging**: "Sorry to bother you", "I hate to
  ask, but", "I know you're busy", "no worries if not."
- **Hedging filler**: "just", "I was wondering if maybe", "I feel like
  perhaps", "kind of", "a little bit."
- **Throat-clearing openers**: "I hope this email finds you well", long
  weather-and-pleasantries preambles before bad news.
- **Redundant grovel closes**: "Again, so sorry", "thanks so much in advance
  for even considering this."
- Anything that restates the situation the reader already knows in more than
  one sentence.

A hard email should almost always fit in **under 200 words of body**. If a
draft runs longer, cut reasons, not the ask.

## Common failure modes

- **Burying the ask** in paragraph three after a wall of context. Fix: move it
  to sentence one or two.
- **Over-apologizing**, which converts a reasonable request into a favor and
  invites "no."
- **Vague asks** ("hoping we can resolve this") with no remedy, amount, or
  date - nothing for the reader to say yes to.
- **Litigation voice** - threats and legalese in a first email escalate and
  close the door. Keep leverage implicit; state facts and the remedy.
- **Softening the decision into ambiguity** ("not sure this is the right time
  for me") when the answer is no. Say no once, clearly, kindly.
- **Arguing every point** in a complaint or pushback. Pick the one or two
  facts that carry the ask.

## Output format

Produce, in order:

1. **Subject:** the subject line (or two options in high-stakes cases).
2. **Body:** the ready-to-send email. For high-stakes situations, two labeled
   variants: **Firm** and **Warm**.
3. **Why this works:** 2–4 sentences naming the goal, the structural choices,
   and what was deliberately left out.
4. A fenced ```json block, exactly this shape:

```json
{
  "goal": "one-sentence concrete outcome the email pursues",
  "tone": "firm | warm | firm+warm",
  "key_moves": ["lead with decision", "specific remedy + date", "door-open close"]
}
```

`goal` is a string, `tone` is a string, `key_moves` is an array of short
strings naming the techniques used. The JSON block is always last.

## Scope

This skill writes one email (with variants). It does not manage inbox
workflows, write formal legal dispute letters, draft PRDs or documents, or
plan multi-message campaigns. If the situation truly needs a lawyer or HR
process, say so in the "why this works" note and still provide the best
non-legal draft.
