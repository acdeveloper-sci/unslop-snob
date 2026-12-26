## Stack Module: Python-Native UI (Streamlit / Flet / Reflex)

### Protected Attributes & Contracts
- Preserve all widget `key` values (e.g., `st.text_input(..., key="...")`) and session state keys (`st.session_state[...]`).
- Do **not** change callback bindings (`on_click`, `on_change`, `on_submit`) or state event handlers.
- Preserve data download/upload widgets, file type filters, and form submission boundaries.

### Layout & Usability Checks
- Group related controls logically (sidebar vs. main canvas) without burying primary actions.
- Ensure tables, charts, and metric cards remain legible on standard laptop widths (`1280px` and above).
- Provide explicit feedback messages for loading, empty datasets, and validation errors.

### Visual Polish Constraints
- Respect the framework's native theming mechanism (e.g., `.streamlit/config.toml`, Flet `Theme`, Reflex theme tokens).
- Avoid brittle raw HTML/CSS injection hacks unless strictly required and scoped to a single component.
