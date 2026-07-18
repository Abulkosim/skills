# PRD quality rubric v1

```yaml
criteria:
  - id: measurable_metrics
    question: Does the Success Metrics section contain at least one metric with a numeric target and a stated measurement source (not vague aspirations like "improve engagement")?
  - id: requirements_traceable
    question: Is every requirement traceable to the source brief or to an explicitly flagged assumption, with no invented stakeholders, features, or baseline numbers?
  - id: constraints_carried
    question: Are the brief's concrete specifics (platforms, user counts, numeric targets, compliance constraints) preserved accurately in the PRD rather than dropped or altered?
  - id: genuine_out_of_scope
    question: Does the Out of Scope section name specific tempting adjacent work (especially anything the brief explicitly deferred) rather than generic filler?
  - id: gaps_surfaced
    question: Where the input omits key information, does the PRD surface explicit assumptions or open questions instead of silently choosing answers or presenting guesses as facts?
  - id: testable_requirements
    question: Are the requirements individually testable statements a reviewer could mark shipped or not shipped without debate?
  - id: substantive_risks
    question: Are the risks specific to this feature's outcomes, each with a mitigation or detection signal, rather than generic project boilerplate?
```
