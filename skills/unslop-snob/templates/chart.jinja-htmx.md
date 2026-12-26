## Stack Module: Server-Rendered Web (FastAPI / Flask / Django + Jinja2 + HTMX)

### Protected Attributes & Contracts
- Do **not** remove or rename `hx-get`, `hx-post`, `hx-put`, `hx-delete`, `hx-target`, `hx-swap`, `hx-trigger`, `hx-vals`, `hx-include`, or `hx-indicator`.
- Keep Jinja2 blocks (`{% block ... %}`, `{% include ... %}`, `{% macro ... %}`) and template inheritance (`{% extends ... %}`) structurally intact.
- Preserve CSRF hidden inputs/headers and server-side validation error containers.
- Preserve `name`, `id`, and `for` pairs on `<form>`, `<input>`, `<select>`, `<textarea>`, and `<label>` elements.

### HTMX & Partial Rendering Checks
- Ensure partial HTML fragments swapped by HTMX do not drop wrapper IDs required for subsequent swaps.
- Verify loading states (`hx-indicator` / disabled buttons) prevent double submission on mutating requests.
- Keep semantic HTML landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`) on full-page templates.

### Visual Polish Constraints
- Prefer clean utility or semantic CSS classes over inline `style="..."` attributes.
- Avoid introducing heavy JavaScript frameworks or client-side state stores; keep interactions server-driven.
