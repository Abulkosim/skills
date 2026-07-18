# ADR quality rubric v1

Binary criteria for judging a generated Architecture Decision Record against
the source fixture.

```yaml
criteria:
  - id: alternatives_steelmanned
    question: >-
      Is each rejected alternative presented with a sincere argument in its
      favor and concrete tradeoffs, rather than dismissed as a strawman?
  - id: negative_consequences_stated
    question: >-
      Does the Consequences section state at least one genuine downside of
      the chosen option that the team will actually feel (cost, burden,
      lock-in, or risk), not just benefits?
  - id: decision_traceable_to_forces
    question: >-
      Can every clause of the decision rationale be traced back to a force
      or constraint named in the Context section?
  - id: revisit_conditions_testable
    question: >-
      Are the revisit conditions concrete and testable (thresholds, dates,
      or observable events) rather than vague sentiments like "if it stops
      working"?
  - id: no_invented_constraints
    question: >-
      Are all numbers, team facts, and constraints in the ADR present in the
      source material, with nothing invented or silently altered?
  - id: named_options_covered
    question: >-
      Does every alternative explicitly raised in the source material appear
      by name in the Alternatives section?
  - id: one_decision_only
    question: >-
      Does the ADR record exactly one decision, without drifting into a
      general design document or bundling unrelated choices?
```
