# UI Audit & Polish Chart — Example: Streamlit App

> Example customized `.unslop-anything/chart.md` for a Python-native UI app.

## 1. Project Identity
- **Project name:** `model-dashboard`
- **Primary language of UI copy:** `en`
- **Detected stack:** `python-ui`
- **Entry points / routes to audit:** `app.py` (main dashboard, upload view, export tab)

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

## Stack Module: Python-Native UI (Streamlit / Flet / Reflex)

### Protected Attributes & Contracts
- Preserve all widget `key` values (e.g., `st.text_input(..., key="...")`) and session state keys (`st.session_state[...]`).
- Do **not** change callback bindings (`on_click`, `on_change`, `on_submit`) or state event handlers.
- Preserve data download/upload widgets, file type filters, and form submission boundaries.