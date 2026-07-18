"""Render scorecard.json into skill READMEs and the root catalog table.

Injects between <!-- scorecard:start --> and <!-- scorecard:end --> markers.
Badges are shields.io static-badge URLs computed from the JSON — every number
is regenerable from committed files.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from .skillfile import content_hash, parse_frontmatter

MARKER_RE = re.compile(r"<!-- scorecard:start -->.*?<!-- scorecard:end -->", re.DOTALL)
CATALOG_RE = re.compile(r"<!-- catalog:start -->.*?<!-- catalog:end -->", re.DOTALL)


def _badge(label: str, message: str, color: str) -> str:
    def esc(s: str) -> str:
        return s.replace("-", "--").replace("_", "__").replace(" ", "%20")
    return f"![{label}](https://img.shields.io/badge/{esc(label)}-{esc(message)}-{color})"


def _pct(x: float | None) -> str:
    return f"{round(100 * x)}%" if x is not None else "–"


def _verified_color(card: dict) -> str:
    if card["security"].get("status") == "fail":
        return "red"
    if card["freshness"]["status"] != "fresh":
        return "yellow"
    return "brightgreen"


def scorecard_block(card: dict, skill_path: Path) -> str:
    lines = ["<!-- scorecard:start -->"]
    unverified = card["skill_content_hash"] != content_hash(skill_path)
    full_rows = [r for r in card["results"] if not r.get("smoke")]
    if unverified:
        lines.append(_badge("status", "unverified changes", "orange"))
    elif not full_rows:
        lines.append(_badge("status", "not yet benchmarked", "lightgrey"))
    else:
        best = full_rows[-1]
        wr = best["win_rate"]
        badges = [
            _badge("evals", _pct(best["deterministic"]["skill"]), "blue"),
            _badge(
                "win rate vs baseline",
                _pct(wr["value"]) + ("" if wr["significant"] else " (ns)"),
                "brightgreen" if wr["significant"] else "yellow",
            ),
            _badge("security", card["security"]["status"],
                   {"pass": "brightgreen", "warn": "yellow", "fail": "red"}[card["security"]["status"]]),
            _badge("verified", best["verified_at"], _verified_color(card)),
            _badge("mode", best["mode"], "lightgrey"),
        ]
        lines.append(" ".join(badges))
        lines.append("")
        lines.append("| Model | Mode | Checks (skill/base) | Rubric (skill/base) | Win rate [95% CI] | Cost overhead | Verified |")
        lines.append("|---|---|---|---|---|---|---|")
        for r in full_rows:
            wr = r["win_rate"]
            ci = f"[{_pct(wr['ci95'][0])}, {_pct(wr['ci95'][1])}]" if wr["value"] is not None else "–"
            lines.append(
                f"| {r['model']} | {r['mode']} "
                f"| {_pct(r['deterministic']['skill'])} / {_pct(r['deterministic']['baseline'])} "
                f"| {_pct(r['rubric']['skill'])} / {_pct(r['rubric']['baseline'])} "
                f"| {_pct(wr['value'])} {ci} "
                f"| {r['cost']['overhead_pct']}% | {r['verified_at']} |"
            )
        lines.append("")
        lines.append(
            f"Raw transcripts: [`{full_rows[-1]['results_path']}`](../../{full_rows[-1]['results_path']}) · "
            f"skill v{card['skill_version']} · harness v{card['harness_version']}"
        )
    lines.append("<!-- scorecard:end -->")
    return "\n".join(lines)


def render_skill_readme(skill_path: Path) -> bool:
    """Inject the scorecard block into the skill README. Returns True if changed."""
    card_file = skill_path / "scorecard.json"
    readme = skill_path / "README.md"
    if not card_file.exists() or not readme.exists():
        return False
    card = json.loads(card_file.read_text(encoding="utf-8"))
    block = scorecard_block(card, skill_path)
    old = readme.read_text(encoding="utf-8")
    if not MARKER_RE.search(old):
        return False
    new = MARKER_RE.sub(lambda _: block, old)
    if new != old:
        readme.write_text(new, encoding="utf-8")
        return True
    return False


def render_catalog(repo_root: Path, skill_paths: list[Path]) -> bool:
    """Regenerate the catalog table in the root README. Returns True if changed."""
    rows = []
    for sp in skill_paths:
        fm, _ = parse_frontmatter(sp / "SKILL.md")
        name = fm.get("name", sp.name)
        desc = str(fm.get("description", "")).split(". ")[0]
        if len(desc) > 110:
            desc = desc[:110].rsplit(" ", 1)[0] + "…"
        card_file = sp / "scorecard.json"
        status = win = verified = "–"
        if card_file.exists():
            card = json.loads(card_file.read_text(encoding="utf-8"))
            sec = card["security"]["status"]
            fresh = card["freshness"]["status"]
            full = [r for r in card["results"] if not r.get("smoke")]
            if full:
                wr = full[-1]["win_rate"]
                win = _pct(wr["value"]) + ("" if wr["significant"] else " (ns)")
                verified = full[-1]["verified_at"]
            status = {"pass": "✅", "warn": "⚠️", "fail": "❌"}[sec]
            if fresh == "stale":
                status += " 🕓"
        rows.append(f"| [{name}](skills/{sp.name}/) | {desc} | {win} | {status} | {verified} |")
    block = "\n".join(
        [
            "<!-- catalog:start -->",
            "| Skill | What it does | Win rate vs baseline | Security | Verified |",
            "|---|---|---|---|---|",
            *rows,
            "<!-- catalog:end -->",
        ]
    )
    readme = repo_root / "README.md"
    old = readme.read_text(encoding="utf-8")
    if not CATALOG_RE.search(old):
        return False
    new = CATALOG_RE.sub(lambda _: block, old)
    if new != old:
        readme.write_text(new, encoding="utf-8")
        return True
    return False
