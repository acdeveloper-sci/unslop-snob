#!/usr/bin/env python3
"""Phase 1 & Phase 4 deterministic gate runner for unslop-snob.

Wraps `unslop-anything` commands (`record`, `record --check`, `detect`)
and returns a real exit code:
  0 -> gate passed
  1 -> gate blocked (tool error, regression, or critical threshold exceeded)
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any


def resolve_unslop_cmd() -> list[str] | None:
    """Resolve unslop-anything invocation without shell interpolation."""
    global_bin = shutil.which("unslop-anything")
    if global_bin:
        return [global_bin]
    npx_bin = shutil.which("npx")
    if npx_bin:
        return [npx_bin, "-y", "unslop-anything"]
    return None


def run_step(cmd: list[str], cwd: Path, timeout: int = 180) -> dict[str, Any]:
    """Execute a subprocess safely and capture exit status + output."""
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return {
            "command": cmd,
            "returncode": proc.returncode,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
    except (OSError, subprocess.SubprocessError) as exc:
        return {
            "command": cmd,
            "returncode": 1,
            "stdout": "",
            "stderr": str(exc),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run deterministic baseline or regression gates via unslop-anything.")
    parser.add_argument(
        "mode",
        choices=("baseline", "check"),
        help="`baseline` records initial state and runs detect; `check` validates against baseline.",
    )
    parser.add_argument(
        "--project",
        default=".",
        help="Target project directory (default: current directory).",
    )
    parser.add_argument(
        "--url",
        default=None,
        help="Optional running app URL passed to record/detect if needed.",
    )
    args = parser.parse_args()

    project_root = Path(args.project).resolve()
    base_cmd = resolve_unslop_cmd()
    if not base_cmd:
        print(
            json.dumps(
                {
                    "status": "error",
                    "mode": args.mode,
                    "error": "Neither `unslop-anything` nor `npx` was found on PATH.",
                },
                indent=2,
            )
        )
        return 1

    steps: list[dict[str, Any]] = []

    if args.mode == "baseline":
        record_cmd = base_cmd + ["record"]
        detect_cmd = base_cmd + ["detect"]
        if args.url:
            record_cmd += ["--url", args.url]
            detect_cmd += ["--url", args.url]

        steps.append({"step": "record", **run_step(record_cmd, project_root)})
        steps.append({"step": "detect", **run_step(detect_cmd, project_root)})
    else:
        check_cmd = base_cmd + ["record", "--check"]
        detect_cmd = base_cmd + ["detect"]
        if args.url:
            check_cmd += ["--url", args.url]
            detect_cmd += ["--url", args.url]

        steps.append({"step": "record_check", **run_step(check_cmd, project_root)})
        steps.append({"step": "detect", **run_step(detect_cmd, project_root)})

    passed = all(step["returncode"] == 0 for step in steps)

    report: dict[str, Any] = {
        "status": "passed" if passed else "blocked",
        "mode": args.mode,
        "project": str(project_root),
        "steps": steps,
    }
    print(json.dumps(report, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
