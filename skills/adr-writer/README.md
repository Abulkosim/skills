# adr-writer

Turns a technical decision context — a brief, a constraint list, or a messy
discussion thread — into a rigorous, Nygard-style Architecture Decision
Record. The output captures the forces driving the decision, states the
decision with a rationale traceable to those forces, steelmans at least two
genuinely considered alternatives, admits negative consequences alongside the
positive ones, and lists concrete conditions under which the decision should
be revisited. It ends with a machine-readable JSON footer summarizing the
decision, alternatives, downsides, and revisit triggers.

This skill writes ADRs only. For full RFCs/design docs, PRDs, or incident
postmortems, use the corresponding skill.

## Example

Ask:

> We picked Postgres logical replication over Debezium for syncing our orders
> table to the analytics warehouse. Team of 5, no Kafka in the stack, sync lag
> must stay under 60 seconds. Write an ADR.

You get back an ADR shaped like:

```markdown
# ADR-XXX: Use Postgres logical replication for orders-to-warehouse sync

## Status
Proposed — 2026-07-18

## Context
- Sync lag must stay under 60 seconds (hard constraint).
- Team of 5 engineers; no Kafka or Connect infrastructure exists today...

## Decision
We will use Postgres logical replication... because it meets the 60-second
lag budget without introducing a new streaming platform for a 5-person team.

## Alternatives Considered
### Debezium + Kafka Connect
Best case: battle-tested CDC with rich downstream fan-out...
Why not chosen: requires operating Kafka, which the team of 5 cannot staff...

## Consequences
Positive: ... Negative: replication slots can bloat WAL on the primary during
warehouse downtime; the team accepts monitoring slot lag as a new on-call duty.

## Revisit When
- Sync lag exceeds 60s for two consecutive weeks...
```

...followed by a fenced `json` block with `decision`,
`alternatives_considered`, `negative_consequences`, and `revisit_when`.

## Scorecard

<!-- scorecard:start -->
![status](https://img.shields.io/badge/status-not%20yet%20benchmarked-lightgrey)
<!-- scorecard:end -->
