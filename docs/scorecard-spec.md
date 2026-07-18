# Scorecard specification

`scorecard.json` is the machine-readable source of truth for every published
claim about a skill. It is **always generated** by `skillproof score`, never
hand-edited, and validated against `schemas/scorecard.schema.json` in CI.

## Fields

| Field | Meaning |
|---|---|
| `skill`, `skill_version` | Name and semver from SKILL.md frontmatter |
| `skill_content_hash` | sha256 over the portable skill files (excludes eval/, README, CHANGELOG, scorecard). If this doesn't match the current folder, CI blocks until the benchmark is re-run |
| `harness_version` | skillproof version that produced the card |
| `security` | `pass` / `warn` / `fail` + scanner version + finding count |
| `results[]` | One row per benchmark run (model × date) |
| `freshness` | `fresh` / `stale` (>90 days or deprecated model) / `unverified` |

## Result row

| Field | Meaning |
|---|---|
| `model`, `mode` | Model id and run mode (`api` or `agent` — never conflated) |
| `smoke` | True for cheap PR sanity runs; excluded from badges |
| `deterministic.skill/.baseline` | Layer-1 check pass rate per arm |
| `rubric.skill/.baseline` | Mean judge rubric score per arm + judge model id |
| `win_rate` | Method (`score-compare` v0 / `pairwise-swap` v1), value, wins, comparisons, 95% Wilson CI, significance flag |
| `cost` | USD per trial per arm + skill token overhead % (skills cost context; we publish it) |
| `results_path` | Path to the committed raw run (transcripts included) |

## Badge semantics

- **Green** — win rate significantly > 50%, security pass, fresh.
- **Yellow** — stale, or delta not significant, or security warnings.
- **Red** — security fail or failing checks.
- **Orange "unverified changes"** — skill files changed after the last
  benchmark; numbers no longer describe the current content.
