# Methodology - how "proof-carrying" actually works

Every number on a badge in this repository is regenerable from files committed
here. This document explains exactly what we measure, how, and - just as
importantly - what the numbers do *not* claim.

## The claim

A skill in this catalog ships only if it **measurably beats a no-skill baseline**
on the same tasks, same model, same prompts. Skills that don't beat baseline
don't ship. That is the entire brand.

## Evidence layers

### 1. Deterministic checks (free, objective)

Structure assertions over the model's output: required sections, a fenced JSON
block validated against a schema, fixture-grounded must-mention /
must-not-mention strings, placeholder bans (`TODO`, `[insert`), word bounds.
These are anchored to ground truth enumerated in the eval fixtures, so they
cannot be gamed by fluent-sounding prose.

### 2. LLM-as-judge (rubric quality signal)

- **Binary criteria, not holistic scores.** Rubrics are versioned files of 4–7
  yes/partial/no questions ("Does the PRD state a measurable success metric?").
  Binary criteria are far more stable across judge sampling than 1–10 scores.
- **Pinned judge model** (recorded in every result row), temperature 0,
  **3 independent votes, majority per criterion**.
- **Required evidence quotes.** The judge must quote the passage justifying
  each grade; hallucinated grades don't survive spot-checks.
- Results are **never compared across judge versions**. A judge swap starts a
  new scorecard epoch.

### 3. A/B protocol (the delta)

Same task list, two arms:

- **baseline** - the model with a plain assistant system prompt
- **skill** - identical, plus the SKILL.md content

N trials per task per arm (default 3–5; temperature 1 - variance is the point).
We pair trial *i* against trial *i* per task and report the **win rate** with a
**95% Wilson interval**. "Significant" means the interval excludes 50%. With
small N, the interval is the honesty - we publish it, not just the point value.

v0 win method is `score-compare` (rubric score of skill trial vs baseline
trial; deterministic pass counts as fallback). v1 upgrades to
`pairwise-swap`: a judge compares the two outputs directly, judged twice with
positions swapped, inconsistent pairs discarded. The method used is recorded in
every scorecard row.

### 4. Trigger accuracy (v1)

`should_trigger` / `should_not_trigger` probes - including hard negatives drawn
from *sibling skills* - run in a realistic multi-skill agent environment.
Published as precision/recall. A skill that fires on the wrong tasks is a
defect even if its output is good.

## Run modes

- **`api`** - SKILL.md injected into the system prompt of a single API call.
  Cheap; used for v0 benchmarks and PR smoke tests.
- **`agent`** (v1) - headless agent CLI in a temp workspace with the skill
  installed. The honest end-to-end test, including whether the skill triggers.

The mode is recorded in every result row and displayed on every badge table.
An `api` result never masquerades as an `agent` result.

## Reproducibility

- Raw transcripts of every benchmark trial are committed (gzipped) under
  `results/<skill>/<run-id>/`.
- `scorecard.json` records the skill content hash, skill version, harness
  version, judge model, and run id. If the skill's files change, CI flags the
  scorecard as stale until the benchmark is re-run.
- Anyone can re-run `skillproof score && skillproof render` and get the same
  published numbers from the committed runs.

## Freshness

Results carry a `verified_at` date and go **stale after 90 days** or when the
pinned model snapshot is deprecated. Stale results turn badges yellow but are
never deleted - old proof stays visible with its date.

## Known limitations (read this)

- **Author-written evals.** The skill author writes the eval. Mitigations:
  deterministic checks anchor to fixture ground truth; the baseline arm uses
  *identical* prompts (inflating the eval inflates baseline too); hard negatives
  come from other skills; raw transcripts are public. It is still not
  third-party evaluation.
- **Small N.** 15–30 comparisons per row. That's why we publish intervals.
- **Judge bias.** An LLM judge shares failure modes with the LLM under test.
  Binary criteria + evidence quotes reduce but don't eliminate this.
- **api-mode ≠ real usage.** Until a row says `agent`, it measures the skill's
  content, not its triggering or multi-turn behavior.
