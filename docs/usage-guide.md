# Usage Guide

This guide walks through a safe, deterministic first run of `unslop-snob` on an existing project.

## 1. Quick Preflight (Optional Manual Check)

Before invoking the skill inside your agent, you can verify your local environment manually:

```text
python <SKILL_DIR>/scripts/preflight.py
```

If `python` or `python3` is not available globally and you use `uv`, run:

```text
uv run --no-project python <SKILL_DIR>/scripts/preflight.py
```

- Exit code `0`: required runtimes (`node`, `npx`) are present.
- Exit code `1`: inspect the `missing` array and follow each item's `hint`.

## 2. Dry-Run Stack Detection

To see which stack modules `init_chart.py` will combine without writing `.unslop-anything/chart.md`:

```text
python <SKILL_DIR>/scripts/init_chart.py --project . --dry-run
```

Note that `jinja-htmx` requires both a Python web framework manifest (`fastapi`, `flask`, `django`, or `jinja2`) **and** at least one HTML/Jinja template file in the project so pure APIs do not trigger false positives.

## 3. Running Through Your Agent

Ask your agent (Claude Code, Codex, or Google Antigravity) to run `unslop-snob` on your target project. The skill will:

1. Run **Phase 0** (`preflight.py`) and stop if required dependencies are missing.
2. Run **Phase 1** (`init_chart.py` + `check_gate.py baseline`) to create `.unslop-anything/chart.md` and capture the initial baseline.
3. Run **Phase 2** to fix critical UX, accessibility, and contrast issues without redesigning aesthetics.
4. Pause before **Phase 3** and ask for your explicit approval with a concise visual polish plan.
5. Run **Phase 4** (`check_gate.py check`) to confirm no contracts or hooks were broken.

## 4. Customizing `.unslop-anything/chart.md`

After Phase 1 creates `.unslop-anything/chart.md`, fill in:
- **Project name** and **primary language of UI copy**.
- **Entry points / routes** you care about most (e.g., `/`, `/login`, `/dashboard`).
- Any domain-specific hooks or attributes that must never be renamed.

`init_chart.py` will not overwrite an existing `chart.md` unless you explicitly pass `--force`.
