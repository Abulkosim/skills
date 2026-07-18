import json
from pathlib import Path

from skillproof.checks import run_checks

DOC = """# Problem
Users juggle two-household schedules and lose track offline.

## Goals
- Reduce missed handoffs

## Success Metrics
- 30% fewer missed events

```json
{"success_metrics": ["30% fewer missed events"], "risks": ["adoption"]}
```
"""


def test_sections_present_pass():
    r = run_checks(DOC, [{"type": "sections_present", "headings": ["Problem", "Goals"]}], Path("."))
    assert r[0].passed


def test_sections_present_fail():
    r = run_checks(DOC, [{"type": "sections_present", "headings": ["Rollout Plan"]}], Path("."))
    assert not r[0].passed
    assert "Rollout Plan" in r[0].detail


def test_json_block_with_schema(tmp_path):
    schema = {"type": "object", "required": ["success_metrics", "risks"]}
    (tmp_path / "meta.schema.json").write_text(json.dumps(schema))
    r = run_checks(DOC, [{"type": "json_block", "schema": "meta.schema.json"}], tmp_path)
    assert r[0].passed


def test_json_block_schema_violation(tmp_path):
    schema = {"type": "object", "required": ["out_of_scope"]}
    (tmp_path / "meta.schema.json").write_text(json.dumps(schema))
    r = run_checks(DOC, [{"type": "json_block", "schema": "meta.schema.json"}], tmp_path)
    assert not r[0].passed


def test_json_block_missing():
    r = run_checks("no json here", [{"type": "json_block"}], Path("."))
    assert not r[0].passed


def test_must_mention_case_insensitive():
    r = run_checks(DOC, [{"type": "must_mention", "strings": ["OFFLINE", "two-household"]}], Path("."))
    assert r[0].passed


def test_must_not_contain_regex():
    r = run_checks("still a TODO here", [{"type": "must_not_contain", "patterns": ["TODO", "\\[insert"]}], Path("."))
    assert not r[0].passed


def test_word_count_bounds():
    r = run_checks("one two three", [{"type": "word_count", "min": 2, "max": 5}], Path("."))
    assert r[0].passed
    r = run_checks("one two three", [{"type": "word_count", "min": 10}], Path("."))
    assert not r[0].passed


def test_unknown_check_type_fails_closed():
    r = run_checks(DOC, [{"type": "nonexistent"}], Path("."))
    assert not r[0].passed
