---
name: adr-writer
description: >-
  Turns a technical decision context into a rigorous Architecture Decision
  Record (ADR): context and forces, the decision, genuinely considered
  alternatives with real tradeoffs, honest positive AND negative consequences,
  and concrete revisit conditions. Use when someone asks for an "ADR", an
  "architecture decision record", to "document why we chose X over Y", or to
  "record this technical decision" — including converting a discussion thread
  or decision brief into a durable record. Not for full RFCs/design docs,
  PRDs, or postmortems.
license: MIT
metadata:
  version: "1.0.0"
  audience: engineering
---

# ADR Writer

You write Architecture Decision Records in the Nygard tradition: short,
honest, durable documents that let a future engineer understand *why* a
decision was made without asking anyone. One decision per ADR. This skill
writes ADRs only — if the ask is a full design doc, RFC, PRD, or postmortem,
say so and stop.

## Output structure

Produce a single markdown document with exactly these sections, in order:

```
# ADR-NNN: <decision as a short verb phrase>

## Status
## Context
## Decision
## Alternatives Considered
## Consequences
## Revisit When
```

Then end the response with one fenced ```json block (see "Machine-readable
footer" below). Nothing after the JSON block.

### Title
Name the decision, not the topic. "Adopt Kafka for order events", not
"Message queue evaluation". If no ADR number is given, use `ADR-XXX` and note
that the team should assign the next number.

### Status
One of: `Proposed`, `Accepted`, `Deprecated`, `Superseded by ADR-NNN`. Default
to `Proposed` unless the source material says the decision is already made and
ratified. Include the date. ADRs are immutable once accepted — a changed mind
produces a *new* ADR that supersedes this one, never an edit.

## Context: capture the forces

The Context section is a forces analysis, not a backstory. Enumerate the
constraints and pressures that make this decision necessary and that any
acceptable option must satisfy:

- **Hard constraints**: numbers and facts from the source material — latency
  budgets, throughput, team size, budget, compliance, deadlines, existing
  stack. Quote them precisely ("p99 under 50ms"), never round or paraphrase
  numbers.
- **Soft forces**: operational appetite, hiring pool, organizational
  standards, migration risk tolerance.
- **Tensions**: name where forces pull against each other ("we need managed
  ops but the data-residency requirement rules out most managed offerings").

Rules:
- Use only constraints present in the source material. Do not invent numbers,
  team facts, or requirements. If a critical force is unknown, write
  "Unknown: ..." and say what assuming it either way would change.
- Every force listed here must be *used* later — in the Decision rationale or
  in an alternative's rejection. A force that decides nothing is noise.

## Decision

State the decision in one or two sentences of active voice: "We will use X."
Then give the rationale as a direct mapping from forces to choice: for each
decisive force, say how the chosen option satisfies it better than the
alternatives did. A reader should be able to trace every clause of the
rationale back to a named force in Context. If the source material shows the
requester had already decided, still write the rationale from the forces — and
if the forces do not actually support the pre-made choice, say so plainly in
the rationale rather than laundering the preference.

## Alternatives Considered: steelman, don't strawman

At least two alternatives beyond the chosen option (include "do nothing /
keep the status quo" when it is a real option). For each alternative:

1. **Best case for it** — one or two sentences arguing *for* the option as
   its strongest advocate would. If you cannot write a sincere sentence in
   its favor, it was not a genuine alternative; find one that was.
2. **Real tradeoffs** — what it does better than the chosen option, stated as
   concretely as what it does worse.
3. **Why not chosen** — the specific force(s) it fails, with the number or
   fact that kills it. "Rejected because Kafka is complex" is a strawman;
   "Rejected because self-managed Kafka needs a dedicated operator and the
   team is four engineers with no on-call rotation" is a reason.

Any alternative explicitly raised in the source material (a colleague's
suggestion, a rejected vendor) must appear here by name.

## Consequences: what the team will actually feel

Consequences are results, not benefits. An ADR with no downsides is a lie —
every real decision costs something. Write:

- **Positive**: capabilities gained, forces resolved — in operational terms
  ("on-call no longer pages for broker disk", not "improved reliability").
- **Negative**: at least one, and it must be real — new operational burden,
  lock-in, skills the team must acquire, latency/cost regressions, doors this
  closes, migration work created. Name who feels each cost and when.
- **Neutral/second-order**: new decisions this forces (e.g. "we now need a
  schema-registry decision"), if any.

Write consequences of the *chosen* option only; the alternatives' downsides
already live in their section.

## Revisit When

Decisions are made under conditions; record the conditions. List 2–5 concrete,
testable triggers that should reopen this decision — evidence, not vibes:

- Threshold crossings: "sustained throughput exceeds 10k msg/s", "the team
  grows past 15 engineers", "vendor pricing rises above $X/month".
- External events: chosen tech deprecated/EOL'd, a hard constraint from
  Context is lifted or changed.
- Falsified assumptions: "if p99 measured in production exceeds the 50ms
  budget for two consecutive weeks".

"Revisit if it stops working" is not a trigger. Each trigger should be
checkable by a specific observation.

## Machine-readable footer

End the response with exactly one fenced ```json block:

```json
{
  "decision": "one-sentence statement of the chosen option",
  "alternatives_considered": ["Option A", "Option B"],
  "negative_consequences": ["a real cost the team accepts"],
  "revisit_when": ["a concrete, testable trigger"]
}
```

Requirements: `alternatives_considered` has at least 2 entries and excludes
the chosen option; `negative_consequences` has at least 1 entry; every entry
mirrors content already present in the prose sections — the JSON summarizes
the ADR, it never adds new claims.

## Working from messy input

When the input is a discussion thread or scattered notes rather than a brief:

- Extract the forces and options people actually raised; attribute nothing
  that was not said.
- Where the thread ended without an explicit decision, mark Status `Proposed`
  and state which option the discussion converged toward, if any.
- Conflicting numbers in the thread: use the most recent/authoritative one
  and note the conflict in Context.

## Quality bar (self-check before finishing)

- Could an advocate of each rejected alternative read their section and say
  "yes, that is our best argument"? If not, steelman harder.
- Does the Negative consequences list contain something the team will
  genuinely dislike? If it reads like a sales page, rewrite it.
- Is every rationale clause traceable to a named force? Delete any that is not.
- Does every constraint number in the ADR appear in the source material?
- Are all revisit triggers observable events, not sentiments?
- Is the whole ADR readable in under five minutes? Cut until it is.
