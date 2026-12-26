# Guía de uso

Esta guía recorre una primera ejecución segura y determinista de `unslop-snob` sobre un proyecto existente.

## 1. Preflight rápido (comprobación manual opcional)

Antes de invocar el skill dentro de tu agente, puedes verificar tu entorno local manualmente:

```text
python <SKILL_DIR>/scripts/preflight.py
```

Si `python` o `python3` no están disponibles globalmente y usas `uv`, ejecuta:

```text
uv run --no-project python <SKILL_DIR>/scripts/preflight.py
```

- Código de salida `0`: los runtimes requeridos (`node`, `npx`) están presentes.
- Código de salida `1`: revisa el arreglo `missing` y sigue el `hint` de cada elemento.

## 2. Detección de stack en seco (`--dry-run`)

Para ver qué módulos de stack combinará `init_chart.py` sin escribir `.unslop-anything/chart.md`:

```text
python <SKILL_DIR>/scripts/init_chart.py --project . --dry-run
```

Ten en cuenta que `jinja-htmx` requiere tanto un manifiesto de framework web en Python (`fastapi`, `flask`, `django` o `jinja2`) **como** al menos una plantilla HTML/Jinja en el proyecto, para evitar falsos positivos en APIs puras.

## 3. Ejecución a través de tu agente

Pídele a tu agente (Claude Code, Codex o Google Antigravity) que ejecute `unslop-snob` sobre tu proyecto objetivo. El skill hará lo siguiente:

1. Ejecutar la **Fase 0** (`preflight.py`) y detenerse si faltan dependencias obligatorias.
2. Ejecutar la **Fase 1** (`init_chart.py` + `check_gate.py baseline`) para crear `.unslop-anything/chart.md` y capturar la línea base inicial.
3. Ejecutar la **Fase 2** para corregir problemas críticos de UX, accesibilidad y contraste sin rediseñar la estética.
4. Detenerse antes de la **Fase 3** y pedir tu aprobación explícita con un plan breve de pulido visual.
5. Ejecutar la **Fase 4** (`check_gate.py check`) para confirmar que no se rompieron contratos ni hooks.

## 4. Personalizar `.unslop-anything/chart.md`

Cuando la Fase 1 cree `.unslop-anything/chart.md`, completa:
- **Nombre del proyecto** e **idioma principal de la UI**.
- **Puntos de entrada / rutas** que más te importa auditar (ej. `/`, `/login`, `/dashboard`).
- Cualquier hook o atributo propio del dominio que nunca deba renombrarse.

`init_chart.py` no sobrescribirá un `chart.md` existente salvo que pases explícitamente `--force`.