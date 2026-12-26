# unslop-snob

> [English](README.md) | Español

Orquestador de *agent skills* con criterio propio: ejecuta auditorías funcionales de UX, accesibilidad y contratos (`erkamyaman/unslop-anything`) con compuertas deterministas en Python antes de permitir el pulido estético (`heydamir/unslop`).

Funciona en **Claude Code**, **Codex** y **Google Antigravity** en Windows, macOS y Linux.

## Cómo funciona

En lugar de mezclar correcciones estructurales con rediseños visuales —o dejar que el LLM improvise verificaciones frágiles en shell—, `unslop-snob` impone un flujo secuencial estricto:

1. **Fase 0 — Preflight (`scripts/preflight.py`):** Verifica `python`, `node`, `npx`, `unslop-anything`, `heydamir/unslop` y herramientas opcionales (`ffmpeg`, Playwright) sin instalar nada a tus espaldas.
2. **Fase 1 — Línea base y autodetección (`scripts/init_chart.py` + `scripts/check_gate.py`):** Detecta el stack de UI (`jinja-htmx`, `python-ui`, `react-web`, `mobile` o `base`), genera `.unslop-anything/chart.md`, registra el estado base y ejecuta la detección estática.
3. **Fase 2 — Sanitización (`unslop-anything`):** Corrige primero los problemas críticos de UX, contraste, foco, teclado y accesibilidad.
4. **Fase 3 — Pulido estético (`heydamir/unslop`):** Aplica mejoras visuales limitadas por la plantilla de tu stack y con **aprobación humana obligatoria** antes de editar código.
5. **Fase 4 — Compuerta de regresión (`scripts/check_gate.py`):** Verifica de forma determinista que no se rompieron enlaces, campos de formulario, hooks `id`/`key` ni manejadores de eventos.

## Prerrequisitos

- **Python 3.10+** (solo biblioteca estándar — sin `pip install`; funciona vía `python`, `python3` o `uv run --no-project python`)
- **Node.js LTS y `npx`** (requeridos por `unslop-anything`)
- **Herramientas / skills base:**
  - `erkamyaman/unslop-anything`
  - `heydamir/unslop` (opcional para Fases 1–2 y 4; requerido para el pulido estético en Fase 3)

## Instalación

Copia o enlaza simbólicamente `skills/unslop-snob` dentro del directorio de skills de tu agente.

- **Global / usuario** (varía según el CLI del agente, ej. `~/.claude/skills/unslop-snob`)
- **Por proyecto** (ej. `.claude/skills/unslop-snob`)

## Estructura del repositorio

```text
unslop-snob/
├── LICENSE
├── .gitignore
├── README.md
├── README.es.md
├── docs/
│   ├── usage-guide.md
│   ├── es/
│   │   └── usage-guide.md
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

## Documentación

- [Guía de uso](docs/es/usage-guide.md) — Recorrido paso a paso para una primera ejecución segura.
- `docs/chart-examples/` — Ejemplos de `chart.md` para FastAPI/Jinja2/HTMX y Streamlit.

## Licencia

MIT — ver [LICENSE](LICENSE).