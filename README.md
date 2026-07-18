# Proof-Carrying Skills

**AI skills that ship with evidence.** Every skill in this catalog carries a
benchmark showing it measurably beats a no-skill baseline, a security scan, a
version history, and the raw transcripts to prove it — like npm packages with
CI badges, not prompt gists.

There are hundreds of thousands of AI skills published today. Almost none are
tested. This repo takes the opposite bet: **a small catalog where nothing ships
without proof.**

## The bar

A skill is published only if:

1. Its **A/B benchmark** (same tasks, same model, with-skill vs without) shows a
   win rate **significantly above 50%** — the 95% confidence interval excludes
   a coin flip.
2. It passes a **security scan** (prompt-injection patterns, hidden Unicode,
   exfiltration, unsafe scripts).
3. Its eval suite, rubrics, fixtures, and **raw benchmark transcripts are
   committed** — every badge number is regenerable from this repo.
4. It is a **small, targeted skill**. Kitchen-sink skills measurably hurt
   agent performance; we don't publish them.

Results carry a verified date and go stale after 90 days or when the tested
model is deprecated. Stale proof turns yellow; it never silently disappears.
Full details: [docs/methodology.md](docs/methodology.md) — including the
limitations section, which we suggest reading first.

## Catalog

<!-- catalog:start -->
| Skill | What it does | Win rate vs baseline | Security | Verified |
|---|---|---|---|---|
| [adr-writer](skills/adr-writer/) | Turns a technical decision context into a rigorous Architecture Decision Record (ADR): context and forces,… | – | ✅ | – |
| [big-purchase](skills/big-purchase/) | Structured decision support for major purchases — cars, laptops, appliances, mattresses, cameras, home… | – | ✅ | – |
| [hard-email](skills/hard-email/) | Drafts difficult, high-friction emails — saying no, negotiating salary or price or deadlines, complaining… | – | ✅ | – |
| [meeting-to-decisions](skills/meeting-to-decisions/) | Turns raw meeting notes or a transcript into a crisp record of decisions made (with who decided and why),… | – | ✅ | – |
| [prd-writer](skills/prd-writer/) | Turns a product brief, one-pager, or rough feature idea into a complete PRD with problem statement, goals,… | – | ✅ | – |
<!-- catalog:end -->

## Using a skill

Skills follow the [Agent Skills open standard](https://agentskills.io) — copy a
skill's folder into any compatible tool, unchanged:

```bash
# Claude Code
cp -r skills/prd-writer ~/.claude/skills/
# Codex CLI
cp -r skills/prd-writer ~/.agents/skills/
```

The `eval/`, `README.md`, `CHANGELOG.md`, and `scorecard.json` files are proof
machinery; harmless to copy along, safe to delete.

## Verifying our claims

```bash
pip install -e "harness[dev]"
skillproof validate   # structure + schemas
skillproof scan       # security scan
skillproof verify     # scorecards match current skill content
skillproof score && skillproof render   # regenerate every published number
```

Raw benchmark transcripts live in [`results/`](results/). With an
`ANTHROPIC_API_KEY` you can re-run any benchmark yourself:
`skillproof run <skill>` (~$5–11 per skill).

## Contributing

Read [docs/authoring.md](docs/authoring.md). The short version: bring a skill
*and* its eval. If it can't beat baseline, it doesn't ship — that's not a
rejection of you, it's the product.

## License

MIT.
