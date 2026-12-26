#!/usr/bin/env python3
"""Phase 1 Chart initializer for unslop-snob.

Detects the project's UI stack and composes `.unslop-anything/chart.md`
from `templates/chart.base.md` plus matching stack modules.
Never overwrites an existing chart unless --force is passed.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

IGNORED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "env",
    "node_modules",
    "__pycache__",
    ".next",
    "dist",
    "build",
    ".unslop-anything",
}


def read_text_safe(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore").lower()
    except OSError:
        return ""


def iter_project_files(root: Path, max_files: int = 800) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if len(files) >= max_files:
            break
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def detect_stacks(root: Path) -> list[str]:
    """Return ordered list of detected stack module keys."""
    detected: list[str] = []

    py_manifest = ""
    for name in ("pyproject.toml", "requirements.txt", "Pipfile"):
        p = root / name
        if p.is_file():
            py_manifest += "\n" + read_text_safe(p)

    pkg_json = read_text_safe(root / "package.json") if (root / "package.json").is_file() else ""
    pubspec = read_text_safe(root / "pubspec.yaml") if (root / "pubspec.yaml").is_file() else ""

    files = iter_project_files(root)
    html_text = ""
    has_templates = False
    for f in files:
        if f.suffix in {".html", ".jinja", ".jinja2", ".j2"}:
            has_templates = True
            html_text += "\n" + read_text_safe(f)

    # 1. Server-rendered Python + Jinja2 / HTMX
    if any(tok in py_manifest for tok in ("jinja2", "fastapi", "flask", "django")) and (
        has_templates or "hx-get" in html_text or "hx-post" in html_text
    ):
        detected.append("jinja-htmx")

    # 2. Python-native UI frameworks
    if any(tok in py_manifest for tok in ("streamlit", "flet", "reflex")):
        detected.append("python-ui")

    # 3. Modern JS/TS Web
    if any(tok in pkg_json for tok in ('"react"', '"next"', '"vue"', '"svelte"', '"vite"')):
        detected.append("react-web")

    # 4. Mobile apps
    if "flutter" in pubspec or any(tok in pkg_json for tok in ('"react-native"', '"expo"')):
        detected.append("mobile")

    return detected


def build_chart(templates_dir: Path, project_name: str, stacks: list[str]) -> str:
    base_file = templates_dir / "chart.base.md"
    if not base_file.is_file():
        raise FileNotFoundError(f"Base template not found: {base_file}")

    parts = [base_file.read_text(encoding="utf-8").strip()]
    stack_label = ", ".join(stacks) if stacks else "base (generic)"

    parts[0] = (
        parts[0]
        .replace("`<fill in>`", f"`{project_name}`")
        .replace("`<auto-filled by init_chart.py>`", f"`{stack_label}`")
    )

    for stack in stacks:
        module_file = templates_dir / f"chart.{stack}.md"
        if module_file.is_file():
            parts.append("\n---\n\n" + module_file.read_text(encoding="utf-8").strip())

    return "\n".join(parts) + "\n"


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    default_templates = script_dir.parent / "templates"

    parser = argparse.ArgumentParser(description="Detect project UI stack and initialize .unslop-anything/chart.md.")
    parser.add_argument(
        "--project",
        default=".",
        help="Target project directory (default: current directory).",
    )
    parser.add_argument(
        "--templates",
        default=str(default_templates),
        help="Path to unslop-snob templates directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing .unslop-anything/chart.md.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Detect stack and print JSON result without writing chart.md.",
    )
    args = parser.parse_args()

    project_root = Path(args.project).resolve()
    templates_dir = Path(args.templates).resolve()
    chart_path = project_root / ".unslop-anything" / "chart.md"

    stacks = detect_stacks(project_root)

    if chart_path.exists() and not args.force and not args.dry_run:
        result = {
            "status": "skipped",
            "reason": "chart.md already exists (use --force to overwrite)",
            "chart_path": str(chart_path),
            "detected_stacks": stacks,
        }
        print(json.dumps(result, indent=2))
        return 0

    if args.dry_run:
        result = {
            "status": "dry_run",
            "chart_path": str(chart_path),
            "detected_stacks": stacks,
        }
        print(json.dumps(result, indent=2))
        return 0

    try:
        content = build_chart(templates_dir, project_root.name, stacks)
    except FileNotFoundError as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, indent=2))
        return 1

    chart_path.parent.mkdir(parents=True, exist_ok=True)
    chart_path.write_text(content, encoding="utf-8")

    result = {
        "status": "created",
        "chart_path": str(chart_path),
        "detected_stacks": stacks,
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
