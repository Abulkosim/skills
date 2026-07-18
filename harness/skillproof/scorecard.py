"""Aggregate run records from results/ into a skill's scorecard.json."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from . import HARNESS_VERSION
from .skillfile import content_hash, parse_frontmatter
from .stats import significant_above_half, wilson_interval

STALE_AFTER_DAYS = 90


def _arm_rates(trials: list[dict], arm: str) -> tuple[float | None, float | None, float]:
    """(deterministic pass rate, mean rubric score, mean cost) for one arm."""
    arm_trials = [t for t in trials if t["arm"] == arm]
    if not arm_trials:
        return None, None, 0.0
    total_checks = sum(len(t["checks"]) for t in arm_trials)
    passed = sum(sum(1 for c in t["checks"] if c["passed"]) for t in arm_trials)
    det = passed / total_checks if total_checks else None
    scores = [t["rubric_score"] for t in arm_trials if t.get("rubric_score") is not None]
    rub = sum(scores) / len(scores) if scores else None
    cost = sum(t["usage"].get("cost_usd", 0) for t in arm_trials) / len(arm_trials)
    return det, rub, cost


def _pseudo_pairwise(trials: list[dict]) -> tuple[int, int]:
    """v0 win metric: pair trial i of each task across arms, compare rubric scores
    (fallback: deterministic pass counts). Ties are dropped. Pairwise judging with
    position swap replaces this in v1; the scorecard labels the method used."""
    wins = n = 0
    by_key = {}
    for t in trials:
        by_key.setdefault((t["task_id"], t["trial"]), {})[t["arm"]] = t
    for pair in by_key.values():
        if "skill" not in pair or "baseline" not in pair:
            continue
        s, b = pair["skill"], pair["baseline"]
        if s.get("rubric_score") is not None and b.get("rubric_score") is not None:
            sv, bv = s["rubric_score"], b["rubric_score"]
        else:
            sv = sum(1 for c in s["checks"] if c["passed"])
            bv = sum(1 for c in b["checks"] if c["passed"])
        if sv == bv:
            continue
        n += 1
        wins += int(sv > bv)
    return wins, n


def build_result_row(run: dict, run_dir: Path, repo_root: Path) -> dict:
    trials = run["trials"]
    det_s, rub_s, cost_s = _arm_rates(trials, "skill")
    det_b, rub_b, cost_b = _arm_rates(trials, "baseline")
    wins, n = _pseudo_pairwise(trials)
    lo, hi = wilson_interval(wins, n)
    row = {
        "model": run["model"],
        "mode": run["mode"],
        "smoke": run.get("smoke", False),
        "run_id": run_dir.name,
        "verified_at": run_dir.name.split("_")[0],
        "n_trials": len([t for t in trials if t["arm"] == "skill"]),
        "deterministic": {"skill": det_s, "baseline": det_b},
        "rubric": {
            "skill": rub_s,
            "baseline": rub_b,
            "judge": run.get("judge_model"),
        },
        "win_rate": {
            "method": "score-compare",  # v1: pairwise-swap
            "value": round(wins / n, 3) if n else None,
            "wins": wins,
            "comparisons": n,
            "ci95": [round(lo, 3), round(hi, 3)],
            "significant": significant_above_half(wins, n),
        },
        "cost": {
            "skill_usd_per_trial": round(cost_s, 4),
            "baseline_usd_per_trial": round(cost_b, 4),
            "overhead_pct": round(100 * (cost_s - cost_b) / cost_b) if cost_b else None,
        },
        "results_path": str(run_dir.relative_to(repo_root)),
    }
    return row


def freshness(rows: list[dict], today: date) -> dict:
    if not rows:
        return {"status": "unverified", "stale_after_days": STALE_AFTER_DAYS}
    newest = max(r["verified_at"] for r in rows)
    y, m, d = (int(x) for x in newest.split("-"))
    age = (today - date(y, m, d)).days
    return {
        "status": "fresh" if age <= STALE_AFTER_DAYS else "stale",
        "newest_verified_at": newest,
        "stale_after_days": STALE_AFTER_DAYS,
    }


def generate_scorecard(
    skill_path: Path, repo_root: Path, security: dict, today: date | None = None
) -> dict:
    """Build scorecard.json from all committed runs for this skill."""
    today = today or date.today()
    fm, _ = parse_frontmatter(skill_path / "SKILL.md")
    name = fm.get("name", skill_path.name)
    results_root = repo_root / "results" / name
    rows = []
    if results_root.is_dir():
        for run_dir in sorted(results_root.iterdir()):
            run_file = run_dir / "run.json"
            if not run_file.exists():
                continue
            run = json.loads(run_file.read_text(encoding="utf-8"))
            rows.append(build_result_row(run, run_dir, repo_root))
    card = {
        "schema": 1,
        "skill": name,
        "skill_version": str(fm.get("metadata", {}).get("version", fm.get("version", "0.0.0"))),
        "skill_content_hash": content_hash(skill_path),
        "harness_version": HARNESS_VERSION,
        "generated_at": today.isoformat(),
        "security": security,
        "results": rows,
        "freshness": freshness(rows, today),
    }
    return card
