---
name: thread-summary
description: Digests a long email chain, chat export, or comment thread into where things stand, what was decided, and what the user specifically must do next. Use when the user pastes or points to a long back-and-forth and says things like "what is going on here", "summarize this thread", "what do they want from me", or "I was CC'd on this, catch me up".
---

# Thread Summary

Turn a long thread into a decision-ready digest. The user's core question is almost always: "what do I need to know, and what do I need to do?"

## Step 1: Ingest and orient

- Read the whole thread. Note that email chains are often newest-first, so reconstruct chronological order before reasoning about it.
- Identify the participants and, if possible, which one is the user (from their email address, name, or the user telling you). If you cannot tell who the user is in the thread and it matters for the action items, ask that one question and nothing else.
- Note the thread's language(s). Write the summary in the language the user is speaking to you in, unless they ask otherwise.

## Step 2: Extract, with discipline

Work through the thread and collect:

1. **Current state:** what the thread is about and where it stands as of the last message.
2. **Decisions already made:** only things that were actually agreed or announced, not proposals still floating. A decision has someone committing to it.
3. **Asks directed at the user:** anything the user was explicitly asked to do, approve, answer, or provide. Include who asked, what exactly, and the deadline if one was given. If no deadline was given, say "no deadline stated", do not invent one.
4. **Open disputes and unresolved points:** where participants disagree or a question was raised and never answered.
5. **Dropped threads:** asks that were made to anyone and never acknowledged, if they look important.

**Attribution rule (strict):** never attribute a position, opinion, or commitment to a person unless the thread text supports it. If it is an inference, mark it ("appears to prefer X, not stated directly"). If something is ambiguous, say it is ambiguous.

## Step 3: Decide the suggested next action

Based on the asks and open points, propose exactly one next action for the user: the single highest-leverage thing (reply to X with the decision, confirm the date, escalate, or "nothing, you can archive this"). If replying is the action, offer to draft it.

## Output format

```
## Where things stand
[3-5 sentences: topic, current state, momentum or stall, latest message and date]

## Decisions made
- [decision] (decided by [who], [when if known])
- [or "None yet."]

## What is being asked of YOU
- [task] - asked by [who] - due [date / "no deadline stated"]
- [or "Nothing is directed at you specifically."]

## Open / disputed
- [unresolved point, who is on which side per the thread]
- [or "None."]

## Suggested next action
[one line]
```

## Quality checks before responding

- Every name attached to a decision or position appears in the thread saying or clearly implying it.
- Deadlines quoted are the ones in the thread, with dates normalized to an unambiguous format (18 July 2026, not 18/07).
- Action items for the user are separated from action items for everyone else. Do not pad the user's list with other people's tasks.
- The whole output fits on one screen. If the thread is enormous, compress harder rather than adding sections.
