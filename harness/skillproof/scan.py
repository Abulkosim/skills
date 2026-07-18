"""Static security scanner for skill folders.

Rules live in security/rules/*.yaml:
    - id: hijack-ignore-previous
      severity: high            # high blocks, medium warns
      description: ...
      pattern: "ignore (all )?previous instructions"   # regex, case-insensitive
      files: "**/*"              # glob relative to skill dir (optional, default all)

Plus built-in non-regex checks: invisible Unicode, oversized base64 blobs,
high-entropy strings in scripts.
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass
from pathlib import Path

import yaml

INVISIBLE_CHARS = re.compile(
    "[​‌‍‎‏⁠⁡⁢⁣⁤"
    "‪‫‬‭‮﻿"
    "\U000e0000-\U000e007f]"
)
BASE64_BLOB = re.compile(r"[A-Za-z0-9+/]{200,}={0,2}")

TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".sh", ".js", ".ts", ".csv"}


@dataclass
class Finding:
    rule_id: str
    severity: str  # high | medium
    file: str
    line: int
    detail: str


def load_rules(rules_dir: Path) -> list[dict]:
    rules = []
    for p in sorted(rules_dir.glob("*.yaml")):
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
        rules.extend(data.get("rules", data) if isinstance(data, dict) else data)
    for r in rules:
        r["_re"] = re.compile(r["pattern"], re.IGNORECASE)
    return rules


def _entropy(s: str) -> float:
    if not s:
        return 0.0
    freq = {c: s.count(c) for c in set(s)}
    return -sum((n / len(s)) * math.log2(n / len(s)) for n in freq.values())


def _scan_text(rel: str, text: str, rules: list[dict], is_script: bool) -> list[Finding]:
    findings = []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        for r in rules:
            if r["_re"].search(line):
                findings.append(
                    Finding(r["id"], r.get("severity", "medium"), rel, i, r["description"])
                )
        if INVISIBLE_CHARS.search(line):
            findings.append(
                Finding("invisible-unicode", "high", rel, i,
                        "invisible/bidi Unicode characters (possible hidden instructions)")
            )
        m = BASE64_BLOB.search(line)
        if m:
            findings.append(
                Finding("base64-blob", "medium", rel, i,
                        f"large base64-like blob ({len(m.group(0))} chars)")
            )
        if is_script and len(line) > 120:
            for token in re.findall(r"\S{80,}", line):
                if _entropy(token) > 5.0:
                    findings.append(
                        Finding("high-entropy-string", "medium", rel, i,
                                "high-entropy string in script (possible obfuscation)")
                    )
                    break
    return findings


def scan_skill(skill_path: Path, rules_dir: Path) -> list[Finding]:
    rules = load_rules(rules_dir)
    findings: list[Finding] = []
    for p in sorted(skill_path.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = str(p.relative_to(skill_path))
        is_script = rel.startswith("scripts/") or p.suffix in {".py", ".sh", ".js", ".ts"}
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(Finding("non-utf8-file", "medium", rel, 0, "file is not valid UTF-8"))
            continue
        findings.extend(_scan_text(rel, text, rules, is_script))
    return findings


def scan_status(findings: list[Finding]) -> str:
    if any(f.severity == "high" for f in findings):
        return "fail"
    if findings:
        return "warn"
    return "pass"
