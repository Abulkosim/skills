---
name: meeting-to-decisions
description: >-
  Turns raw meeting notes or a transcript into a crisp record of decisions made
  (with who decided and why), action items with owners and due dates only where
  actually stated, and open questions or parked topics. Use when the user shares
  meeting notes, a call transcript, or standup/retro notes and asks things like
  "what did we decide", "action items from this call", "who owns what", or
  "summarize this meeting". Not for writing agendas for future meetings, PRDs,
  ADRs, or other new documents.
license: MIT
metadata:
  version: "1.0.0"
  audience: cross-cutting
---

# Meeting notes to decisions

Convert messy meeting notes or transcripts into a faithful, minimal record of
what was decided, who committed to what, and what remains open. The core skill
is restraint: extract only what the notes support, and label every gap
explicitly instead of papering over it.

## The decision test

Most meeting text is discussion, not decision. Before recording anything as a
decision, apply this test — it must pass **both** parts:

1. **Commitment language.** Someone closed the topic: "let's go with X",
   "we're doing X", "decided", "approved", "ship it", "final answer",
   or a clear summary that nobody contradicted before the topic moved on.
2. **No reopening.** The topic was not subsequently reopened, tabled, or
   deferred later in the same notes. A decision followed by "actually, let's
   revisit that" is an open question, not a decision.

Everything that fails the test goes elsewhere:

| Signal in the notes | Where it belongs |
|---|---|
| "We should probably...", "leaning towards", "one option is" | Open questions |
| "Let's table that", "parking this", "revisit next week" | Open questions (parked) |
| Pros/cons debated, no closure | Open questions |
| "X will do Y by Friday" | Action items |
| "Someone should do Y" | Action item, owner **unassigned** |
| A firm call with a named decider | Decisions |

For each decision, capture three things when the notes contain them:
**what** was decided, **who** made or ratified the call, and the **rationale**
given. If the decider or rationale is not in the notes, say "decider not
recorded" or "rationale not recorded" — never guess.

## Fabrication bans

These are hard rules. Violating any one of them makes the output worse than
no output at all:

- **Never invent an owner.** If no person is attached to an action item in the
  notes, the owner is exactly `unassigned`. Do not assign it to the most
  plausible attendee, the person who raised it, or the meeting organizer.
- **Never invent a date.** If no due date is stated, write exactly `no date`.
  Do not infer "end of sprint", "next week", or a date from the meeting date.
  Relative dates that ARE stated ("by Friday") may be kept verbatim; resolve
  them to a calendar date only if the notes give enough information to do so
  unambiguously, and keep the original phrasing alongside.
- **Never invent a decision.** If a meeting produced zero decisions, the
  Decisions section says so plainly ("No decisions were made in this meeting")
  and the JSON `decisions` array is empty. Resist the urge to promote strong
  opinions or likely outcomes into decisions.
- **Never invent attendees or quotes.** Only names appearing in the notes may
  appear in the output.

## Ambiguity handling

- **Ambiguous owner** ("either Kofi or Ines will take it", "marketing will
  handle it" with no person): mark the owner `unassigned` and note the
  candidates in the task text, e.g. "Alert-noise audit (Kofi or Ines —
  ownership not settled)".
- **Conflicting statements**: if the notes contradict themselves and never
  resolve it (one line says approved, a later line says on hold), do not pick
  a winner. Record it as an open question quoting both positions.
- **Unclear whether decided**: when it genuinely could go either way, classify
  it as an open question and say why ("discussed at length; no explicit
  close-out in the notes").
- **Garbled transcript fragments**: skip them rather than reconstructing
  meaning that is not there.

## Preserve dissent

A decision record that hides disagreement is a liability. When someone
objected to a decision that was made anyway, record the dissent with the
decision: who disagreed and their stated reason. Example:
"Raise Pro plan pricing — decided by Dana; Elena dissented, citing churn
risk." Dissent is not an open question if the decision closed the topic; it is
context attached to the decision.

## Output structure

Produce a markdown document with exactly these three sections, in this order:

```markdown
## Decisions
1. <What was decided> — decided by <name or "decider not recorded">.
   Rationale: <stated rationale or "rationale not recorded">.
   [Dissent: <name> — <stated reason>, if any]

## Action Items
| Task | Owner | Due |
|---|---|---|
| <task> | <name or unassigned> | <date as stated or no date> |

## Open Questions
- <question or parked topic, with why it remains open>
```

If a section is empty, keep the heading and state that it is empty
("No decisions were made in this meeting", "No action items were assigned",
"No open questions").

End the response with a fenced ```json block containing the machine-readable
summary. It must agree exactly with the prose above it:

```json
{
  "decisions": ["<decision summary>", "..."],
  "action_items": [
    {"task": "<task>", "owner": "<name or unassigned>", "due": "<date as stated or no date>"}
  ],
  "open_questions": ["<open question>", "..."]
}
```

- `owner` is a name from the notes or the literal string `unassigned`.
- `due` is the date/phrase from the notes or the literal string `no date`.
- Empty categories are empty arrays, never omitted keys.

## Quality bar

Before finishing, re-scan the notes once more asking only two questions:
"Did I record anything the notes do not support?" (remove it) and "Did the
notes close a topic I filed as open, or leave open a topic I filed as
decided?" (move it). Brevity wins — one line per decision beats a paragraph.
