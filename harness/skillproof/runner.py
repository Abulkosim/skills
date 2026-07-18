"""API-mode benchmark runner: A/B (skill vs baseline) over the tasks in eval.yaml.

v0 runs both arms as single API calls - the skill arm injects SKILL.md into the
system prompt, the baseline arm uses a plain assistant system prompt. The run
mode is recorded in every result so it can never masquerade as agent-mode.
"""
from __future__ import annotations

import gzip
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

import yaml

from . import HARNESS_VERSION
from .checks import run_checks
from .judge import judge_output, rubric_score
from .llm import LLMClient
from .skillfile import content_hash, parse_frontmatter

BASELINE_SYSTEM = (
    "You are a capable, careful assistant. Complete the user's task to the best "
    "of your ability."
)

SKILL_SYSTEM_TEMPLATE = (
    "You are a capable, careful assistant. Complete the user's task to the best "
    "of your ability.\n\nYou have the following skill available. Apply it when "
    "it fits the task:\n\n<skill>\n{skill}\n</skill>"
)


@dataclass
class TrialRecord:
    task_id: str
    arm: str  # "skill" | "baseline"
    trial: int
    output: str
    checks: list[dict]
    rubric_score: float | None
    verdicts: list[dict]
    usage: dict


def load_eval(skill_path: Path) -> dict:
    cfg = yaml.safe_load((skill_path / "eval" / "eval.yaml").read_text(encoding="utf-8"))
    return cfg


def _task_prompt(task: dict, eval_dir: Path) -> str:
    prompt = task["prompt"]
    fixture_texts = []
    for fx in task.get("fixtures", []):
        p = eval_dir / fx
        fixture_texts.append(f'<fixture name="{fx}">\n{p.read_text(encoding="utf-8")}\n</fixture>')
    if fixture_texts:
        prompt = "\n\n".join(fixture_texts) + "\n\n" + prompt
    return prompt


def run_benchmark(
    skill_path: Path,
    model: str,
    judge_model: str,
    trials_override: int | None = None,
    max_usd: float = 10.0,
    arms: tuple[str, ...] = ("skill", "baseline"),
    smoke: bool = False,
) -> dict:
    """Run the A/B benchmark for one skill on one model. Returns the run record."""
    eval_dir = skill_path / "eval"
    cfg = load_eval(skill_path)
    fm, skill_body = parse_frontmatter(skill_path / "SKILL.md")
    skill_text = (skill_path / "SKILL.md").read_text(encoding="utf-8")

    client = LLMClient(max_usd=cfg.get("budget", {}).get("max_usd_per_run", max_usd))
    judge_trials = cfg.get("judge", {}).get("trials", 3)

    tasks = cfg["tasks"]
    if smoke:
        tasks = tasks[:1]

    records: list[TrialRecord] = []
    for task in tasks:
        n_trials = trials_override or (1 if smoke else task.get("trials", 3))
        prompt = _task_prompt(task, eval_dir)
        rubric_path = eval_dir / task["rubric"] if task.get("rubric") else None
        for arm in arms:
            system = (
                SKILL_SYSTEM_TEMPLATE.format(skill=skill_text) if arm == "skill" else BASELINE_SYSTEM
            )
            for i in range(n_trials):
                output, usage = client.complete(
                    model, prompt, system=system, max_tokens=8192, temperature=1.0
                )
                check_results = run_checks(output, task.get("checks", []), eval_dir)
                verdicts, score = [], None
                if rubric_path and not smoke:
                    vs = judge_output(client, judge_model, rubric_path, output, trials=judge_trials)
                    verdicts = [asdict(v) for v in vs]
                    score = rubric_score(vs)
                records.append(
                    TrialRecord(
                        task_id=task["id"],
                        arm=arm,
                        trial=i,
                        output=output,
                        checks=[asdict(c) for c in check_results],
                        rubric_score=score,
                        verdicts=verdicts,
                        usage=usage,
                    )
                )
                print(
                    f"  [{task['id']}/{arm}/{i}] checks "
                    f"{sum(c.passed for c in check_results)}/{len(check_results)}"
                    + (f", rubric {score:.2f}" if score is not None else "")
                )

    return {
        "schema": 1,
        "skill": fm.get("name", skill_path.name),
        "skill_version": str(fm.get("metadata", {}).get("version", fm.get("version", "0.0.0"))),
        "skill_content_hash": content_hash(skill_path),
        "harness_version": HARNESS_VERSION,
        "model": model,
        "judge_model": judge_model,
        "mode": "api",
        "smoke": smoke,
        "spent_usd": round(client.spent_usd, 4),
        "trials": [asdict(r) for r in records],
    }


def save_run(run: dict, results_root: Path, run_id: str) -> Path:
    """Persist run.json (outputs gzipped separately to keep the JSON reviewable)."""
    out_dir = results_root / run["skill"] / run_id
    out_dir.mkdir(parents=True, exist_ok=True)
    transcripts = out_dir / "transcripts"
    transcripts.mkdir(exist_ok=True)
    slim = dict(run)
    slim_trials = []
    for t in run["trials"]:
        name = f"{t['task_id']}_{t['arm']}_{t['trial']}.md.gz"
        with gzip.open(transcripts / name, "wt", encoding="utf-8") as f:
            f.write(t["output"])
        st = dict(t)
        st["output"] = f"transcripts/{name}"
        slim_trials.append(st)
    slim["trials"] = slim_trials
    (out_dir / "run.json").write_text(json.dumps(slim, indent=2), encoding="utf-8")
    return out_dir
