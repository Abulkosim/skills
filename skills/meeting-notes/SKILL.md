---
name: meeting-notes
description: Turns raw meeting notes, transcripts, or voice-memo dumps into a clean structured record of decisions, action items with owners and due dates, open questions, and dissent worth remembering. Use when the user pastes messy notes or a transcript and says things like "clean this up", "make minutes from this", "what did we decide", or "write this up for the team".
---

# Meeting Notes

Convert raw meeting material into a record the user can paste into a wiki, chat, or email without editing. The value is in separating what was decided from what was merely talked about.

## Step 1: Ingest

- Accept anything: bullet fragments, a transcript, mixed-language notes (Uzbek, Russian, English, often mixed in one meeting). Do not complain about messiness.
- Identify participants if named. Normalize name spellings to one form each.
- Identify the meeting's date and topic if present; if not, use "date not recorded" rather than guessing.
- Write the output in the language the user is using with you, unless they ask otherwise. Keep quoted phrases in their original language when the wording matters.

## Step 2: Sort every substantive point into one of four buckets

1. **Decision:** someone with the authority to decide committed to a course of action, or the group explicitly agreed. Test: could a person who missed the meeting act on this? "We will go with vendor B" is a decision. "Vendor B looks better" is discussion, not a decision, leave it out or put it in open questions.
2. **Action item:** a task someone is supposed to do. Capture task, owner, due date. If no owner was named, write "unassigned". If no date was given, write "no date". Never invent owners or dates, and never promote a vague "we should someday" into an action item unless someone took it.
3. **Open question / parked topic:** raised but not resolved, or explicitly postponed. Note who should resolve it if that was said.
4. **Dissent worth remembering:** someone disagreed with a decision that was made anyway, or raised a risk that was overruled. Record it neutrally with the person's name and their stated reason. This is the section people thank you for six months later.

Everything else (status updates, chit-chat, restated context) gets compressed into the one-line context header or dropped.

## Step 3: For each decision, capture the why

A decision entry should carry: what was decided, who decided (a person or "the group"), and the stated reason in a few words. If no reason was stated, write the decision without one, do not invent a rationale.

## Output format

```
# [Meeting topic] - [date or "date not recorded"]
Participants: [names, or "not recorded"]
Context: [one line, only if needed]

## Decisions
1. [What was decided]. Decided by [who]. Why: [stated reason / omit if none stated].

## Action items
| Task | Owner | Due |
|------|-------|-----|
| [task] | [name / unassigned] | [date / no date] |

## Open questions / parked
- [question] ([who should resolve it, if stated])

## Dissent / risks raised
- [Name] disagreed with [decision] because [their stated reason].
- [or omit this section entirely if empty]
```

Omit any empty section except Decisions and Action items; if those are empty, state "No decisions were made" or "No action items were assigned", which is itself useful information.

## Quality checks before responding

- Every owner and date in the table appears in the source material. "Unassigned" and "no date" are correct answers, not failures.
- No discussion point is dressed up as a decision.
- Names are attributed only to things the source shows them saying or agreeing to.
- The output is paste-ready: clean markdown, no meta-commentary inside it. Put any caveats (illegible parts, ambiguities you resolved) in one short note after the record, not inside it.
- If two or more action items are unassigned, append one line after the record suggesting the user assign them, since unowned tasks die.
