"""LLM-as-judge: binary rubric criteria, pinned judge model, N votes, majority.

Rubric files are markdown listing criteria as lines of the form:
    - id: states_success_metric
      question: Does the document state at least one measurable success metric?
(embedded as a fenced yaml block, see docs/authoring.md)

Judge output is strict JSON per criterion with a required evidence quote,
which suppresses hallucinated grades and makes results spot-checkable.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import yaml

from .llm import LLMClient

YAML_BLOCK_RE = re.compile(r"```yaml\s*\n(.*?)```", re.DOTALL)
JSON_RE = re.compile(r"\{.*\}", re.DOTALL)

JUDGE_SYSTEM = (
    "You are a strict, consistent evaluator. You grade documents against binary "
    "rubric criteria. For each criterion answer exactly yes, partial, or no, and "
    "quote the specific passage that justifies your answer (or write \"absent\" "
    "for a no). Respond with JSON only - no prose outside the JSON object."
)

JUDGE_PROMPT = """Grade the document below against each rubric criterion.

<rubric>
{criteria}
</rubric>

<document>
{document}
</document>

Respond with a single JSON object mapping each criterion id to
{{"grade": "yes"|"partial"|"no", "evidence": "<short quote or 'absent'>"}}.
"""


@dataclass
class CriterionVerdict:
    criterion_id: str
    grade: str  # yes | partial | no
    votes: list[str]
    evidence: str


def load_rubric(rubric_path: Path) -> list[dict]:
    """Extract criteria from the fenced yaml block in a rubric markdown file."""
    text = rubric_path.read_text(encoding="utf-8")
    m = YAML_BLOCK_RE.search(text)
    if not m:
        raise ValueError(f"{rubric_path}: no fenced ```yaml criteria block found")
    data = yaml.safe_load(m.group(1))
    criteria = data["criteria"] if isinstance(data, dict) else data
    for c in criteria:
        if "id" not in c or "question" not in c:
            raise ValueError(f"{rubric_path}: each criterion needs id and question")
    return criteria


def _parse_judge_json(text: str) -> dict:
    m = JSON_RE.search(text)
    if not m:
        raise ValueError("judge returned no JSON object")
    return json.loads(m.group(0))


def judge_output(
    client: LLMClient,
    judge_model: str,
    rubric_path: Path,
    document: str,
    trials: int = 3,
) -> list[CriterionVerdict]:
    """Grade one document: `trials` independent judge calls at temp 0, majority vote."""
    criteria = load_rubric(rubric_path)
    criteria_text = "\n".join(f"- id: {c['id']}\n  question: {c['question']}" for c in criteria)
    prompt = JUDGE_PROMPT.format(criteria=criteria_text, document=document)

    votes_by_id: dict[str, list[str]] = {c["id"]: [] for c in criteria}
    evidence_by_id: dict[str, str] = {c["id"]: "" for c in criteria}
    for _ in range(trials):
        text, _usage = client.complete(
            judge_model, prompt, system=JUDGE_SYSTEM, max_tokens=2048, temperature=0.0
        )
        try:
            graded = _parse_judge_json(text)
        except (ValueError, json.JSONDecodeError):
            continue  # a failed parse is a lost vote, not a crash
        for cid in votes_by_id:
            entry = graded.get(cid)
            if isinstance(entry, dict) and entry.get("grade") in ("yes", "partial", "no"):
                votes_by_id[cid].append(entry["grade"])
                if entry.get("evidence"):
                    evidence_by_id[cid] = str(entry["evidence"])[:300]

    verdicts = []
    for cid, votes in votes_by_id.items():
        grade = Counter(votes).most_common(1)[0][0] if votes else "no"
        verdicts.append(CriterionVerdict(cid, grade, votes, evidence_by_id[cid]))
    return verdicts


def rubric_score(verdicts: list[CriterionVerdict]) -> float:
    """Fraction of criteria passed; partial counts half."""
    if not verdicts:
        return 0.0
    points = {"yes": 1.0, "partial": 0.5, "no": 0.0}
    return sum(points[v.grade] for v in verdicts) / len(verdicts)
