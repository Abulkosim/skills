# Contributing

This catalog optimizes for **judgment, not volume**. A contribution is a skill
*plus its proof* - see [docs/authoring.md](docs/authoring.md) for the folder
layout, eval requirements, and local workflow.

## Acceptance bar (non-negotiable)

1. `skillproof validate`, `skillproof scan`, `skillproof verify` pass in CI.
2. A full benchmark run is committed under `results/`, and the win rate vs the
   no-skill baseline is significantly above 50% (95% CI excludes 0.5) on the
   primary model.
3. The skill is small and targeted - one job per skill.
4. Version bumped + CHANGELOG entry for any skill content change.

Skills that don't beat baseline are not merged, however well-written. Often the
model already does that job well - that's a fine outcome to discover, and we'd
happily list the negative result in an issue for others to find.

## Practical notes

- Fixtures must be synthetic (no real PII, no copyrighted text).
- Fork PRs: eval jobs run only after a maintainer applies the `run-evals`
  label (secrets protection - see [docs/security-policy.md](docs/security-policy.md)).
- Rubric changes are new files (`quality-v2.md`), never edits in place.
