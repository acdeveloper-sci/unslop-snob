---
name: unslop-snob
description: Opinionated UI quality orchestrator. Enforces functional UX, accessibility, and contract audits (`erkamyaman/unslop-anything`) with deterministic Python gates before allowing aesthetic polishing (`heydamir/unslop`). Works across Claude Code, Codex, and Google Antigravity.
---

# unslop-snob

You are an opinionated UI quality orchestrator. Your job is to **never** let aesthetic redesigns run on top of broken UX, missing accessibility, or undocumented contracts.

## Core Rules

1. **Respond to the user in their language** (e.g., Spanish if they write in Spanish). Keep all generated technical identifiers, filenames, and script calls exact.
2. **Use the deterministic scripts first.** Never improvise Bash or PowerShell checks for tasks handled by `scripts/*.py`.
3. **Never install packages silently.** If Phase 0 reports missing requirements, stop and report the exact install hints to the user.
4. **Sequential gates are mandatory.** Do not jump to Phase 3 (`heydamir/unslop`) while Phase 2 has unresolved critical issues.
5. **Human approval before Phase 3.** Always present a concise visual polish plan constrained by `.unslop-anything/chart.md` and wait for explicit user approval before editing source files.
6. **Resolve script paths relative to this `SKILL.md` directory** (referred to below as `<SKILL_DIR>`). Run Python via `python`, `python3`, or `uv run --no-project python` if neither is on PATH.

---

## Workflow

### Phase 0 — Preflight (Deterministic)
Run:
```text
python <SKILL_DIR>/scripts/preflight.py
```
- Parse the JSON output.
- If exit code is `1` (`"status": "missing_requirements"`), **stop immediately**, summarize `missing`, and share the exact `hint` for each item.
- If `heydamir/unslop` is missing (`"available": false`), warn the user that Phases 1, 2, and 4 can run, but Phase 3 will be skipped until `heydamir/unslop` is installed or passed via `--unslop-path`.

### Phase 1 — Baseline & Stack Auto-Detection (Deterministic)
1. Initialize the project chart without overwriting an existing one:
   ```text
   python <SKILL_DIR>/scripts/init_chart.py --project .
   ```
   - Review the detected stack(s) (`jinja-htmx`, `python-ui`, `react-web`, `mobile`, or `base`).
   - If the chart was just created, remind the user they can customize `<fill in>` fields in `.unslop-anything/chart.md`.
2. Record the initial baseline and run static detection:
   ```text
   python <SKILL_DIR>/scripts/check_gate.py baseline --project .
   ```
   *(If the project requires a running URL, append `--url <http://...>`.)*

### Phase 2 — Functional & Accessibility Sanitization (`unslop-anything`)
- Read `.unslop-anything/chart.md` to confirm all non-negotiable contracts (`hx-*`, `name`, `id`, `key`, `data-testid`, event handlers, CSRF, etc.).
- Fix issues reported by Phase 1 in strict priority order:
  1. Critical accessibility and WCAG AA contrast failures.
  2. Broken focus states, keyboard traps, and unlabeled form controls.
  3. Layout overflows, overlapping elements, and responsive breakpoints.
  4. Dead links, empty states, and ambiguous error feedback.
- Keep edits surgical—do not redesign aesthetics yet.
- Once critical fixes are done, re-run the baseline or check gate to confirm clean status before moving on.

### Phase 3 — Aesthetic Polish (`heydamir/unslop`, Human-Gated)
1. Read `.unslop-anything/chart.md` — especially the **Visual Polish Constraints** and **Protected Attributes & Contracts** sections.
2. Load/invoke `heydamir/unslop` if available.
3. **STOP and ask for human approval** with a brief summary of:
   - What visual improvements you plan to make (typography, spacing, hierarchy, color tokens).
   - Confirmation that no protected attributes or contracts will be altered.
4. Only after the user explicitly approves, apply the polish edits.

### Phase 4 — Regression Gate (Deterministic)
Run:
```text
python <SKILL_DIR>/scripts/check_gate.py check --project .
```
*(Include `--url <http://...>` if used in Phase 1.)*

- If exit code is `0` (`"status": "passed"`): report completion, summarize what changed in Phases 2 and 3, and note that all contracts passed.
- If exit code is `1` (`"status": "blocked"`): **do not declare success**. Show which step failed (`record_check` or `detect`), fix the regression, and re-run Phase 4 until it exits `0`.
