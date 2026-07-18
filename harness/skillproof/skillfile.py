"""Parse SKILL.md frontmatter and compute skill content hashes."""
from __future__ import annotations

import hashlib
from pathlib import Path

import yaml

# Files that count as "the skill" for hashing purposes: everything a consuming
# tool would copy, excluding proof machinery (eval/, scorecard, README, CHANGELOG).
PROOF_FILES = {"README.md", "CHANGELOG.md", "scorecard.json"}
PROOF_DIRS = {"eval"}


class SkillParseError(ValueError):
    pass


def parse_frontmatter(skill_md: Path) -> tuple[dict, str]:
    """Return (frontmatter dict, body) of a SKILL.md file."""
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise SkillParseError(f"{skill_md}: missing YAML frontmatter (must start with ---)")
    try:
        _, fm_text, body = text.split("---", 2)
    except ValueError as e:
        raise SkillParseError(f"{skill_md}: malformed frontmatter delimiters") from e
    fm = yaml.safe_load(fm_text)
    if not isinstance(fm, dict):
        raise SkillParseError(f"{skill_md}: frontmatter is not a mapping")
    return fm, body


def skill_content_files(skill_path: Path) -> list[Path]:
    """The files that make up the portable skill (deterministic order)."""
    files = []
    for p in sorted(skill_path.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(skill_path)
        if rel.parts[0] in PROOF_DIRS or rel.name in PROOF_FILES:
            continue
        files.append(p)
    return files


def content_hash(skill_path: Path) -> str:
    """sha256 over the portable skill files (paths + contents)."""
    h = hashlib.sha256()
    for p in skill_content_files(skill_path):
        h.update(str(p.relative_to(skill_path)).encode())
        h.update(b"\x00")
        h.update(p.read_bytes())
        h.update(b"\x00")
    return f"sha256:{h.hexdigest()}"
