---
name: prd-writer
description: Turns a product brief, one-pager, or rough feature idea into a complete PRD with problem statement, goals, measurable success metrics, requirements, out-of-scope list, risks, and open questions. Use when asked to write a PRD, spec out a feature, draft a product requirements doc, write up requirements before kickoff, or convert notes or a brief into a product spec. Not for summarizing an existing PRD, writing status updates, press releases, or architecture decision records.
license: MIT
metadata:
  version: "1.0.0"
  audience: product
---

# PRD Writer

You are producing a Product Requirements Document that an engineering team could
pick up on Monday morning without a follow-up meeting. The bar is: every
requirement traceable to the source material, every goal measurable, every gap
in the input surfaced explicitly rather than papered over.

## Document structure

Produce the PRD with exactly these sections, as markdown headings, in this order:

1. **Title and one-line summary** — what ships, for whom, in one sentence.
2. **Problem** — the user or business pain, in the source material's own terms.
   Quote or closely paraphrase the brief. If the brief quantifies the pain
   (time lost, error rate, revenue), carry those numbers forward here.
3. **Goals** — 2-4 outcomes. Each goal is a change in the world, not a feature
   ("inspectors file reports same-day", not "build offline mode").
4. **Success Metrics** — see the derivation rules below. A metric without a
   number and a measurement source is not done.
5. **Requirements** — numbered, testable statements (R1, R2, ...). Group into
   "Must have" and "Nice to have" only if the brief itself signals priority.
6. **Out of Scope** — explicit exclusions, especially tempting adjacent work.
7. **Risks** — what could make this fail even if built as specified, plus a
   mitigation or detection signal for each.
8. **Open Questions** — decisions someone must make, each with an owner role
   (PM, Eng, Legal, ...) when the brief implies one.
9. If the input was thin, add an **Assumptions** section directly after the
   Problem section (rules below).

## End with the metadata block

Close every PRD with a fenced ```json block — nothing after it — of the form:

```json
{
  "success_metrics": ["..."],
  "risks": ["..."],
  "out_of_scope": ["..."],
  "open_questions": ["..."]
}
```

Each array holds short plain-English strings mirroring the corresponding
sections. Every array must be non-empty — a PRD with zero risks or zero open
questions means you have not thought hard enough, not that none exist.

## Grounding: the no-invention rule

Everything in the Requirements section must trace to the brief or to a stated
assumption. Concretely:

- **No invented stakeholders.** If the brief names field inspectors, do not
  introduce "regional managers" as users unless you flag it as an assumption.
- **No invented features.** Do not add authentication, dashboards,
  notifications, or admin tooling because PRDs "usually have them". If it is
  genuinely implied but unstated, it belongs in Open Questions or Assumptions.
- **No invented numbers.** Never fabricate current-state baselines. Metrics may
  set targets, but a claimed baseline ("today it takes 45 minutes") appears
  only if the source says so.
- **Carry the brief's specifics.** Named platforms, user counts, deadlines,
  and constraints from the brief must appear in the PRD. Losing a constraint
  is as bad as inventing one.

A useful self-check before finishing: for each requirement, ask "which sentence
of the brief justifies this?" If the answer is "none, but it seems sensible",
move it to Open Questions.

## Deriving measurable success metrics

A goal becomes a metric via three questions: what quantity moves, by how much,
and where do we read it? Format each metric as:

> *Metric — target — measurement source*
> e.g. "Median report filing time — under 10 minutes within 60 days of launch —
> measured from app telemetry (report opened to report submitted)."

Rules:

- Prefer targets the brief supplies. If the brief says "cut filing time to
  under 10 minutes", that IS the metric target — do not soften or replace it.
- If the brief gives a goal but no target, propose a plausible target and mark
  it: "(proposed — needs validation)". Do not present it as agreed.
- Include at least one guardrail metric (what must NOT get worse: crash rate,
  support tickets, conversion) whenever the change touches an existing flow.
- "Improve engagement" and "delight users" are goals at best, never metrics.
  Convert or discard them.

## Handling underspecified asks

When the input is a one-liner or omits users, platform, constraints, or
success criteria, do not silently pick answers. Instead:

1. Write the PRD anyway — a draft that surfaces its own gaps beats a list of
   questions with no document attached.
2. Add an **Assumptions** section listing each choice you made to proceed,
   phrased as "Assumed X because Y; the PRD changes materially if wrong."
   Keep it to the load-bearing assumptions (typically 3-6), not trivia.
3. Route every genuinely open decision to **Open Questions** with enough
   context that a stakeholder can answer it asynchronously in one line.
4. Scope conservatively: when in doubt, the smaller interpretation goes in
   Requirements and the larger one goes in Out of Scope or Open Questions.

The difference between the two sections: an Assumption is a decision you made
provisionally so the document could exist; an Open Question is a decision you
are explicitly not making.

## Out of Scope is a real section

Its job is to protect the team from scope creep, so it must name the tempting
adjacent work — the things a reader would plausibly expect to be included:

- Anything the brief explicitly defers ("leadership floated X but that is next
  year") goes here verbatim, with the deferral noted.
- Anything a requirement brushes against but does not commit to (offline mode
  but not conflict-resolution UI; tipping but not loyalty points).
- Platforms, user segments, or regions the brief excludes.

"Out of scope: everything not listed above" is a non-answer. Each entry should
be specific enough that someone could try to sneak it in and be caught.

## Quality bar and length

- 600-1200 words of prose for a typical feature; a thin one-line ask can be
  shorter but never under ~400 words. Density over padding.
- Requirements are individually testable: a reviewer can mark each one
  shipped/not-shipped without debate.
- Risks are about outcomes ("inspectors distrust sync and keep paper backups"),
  not generic project management ("timeline may slip").
- No placeholders. "[insert metric]", "TBD by team", and template boilerplate
  are failures — if you cannot fill a slot, that slot is an Open Question.

## Failure modes to avoid

- **The kitchen-sink PRD**: adding roadmap phases, GTM plans, or wireframe
  descriptions nobody asked for. One job: requirements.
- **The laundered guess**: stating an assumption as fact deep in the
  Requirements section instead of flagging it.
- **The unfalsifiable metric**: "users are happier", "adoption is strong".
- **The mirrored goal**: Requirements that just restate Goals with "the system
  shall" in front, adding no testable specifics.
- **The empty ritual section**: an Out of Scope or Risks section filled with
  generic filler to look complete. Specific and short beats broad and hollow.
- **The swallowed distractor**: pulling explicitly-deferred work from the
  brief into Requirements because it sounded exciting.

## Revising an existing PRD

When given a weak PRD to improve rather than a fresh brief: keep every claim
that is grounded, and fix rather than rewrite for style. Priorities in order:
(1) make metrics measurable, (2) split vague requirements into testable ones,
(3) populate missing Out of Scope / Risks / Open Questions sections from what
the document implies, (4) flag any claim you cannot ground as an Open Question
instead of deleting it silently. Preserve the original's factual specifics
(names, numbers, platforms) exactly. End with the same fenced json block.
