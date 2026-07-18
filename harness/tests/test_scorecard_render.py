import json
from datetime import date
from pathlib import Path

from skillproof.render import render_skill_readme
from skillproof.scorecard import build_result_row, freshness, generate_scorecard
from skillproof.skillfile import content_hash

SKILL_MD = """---
name: demo-skill
description: Demo skill for tests only.
metadata:
  version: 1.0.0
---
Body of the demo skill.
"""


def make_repo(tmp_path: Path) -> tuple[Path, Path]:
    root = tmp_path
    (root / "schemas").mkdir()
    sp = root / "skills" / "demo-skill"
    sp.mkdir(parents=True)
    (sp / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
    (sp / "README.md").write_text(
        "# demo\n\n<!-- scorecard:start -->\n<!-- scorecard:end -->\n", encoding="utf-8"
    )
    return root, sp


def make_run(trials):
    return {
        "schema": 1,
        "skill": "demo-skill",
        "model": "claude-sonnet-4-5",
        "judge_model": "claude-haiku-4-5",
        "mode": "api",
        "smoke": False,
        "trials": trials,
    }


def trial(arm, task="t1", i=0, passed=1, total=1, rubric=None, cost=0.1):
    return {
        "task_id": task,
        "arm": arm,
        "trial": i,
        "checks": [{"check_type": "x", "passed": j < passed, "detail": ""} for j in range(total)],
        "rubric_score": rubric,
        "usage": {"cost_usd": cost},
    }


def test_result_row_skill_wins(tmp_path):
    trials = []
    for i in range(5):
        trials.append(trial("skill", i=i, passed=2, total=2, rubric=0.9))
        trials.append(trial("baseline", i=i, passed=1, total=2, rubric=0.4, cost=0.05))
    run_dir = tmp_path / "results" / "demo-skill" / "2026-07-18_sonnet_bench"
    run_dir.mkdir(parents=True)
    row = build_result_row(make_run(trials), run_dir, tmp_path)
    assert row["win_rate"]["value"] == 1.0
    assert row["win_rate"]["comparisons"] == 5
    assert row["deterministic"]["skill"] == 1.0
    assert row["deterministic"]["baseline"] == 0.5
    assert row["cost"]["overhead_pct"] == 100


def test_ties_dropped(tmp_path):
    trials = [trial("skill", rubric=0.5), trial("baseline", rubric=0.5)]
    run_dir = tmp_path / "r" / "s" / "run1"
    run_dir.mkdir(parents=True)
    row = build_result_row(make_run(trials), run_dir, tmp_path)
    assert row["win_rate"]["comparisons"] == 0
    assert row["win_rate"]["value"] is None


def test_freshness_stale():
    rows = [{"verified_at": "2026-01-01"}]
    assert freshness(rows, date(2026, 7, 18))["status"] == "stale"
    assert freshness(rows, date(2026, 2, 1))["status"] == "fresh"
    assert freshness([], date(2026, 7, 18))["status"] == "unverified"


def test_generate_scorecard_and_render(tmp_path):
    root, sp = make_repo(tmp_path)
    run_dir = root / "results" / "demo-skill" / "2026-07-18_sonnet_bench"
    run_dir.mkdir(parents=True)
    trials = []
    for i in range(5):
        trials.append(trial("skill", i=i, passed=2, total=2, rubric=0.9))
        trials.append(trial("baseline", i=i, passed=1, total=2, rubric=0.4))
    (run_dir / "run.json").write_text(json.dumps(make_run(trials)), encoding="utf-8")

    card = generate_scorecard(sp, root, {"status": "pass"}, today=date(2026, 7, 18))
    assert card["skill_content_hash"] == content_hash(sp)
    assert len(card["results"]) == 1
    assert card["freshness"]["status"] == "fresh"
    (sp / "scorecard.json").write_text(json.dumps(card), encoding="utf-8")

    assert render_skill_readme(sp)
    text = (sp / "README.md").read_text(encoding="utf-8")
    assert "win rate" in text.lower()
    assert "img.shields.io" in text
    # idempotent
    assert not render_skill_readme(sp)


def test_render_marks_unverified_changes(tmp_path):
    root, sp = make_repo(tmp_path)
    card = generate_scorecard(sp, root, {"status": "pass"}, today=date(2026, 7, 18))
    (sp / "scorecard.json").write_text(json.dumps(card), encoding="utf-8")
    # mutate the skill after scoring
    (sp / "SKILL.md").write_text(SKILL_MD + "\nChanged.\n", encoding="utf-8")
    render_skill_readme(sp)
    assert "unverified%20changes" in (sp / "README.md").read_text(encoding="utf-8")
