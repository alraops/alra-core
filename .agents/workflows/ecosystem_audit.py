#!/usr/bin/env python3
"""Ecosystem Audit Workflow for `/Users/Main/projects/Advanced Vibe Coding/`.

Designed to run standalone (`python3 ecosystem_audit.py`) or as a `run_workflow`
script inside Antigravity. Inspects non-archived project folders concurrently
for Git cleanliness, README_AI_HANDOFF.md presence, `.agents/` setup, and
non-secret RunPod spend tracking (`~/.eve/runpod_media.json`).
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from typing import Any

ECOSYSTEM_ROOT = Path("/Users/Main/projects/Advanced Vibe Coding")
SKIP_NAMES = frozenset({"_archive", "GitHub", "crew-projects", "Trickster.com.co"})


def _inspect_project(folder: Path) -> dict[str, Any]:
    name = folder.name
    has_git = (folder / ".git").exists()
    dirty_count = 0
    branch = ""
    head = ""
    if has_git:
        st = subprocess.run(
            ["git", "-C", str(folder), "status", "--porcelain"],
            capture_output=True, text=True, check=False, timeout=5,
        )
        dirty_lines = [ln for ln in st.stdout.splitlines() if ln.strip()]
        dirty_count = len(dirty_lines)
        lg = subprocess.run(
            ["git", "-C", str(folder), "log", "-n", "1", "--format=%h %s"],
            capture_output=True, text=True, check=False, timeout=5,
        )
        head = lg.stdout.strip()
        br = subprocess.run(
            ["git", "-C", str(folder), "branch", "--show-current"],
            capture_output=True, text=True, check=False, timeout=5,
        )
        branch = br.stdout.strip()

    return {
        "name": name,
        "has_git": has_git,
        "branch": branch,
        "head": head[:80],
        "dirty_files": dirty_count,
        "has_handoff": (folder / "README_AI_HANDOFF.md").is_file(),
        "has_agents_dir": (folder / ".agents").is_dir(),
        "has_hooks": (folder / ".agents" / "hooks.json").is_file(),
    }


def _read_runpod_budget() -> dict[str, Any]:
    fp = Path.home() / ".eve" / "runpod_media.json"
    if not fp.is_file():
        return {"present": False}
    try:
        data = json.loads(fp.read_text(encoding="utf-8"))
        return {
            "present": True,
            "spent_usd": float(data.get("spent_usd") or 0.0),
            "cap_usd": float(data.get("max_budget_usd") or data.get("budget_cap_usd") or 15.0),
        }
    except Exception as exc:
        return {"present": True, "error": str(exc)}


def run_audit(root: Path = ECOSYSTEM_ROOT) -> dict[str, Any]:
    folders = sorted(
        p for p in root.iterdir()
        if p.is_dir() and not p.is_symlink() and not p.name.startswith(".") and p.name not in SKIP_NAMES
    )
    with ThreadPoolExecutor(max_workers=6) as pool:
        projects = list(pool.map(_inspect_project, folders))

    dirty_projects = [p["name"] for p in projects if p["dirty_files"] > 0]
    missing_handoff = [p["name"] for p in projects if not p["has_handoff"]]
    return {
        "root": str(root),
        "project_count": len(projects),
        "dirty_projects": dirty_projects,
        "missing_handoff": missing_handoff,
        "agents_configured": [p["name"] for p in projects if p["has_agents_dir"]],
        "hooks_configured": [p["name"] for p in projects if p["has_hooks"]],
        "runpod_budget": _read_runpod_budget(),
        "projects": projects,
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))
