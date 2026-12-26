#!/usr/bin/env python3
"""Phase 0 Preflight checker for unslop-snob.

Inspects the local environment without installing or modifying anything.
Outputs a structured JSON report and exits with:
  0 -> required dependencies are present
  1 -> one or more required dependencies are missing
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def run_version(cmd: list[str]) -> str | None:
    """Return first line of stdout/stderr for a version command, or None."""
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        output = (proc.stdout or proc.stderr).strip()
        return output.splitlines()[0] if output else None
    except (OSError, subprocess.SubprocessError):
        return None


def find_heydamir_unslop(custom_path: str | None = None) -> str | None:
    """Look for heydamir/unslop in common agent skill directories."""
    candidates: list[Path] = []
    if custom_path:
        candidates.append(Path(custom_path).expanduser())

    home = Path.home()
    cwd = Path.cwd()
    rel_paths = [
        Path(".claude/skills/unslop"),
        Path(".codex/skills/unslop"),
        Path(".agents/skills/unslop"),
        Path(".gemini/skills/unslop"),
        Path("skills/unslop"),
    ]
    for base in (cwd, home):
        for rel in rel_paths:
            candidates.append(base / rel)

    for candidate in candidates:
        if candidate.is_dir() and (candidate / "SKILL.md").is_file():
            return str(candidate.resolve())
    return None


def check_unslop_anything(npx_path: str | None) -> dict[str, Any]:
    """Check if unslop-anything is available globally or via npx cache."""
    global_bin = shutil.which("unslop-anything")
    if global_bin:
        return {"available": True, "mode": "global", "path": global_bin}

    if not npx_path:
        return {"available": False, "mode": "none", "path": None}

    return {
        "available": True,
        "mode": "npx",
        "path": npx_path,
        "note": "Will invoke via `npx -y unslop-anything` when executed.",
    }


def check_playwright() -> bool:
    """Best-effort check for Playwright in Python or Node."""
    if shutil.which("playwright"):
        return True
    try:
        import importlib.util

        return importlib.util.find_spec("playwright") is not None
    except Exception:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Run non-destructive preflight checks for unslop-snob.")
    parser.add_argument(
        "--unslop-path",
        default=None,
        help="Optional explicit path to the heydamir/unslop skill directory.",
    )
    parser.add_argument(
        "--strict-skills",
        action="store_true",
        help="Fail with exit code 1 if heydamir/unslop directory is not found.",
    )
    args = parser.parse_args()

    node_path = shutil.which("node")
    npx_path = shutil.which("npx")
    ffmpeg_path = shutil.which("ffmpeg")

    unslop_anything = check_unslop_anything(npx_path)
    heydamir_path = find_heydamir_unslop(args.unslop_path)
    playwright_ok = check_playwright()

    missing: list[dict[str, str]] = []
    if not node_path:
        missing.append(
            {
                "name": "node",
                "required": "yes",
                "hint": "Install Node.js LTS (https://nodejs.org/) so `npx` can run unslop-anything.",
            }
        )
    if not npx_path:
        missing.append(
            {
                "name": "npx",
                "required": "yes",
                "hint": "Ensure `npx` is on PATH (bundled with npm / Node.js LTS).",
            }
        )
    if not heydamir_path:
        missing.append(
            {
                "name": "heydamir/unslop",
                "required": "yes" if args.strict_skills else "recommended",
                "hint": "Install heydamir/unslop into your agent skills dir or pass --unslop-path.",
            }
        )

    required_ok = bool(node_path and npx_path and (heydamir_path or not args.strict_skills))

    report: dict[str, Any] = {
        "status": "ok" if required_ok else "missing_requirements",
        "os": {
            "system": platform.system(),
            "release": platform.release(),
            "cwd": os.getcwd(),
        },
        "runtime": {
            "python": sys.version.split()[0],
            "node": run_version([node_path, "--version"]) if node_path else None,
            "npx": run_version([npx_path, "--version"]) if npx_path else None,
        },
        "tools": {
            "unslop_anything": unslop_anything,
            "heydamir_unslop": {
                "available": bool(heydamir_path),
                "path": heydamir_path,
            },
            "ffmpeg": {"available": bool(ffmpeg_path), "path": ffmpeg_path},
            "playwright": {"available": playwright_ok},
        },
        "missing": missing,
    }

    print(json.dumps(report, indent=2))
    return 0 if required_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
