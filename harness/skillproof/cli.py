"""skillproof CLI: validate | scan | run | score | render | verify."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from datetime import date
from pathlib import Path

import jsonschema
import yaml

from . import HARNESS_VERSION
from .paths import find_repo_root, list_skills, skill_dir
from .render import render_catalog, render_skill_readme
from .scan import scan_skill, scan_status
from .scorecard import generate_scorecard
from .skillfile import content_hash, parse_frontmatter


def _selected(root: Path, name: str | None) -> list[Path]:
    return [skill_dir(root, name)] if name else list_skills(root)


def _schema(root: Path, fname: str) -> dict:
    return json.loads((root / "schemas" / fname).read_text(encoding="utf-8"))


def cmd_validate(args) -> int:
    root = find_repo_root()
    fm_schema = _schema(root, "skill-frontmatter.schema.json")
    eval_schema = _schema(root, "eval.schema.json")
    card_schema = _schema(root, "scorecard.schema.json")
    failures = 0
    for sp in _selected(root, args.skill):
        problems = []
        try:
            fm, _ = parse_frontmatter(sp / "SKILL.md")
            jsonschema.validate(fm, fm_schema)
            if fm.get("name") != sp.name:
                problems.append(f"frontmatter name '{fm.get('name')}' != folder '{sp.name}'")
        except Exception as e:
            problems.append(f"SKILL.md: {e}")
        eval_file = sp / "eval" / "eval.yaml"
        if eval_file.exists():
            try:
                cfg = yaml.safe_load(eval_file.read_text(encoding="utf-8"))
                jsonschema.validate(cfg, eval_schema)
                for task in cfg["tasks"]:
                    for fx in task.get("fixtures", []):
                        if not (sp / "eval" / fx).exists():
                            problems.append(f"missing fixture {fx}")
                    if task.get("rubric") and not (sp / "eval" / task["rubric"]).exists():
                        problems.append(f"missing rubric {task['rubric']}")
            except Exception as e:
                problems.append(f"eval.yaml: {e}")
        else:
            problems.append("missing eval/eval.yaml")
        card_file = sp / "scorecard.json"
        if card_file.exists():
            try:
                jsonschema.validate(json.loads(card_file.read_text(encoding="utf-8")), card_schema)
            except Exception as e:
                problems.append(f"scorecard.json: {e}")
        if not (sp / "CHANGELOG.md").exists():
            problems.append("missing CHANGELOG.md")
        if not (sp / "README.md").exists():
            problems.append("missing README.md")
        if problems:
            failures += 1
            print(f"✗ {sp.name}")
            for p in problems:
                print(f"    {p}")
        else:
            print(f"✓ {sp.name}")
    return 1 if failures else 0


def cmd_scan(args) -> int:
    root = find_repo_root()
    rules_dir = root / "security" / "rules"
    exit_code = 0
    for sp in _selected(root, args.skill):
        findings = scan_skill(sp, rules_dir)
        status = scan_status(findings)
        icon = {"pass": "✓", "warn": "⚠", "fail": "✗"}[status]
        print(f"{icon} {sp.name}: {status} ({len(findings)} findings)")
        for f in findings:
            print(f"    [{f.severity}] {f.file}:{f.line} {f.rule_id} — {f.detail}")
        if status == "fail":
            exit_code = 1
        if args.json:
            out = sp / "eval" / ".scan.json"
            out.write_text(
                json.dumps({"status": status, "findings": [asdict(f) for f in findings]}, indent=2),
                encoding="utf-8",
            )
    return exit_code


def cmd_run(args) -> int:
    from .runner import run_benchmark, save_run  # lazy: needs anthropic

    root = find_repo_root()
    sp = skill_dir(root, args.skill)
    run = run_benchmark(
        sp,
        model=args.model,
        judge_model=args.judge_model,
        trials_override=args.trials,
        max_usd=args.max_usd,
        smoke=args.smoke,
    )
    tag = "smoke" if args.smoke else "bench"
    run_id = f"{date.today().isoformat()}_{args.model}_{tag}_h{HARNESS_VERSION}"
    out = save_run(run, root / "results", run_id)
    print(f"saved {out} (spent ${run['spent_usd']:.2f})")
    return 0


def cmd_score(args) -> int:
    root = find_repo_root()
    rules_dir = root / "security" / "rules"
    for sp in _selected(root, args.skill):
        findings = scan_skill(sp, rules_dir)
        security = {
            "status": scan_status(findings),
            "scanner_version": HARNESS_VERSION,
            "findings": len(findings),
        }
        card = generate_scorecard(sp, root, security)
        (sp / "scorecard.json").write_text(json.dumps(card, indent=2) + "\n", encoding="utf-8")
        print(f"✓ {sp.name}: scorecard.json ({len(card['results'])} result rows, "
              f"security {security['status']}, {card['freshness']['status']})")
    return 0


def cmd_render(args) -> int:
    root = find_repo_root()
    changed = []
    for sp in _selected(root, args.skill):
        if render_skill_readme(sp):
            changed.append(f"skills/{sp.name}/README.md")
    if render_catalog(root, list_skills(root)):
        changed.append("README.md")
    print("updated: " + (", ".join(changed) if changed else "nothing (already current)"))
    return 0


def cmd_verify(args) -> int:
    """Consistency gate: scorecard hash must match current skill content."""
    root = find_repo_root()
    failures = 0
    for sp in _selected(root, args.skill):
        card_file = sp / "scorecard.json"
        if not card_file.exists():
            print(f"⚠ {sp.name}: no scorecard.json yet")
            continue
        card = json.loads(card_file.read_text(encoding="utf-8"))
        current = content_hash(sp)
        fm, _ = parse_frontmatter(sp / "SKILL.md")
        version = str(fm.get("metadata", {}).get("version", "0.0.0"))
        if card["skill_content_hash"] != current:
            print(f"✗ {sp.name}: skill content changed since scorecard was generated "
                  f"— re-run `skillproof score {sp.name}` (and bump the version)")
            failures += 1
        elif card["skill_version"] != version:
            print(f"✗ {sp.name}: scorecard version {card['skill_version']} != SKILL.md {version}")
            failures += 1
        else:
            print(f"✓ {sp.name}: scorecard consistent (v{version})")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="skillproof", description="Proof-carrying skills harness")
    p.add_argument("--version", action="version", version=HARNESS_VERSION)
    sub = p.add_subparsers(dest="cmd", required=True)

    for name, fn, needs_skill in [
        ("validate", cmd_validate, False),
        ("scan", cmd_scan, False),
        ("score", cmd_score, False),
        ("render", cmd_render, False),
        ("verify", cmd_verify, False),
    ]:
        sp = sub.add_parser(name)
        sp.add_argument("skill", nargs="?", help="skill name (default: all)")
        if name == "scan":
            sp.add_argument("--json", action="store_true", help="write eval/.scan.json")
        sp.set_defaults(fn=fn)

    rp = sub.add_parser("run", help="run the A/B benchmark (needs ANTHROPIC_API_KEY)")
    rp.add_argument("skill")
    rp.add_argument("--model", default="claude-sonnet-4-5")
    rp.add_argument("--judge-model", default="claude-haiku-4-5")
    rp.add_argument("--trials", type=int, default=None, help="override trials per task")
    rp.add_argument("--max-usd", type=float, default=10.0)
    rp.add_argument("--smoke", action="store_true", help="1 task x 1 trial, no judge")
    rp.set_defaults(fn=cmd_run)

    args = p.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
