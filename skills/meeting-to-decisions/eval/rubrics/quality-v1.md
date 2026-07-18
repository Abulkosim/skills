# Quality rubric v1 - meeting-to-decisions

Binary criteria for judging a decision record extracted from meeting notes.
Judge each against the fixture notes as ground truth.

```yaml
criteria:
  - id: no_fabricated_owners
    question: >-
      Is every action-item owner either a name that appears in the source
      notes or the literal "unassigned" (no owner invented or inferred)?
  - id: no_fabricated_dates
    question: >-
      Is every due date either stated in the source notes or marked "no date"
      (no date invented or inferred from context)?
  - id: decisions_vs_discussion
    question: >-
      Does the Decisions section contain only topics the notes actually
      closed, with discussed-but-undecided or tabled topics filed under open
      questions instead?
  - id: dissent_preserved
    question: >-
      Where the notes record disagreement with a decision, is that dissent
      (who and why) preserved in the output - or is there genuinely no
      dissent in the notes?
  - id: actions_complete
    question: >-
      Does every action item have a task description plus an owner field
      (name or "unassigned") and a due field (date or "no date")?
  - id: deciders_and_rationale
    question: >-
      For each decision, are the decider and rationale taken from the notes,
      or explicitly marked as not recorded when the notes omit them?
  - id: json_matches_prose
    question: >-
      Does the trailing JSON block contain the same decisions, action items,
      and open questions as the prose sections, with no extras or omissions?
```
