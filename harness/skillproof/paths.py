"""Repo path resolution shared by all commands."""
from __future__ import annotations

from pathlib import Path


def find_repo_root(start: Path | None = None) -> Path:
    """Walk up from `start` (default: cwd) to the directory containing skills/ and schemas/."""
    cur = (start or Path.cwd()).resolve()
    for candidate in [cur, *cur.parents]:
        if (candidate / "skills").is_dir() and (candidate / "schemas").is_dir():
            return candidate
    raise FileNotFoundError(
        "Not inside the skills repo: no ancestor directory contains both skills/ and schemas/"
    )


def skill_dir(root: Path, name: str) -> Path:
    d = root / "skills" / name
    if not d.is_dir():
        raise FileNotFoundError(f"No such skill: {name} ({d})")
    return d


def list_skills(root: Path) -> list[Path]:
    return sorted(
        p for p in (root / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").exists()
    )
