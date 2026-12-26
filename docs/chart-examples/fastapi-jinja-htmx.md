# UI Audit & Polish Chart — Example: FastAPI + Jinja2 + HTMX

> Example customized `.unslop-anything/chart.md` for a server-rendered web app.

## 1. Project Identity
- **Project name:** `inventory-tracker`
- **Primary language of UI copy:** `es`
- **Detected stack:** `jinja-htmx`
- **Entry points / routes to audit:** `/`, `/items`, `/items/new`, `/orders`

## 2. Non-Negotiable Contracts (Never Break)
- Preserve all navigation links, `href`/`action` targets, and HTTP methods (`GET`/`POST`/`PUT`/`DELETE`).
- Preserve all form field `name` attributes, validation rules, and CSRF tokens.
- Preserve existing `id`, `data-testid`, and interactive widget `key` attributes.
- Preserve keyboard navigation (`Tab` order, visible focus indicators, `Escape` to close modals/drawers).
- Maintain WCAG AA minimum contrast (`4.5:1` normal text, `3:1` large text and UI components).

## 3. Sanitization Priority (Phase 2 — `unslop-anything`)
1. Critical accessibility and contrast failures.
2. Broken focus states, keyboard traps, or unlabeled form controls.
3. Layout overflows, overlapping elements, and unresponsive breakpoints.
4. Dead links, empty states without guidance, and ambiguous error feedback.

## 4. Aesthetic Polish Guardrails (Phase 3 — `heydamir/unslop`)
- Require **explicit human approval** before applying visual redesigns to source files.
- Keep typography scale, spacing rhythm, and surface hierarchy consistent across views.
- Prefer clarity and functional density over decorative gradients, heavy shadows, or excessive animation.

## 5. Regression Gate Thresholds (Phase 4 — `scripts/check_gate.py`)
- **Critical issues allowed:** `0`
- **Broken contract hooks allowed:** `0`
- **Baseline comparison:** Must pass `record --check` without regressions.

---

## Stack Module: Server-Rendered Web (FastAPI / Flask / Django + Jinja2 + HTMX)

### Protected Attributes & Contracts
- Do **not** remove or rename `hx-get`, `hx-post`, `hx-put`, `hx-delete`, `hx-target`, `hx-swap`, `hx-trigger`, `hx-vals`, `hx-include`, or `hx-indicator`.
- Keep Jinja2 blocks (`{% block ... %}`, `{% include ... %}`, `{% macro ... %}`) and template inheritance (`{% extends ... %}`) structurally intact.
- Preserve CSRF hidden inputs/headers and server-side validation error containers.
- Preserve `name`, `id`, and `for` pairs on `<form>`, `<input>`, `<select>`, `<textarea>`, and `<label>` elements.