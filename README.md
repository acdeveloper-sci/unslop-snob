# unslop-snob

> English | [Español](README.es.md)

Opinionated agent skill orchestrator: runs UX, accessibility, and contract audits (`erkamyaman/unslop-anything`) with deterministic Python gates before it lets you polish aesthetics (`heydamir/unslop`).

Works across **Claude Code**, **Codex**, and **Google Antigravity** on Windows, macOS, and Linux.

## How It Works

Instead of mixing structural fixes with visual redesigns—or letting an LLM improvise fragile shell checks—`unslop-snob` enforces a strict sequential pipeline:

1. **Phase 0 — Preflight (`scripts/preflight.py`):** Checks `python`, `node`, `npx`, `unslop-anything`, `heydamir/unslop`, and optional tools (`ffmpeg`, Playwright) without installing anything behind your back.
2. **Phase 1 — Baseline & Auto-Detection (`scripts/init_chart.py` + `scripts/check_gate.py`):** Detects the UI stack (`jinja-htmx`, `python-ui`, `react-web`, `mobile`, or `base`), generates `.unslop-anything/chart.md`, records baseline state, and runs static detection.
3. **Phase 2 — Sanitization (`unslop-anything`):** Fixes critical UX, contrast, focus, keyboard, and accessibility issues first.
4. **Phase 3 — Aesthetic Polish (`heydamir/unslop`):** Applies visual polish constrained by your stack template and **mandatory human approval** before editing code.
5. **Phase 4 — Regression Gate (`scripts/check_gate.py`):** Verifies deterministically that no links, form fields, `id`/`key` hooks, or event handlers were broken.

## Prerequisites

- **Python 3.10+** (standard library only — no `pip install` needed; works via `python`, `python3`, or `uv run --no-project python`)
- **Node.js LTS & `npx`** (required by `unslop-anything`)
- **Upstream tools / skills:**
  - `erkamyaman/unslop-anything`
  - `heydamir/unslop` (optional for Phases 1–2 and 4; required for Phase 3 aesthetic polish)

## Installation

Copy or symlink `skills/unslop-snob` into your agent's skills directory.

- **Global / user-level** (varies by agent CLI, e.g. `~/.claude/skills/unslop-snob`)
- **Project-level** (e.g. `.claude/skills/unslop-snob`)

## Repository Structure

```text
unslop-snob/
├── LICENSE
├── .gitignore
├── README.md
├── README.es.md
├── docs/
│   ├── usage-guide.md
│   └── chart-examples/
│       ├── fastapi-jinja-htmx.md
│       └── streamlit-app.md
└── skills/
    └── unslop-snob/
        ├── SKILL.md
        ├── scripts/
        │   ├── preflight.py
        │   ├── init_chart.py
        │   └── check_gate.py
        └── templates/
            ├── chart.base.md
            ├── chart.jinja-htmx.md
            ├── chart.python-ui.md
            ├── chart.react-web.md
            └── chart.mobile.md
```

## Documentation

- [Usage Guide](docs/usage-guide.md) — End-to-end walkthrough of a safe first run.
- `docs/chart-examples/` — Example `chart.md` files for FastAPI/Jinja2/HTMX and Streamlit.

## License

MIT — see [LICENSE](LICENSE).
