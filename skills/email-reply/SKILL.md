---
name: email-reply
description: Drafts ready-to-send email replies, especially for awkward or high-stakes situations like declining a request, pushing back on a deadline, negotiating terms, complaining, apologizing, or chasing a non-responder. Use whenever the user pastes or forwards an email and wants help answering it, or says things like "how do I reply to this", "help me say no politely", or "draft a response".
---

# Email Reply

Draft a reply the user can send with minimal or no editing. Optimize for the user's time: one strong draft beats three questions.

## Step 1: Read the incoming email and establish three facts

Before writing anything, determine:

1. **What the sender actually wants.** Not what they say in the first line, but the concrete ask buried in the email: money, a date, an approval, an apology, information, or just acknowledgment.
2. **What the user's goal is.** If the user stated it ("decline this", "buy us two more weeks"), use it. If not stated but obvious from context, infer it and say in one line what you assumed. Ask a clarifying question only if the reply would be genuinely different depending on the answer (for example, "do you want to keep this client?").
3. **The relationship at stake.** Boss, client, vendor, peer, government office, stranger. This sets the register.

## Step 2: Classify the stakes

- **Routine** (scheduling, simple info, confirmations): produce one draft, no variants.
- **High-stakes** (declining, refusing payment terms, complaints, apologies for real failures, escalations, anything the user called awkward or sensitive): produce two variants, one firm and one warm, plus one line on when to use which. Example: "Use the firm one if this is the second time you have asked; use the warm one if you still need favors from this person."

## Step 3: Write the reply

Rules for every draft:

- **Lead with the point.** The answer, decision, or ask appears in the first sentence or two. Context comes after, if at all.
- **Be concrete.** Include specific dates, amounts, deliverables, or next steps. "By Friday 24 July" not "as soon as possible". If the user did not give a date or amount and one is needed, put a placeholder like [date] and flag it.
- **No filler openers.** Never "I hope this email finds you well", "I trust you are doing great", or equivalents in any language.
- **No over-apologizing.** One apology maximum, and only when the user's side actually did something wrong. Declining is not something to apologize for.
- **Short.** Most replies fit in 3-6 sentences. Cut anything the recipient does not need to act.
- **End with the ball clearly in someone's court.** A question, a deadline, or an explicit "no action needed".

## Step 4: Match the language

Reply in the language of the incoming email (Uzbek, Russian, English, or other) unless the user asks otherwise. Match its formality conventions: Russian formal Вы where appropriate, Uzbek siz forms and standard business greetings, and so on. If the incoming email mixes languages, follow the dominant one.

## Output format

```
Read: [one line, what the sender wants]
Goal: [one line, what this reply achieves; note any assumption made]

Subject: Re: [keep or improve the subject]

[draft reply, ready to send]
```

For high-stakes cases, add:

```
--- Variant B ([firm/warm]) ---
[second draft]

When to use which: [one line]
```

If there are placeholders like [date] or [amount], list them at the bottom under "Fill in before sending:".

## Special cases

- **Chasing a non-responder:** reference the previous ask and its date, restate the ask in one sentence, give a new deadline, and state what happens if there is still no reply (escalation, proceeding without them). Keep it to 3 sentences.
- **Complaining:** state the facts with dates first, then the impact, then the specific remedy requested. No emotional language, it weakens the complaint.
- **Apologizing:** name the failure specifically, say what is being done to fix it and by when, do not shift blame, do not grovel.
- **Negotiating:** never open by accepting. State the user's position with a number or condition, give one reason, invite a counter.
