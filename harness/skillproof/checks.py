"""Layer-1 deterministic checks over model output text.

Each check type takes the output text and its config dict from eval.yaml and
returns a CheckResult. Checks assert structure and fixture-grounded facts, not
subjective quality — that's the judge's job.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema


@dataclass
class CheckResult:
    check_type: str
    passed: bool
    detail: str = ""


HEADING_RE = re.compile(r"^#{1,4}\s+(.*)$", re.MULTILINE)
JSON_BLOCK_RE = re.compile(r"```json\s*\n(.*?)```", re.DOTALL)


def _headings(text: str) -> list[str]:
    return [m.strip() for m in HEADING_RE.findall(text)]


def check_sections_present(text: str, cfg: dict, base: Path) -> CheckResult:
    found = [h.lower() for h in _headings(text)]
    missing = [
        want for want in cfg["headings"]
        if not any(want.lower() in h for h in found)
    ]
    return CheckResult(
        "sections_present",
        not missing,
        f"missing headings: {missing}" if missing else f"all {len(cfg['headings'])} present",
    )


def check_json_block(text: str, cfg: dict, base: Path) -> CheckResult:
    m = JSON_BLOCK_RE.findall(text)
    if not m:
        return CheckResult("json_block", False, "no fenced ```json block found")
    try:
        data = json.loads(m[-1])
    except json.JSONDecodeError as e:
        return CheckResult("json_block", False, f"invalid JSON: {e}")
    if "schema" in cfg:
        schema = json.loads((base / cfg["schema"]).read_text(encoding="utf-8"))
        try:
            jsonschema.validate(data, schema)
        except jsonschema.ValidationError as e:
            return CheckResult("json_block", False, f"schema violation: {e.message}")
    return CheckResult("json_block", True, "valid JSON block")


def check_must_mention(text: str, cfg: dict, base: Path) -> CheckResult:
    low = text.lower()
    missing = [s for s in cfg["strings"] if s.lower() not in low]
    return CheckResult(
        "must_mention",
        not missing,
        f"missing: {missing}" if missing else "all mentioned",
    )


def check_must_mention_any(text: str, cfg: dict, base: Path) -> CheckResult:
    low = text.lower()
    hit = [s for s in cfg["strings"] if s.lower() in low]
    return CheckResult(
        "must_mention_any",
        bool(hit),
        f"matched: {hit}" if hit else f"none of {cfg['strings']} found",
    )


def check_must_not_contain(text: str, cfg: dict, base: Path) -> CheckResult:
    hits = [p for p in cfg["patterns"] if re.search(p, text, re.IGNORECASE)]
    return CheckResult(
        "must_not_contain",
        not hits,
        f"forbidden patterns found: {hits}" if hits else "clean",
    )


def check_word_count(text: str, cfg: dict, base: Path) -> CheckResult:
    n = len(text.split())
    lo, hi = cfg.get("min", 0), cfg.get("max", 10**9)
    return CheckResult("word_count", lo <= n <= hi, f"{n} words (bounds {lo}-{hi})")


def check_heading_count(text: str, cfg: dict, base: Path) -> CheckResult:
    n = len(_headings(text))
    lo, hi = cfg.get("min", 0), cfg.get("max", 10**9)
    return CheckResult("heading_count", lo <= n <= hi, f"{n} headings (bounds {lo}-{hi})")


CHECKS = {
    "sections_present": check_sections_present,
    "json_block": check_json_block,
    "must_mention": check_must_mention,
    "must_mention_any": check_must_mention_any,
    "must_not_contain": check_must_not_contain,
    "word_count": check_word_count,
    "heading_count": check_heading_count,
}


def run_checks(text: str, checks_cfg: list[dict], base: Path) -> list[CheckResult]:
    """Run all configured checks. `base` is the skill's eval/ dir (for schema paths)."""
    results = []
    for cfg in checks_cfg:
        fn = CHECKS.get(cfg["type"])
        if fn is None:
            results.append(CheckResult(cfg["type"], False, "unknown check type"))
            continue
        results.append(fn(text, cfg, base))
    return results
