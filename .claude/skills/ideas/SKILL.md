---
name: ideas
description: Gestionar las ideas de Bola Perdida en ideas/ideas.json: generar ideas nuevas, apuntar las del dueño, detectar duplicados, aprobar, descartar (siempre con motivo), priorizar, y el escaneo semanal de cuentas de referencia. Úsala para «ideas para…», «apunta esta idea», «descarta la 2», «¿qué hacemos después?».
argument-hint: "[generar | apuntar <texto> | descartar <id> | priorizar | referencias]"
---

# Ideas

Fuente única: `ideas/ideas.json`, gestionado **solo** con `tools/ideas.py` (el README `ideas/README.md` se regenera solo; no se edita a mano). Lo producido está en la biblioteca.

Estados: `idea` → `approved` → `in production` → `review` → `ready` → `scheduled` → `posted` | `discarded`. `ready`, `scheduled` y `posted` los pone `tools/library.py` desde la biblioteca (por la carpeta de la idea): no los cambies a mano.

## Leer antes
`brand/guidelines.md` (§3 audiencia y pain points, §4 voz, §5 pilares), `learnings.md` (qué funciona y qué no), `ideas/README.md`, `library/README.md`, `ideas/referencias/` (análisis de referencias) e `ideas/formato-b-sketch.md`.

## Apuntar una idea (del dueño o nueva)
1. `python3 tools/ideas.py similar "<título y gancho>"`: si se parece a otra, **fusiona** (`set <id> detail=…`) en vez de duplicar, y díselo al dueño.
2. `python3 tools/ideas.py add '{"type": "reel|carousel|stories", "title": "…", "detail": "…", "pillar": "…", "hook": "…", "feature": "…", "source": "owner|claude|reference:<cuenta>|monday-report"}'` (el id se asigna solo; `add` rechaza casi-duplicados salvo `"force": true`).

## Generar ideas
- Mezcla los pilares (humor/pain point, cómo funciona la app, liga y comunidad, saber de golf con humor), con predominio de humor: los datos dicen humor primero, producto como remate; la promoción rinde poco.
- Cada idea: situación **reconocible de golfista amateur**, gancho de 1–2 s, qué función de la app sale y cómo (remate **amable y llano**). Nada de chistes genéricos, personas o clubes reales, tono elitista ni Madrid-solo.
- Fechas señaladas (Ryder Cup, majors, Navidad…): ideas de actualidad con antelación.
- Remix de una pieza buena (≥ 6 semanas, top tercio por vistas): nuevo gancho, otro texto, o carrusel↔reel; nunca el mismo fichero.
- Propónselas al dueño como lista corta con la recomendada primero; apunta solo las que acepte (o todas como `idea` si lo pide).

## Aprobar, descartar, priorizar
- Aprobar: `python3 tools/ideas.py set <id> status=approved`.
- Descartar: `python3 tools/ideas.py discard <id> "<motivo del dueño>"`. **Siempre con motivo** (es memoria: evita volver a proponerla). Si el motivo generaliza, también a `learnings.md`.
- Priorizar: `set <id> priority=1|2|3` (1 = la siguiente). Al proponer la siguiente pieza, empieza por las de prioridad 1.

## Escaneo de referencias (semanal, dentro del informe del lunes)
`python3 tools/references.py scan --all` → `python3 tools/references.py top <cuenta> 30`. Cuentas en `ideas/referencias.json` (añadir una: editar ese JSON con `why` y `added`). Busca patrones nuevos entre los posts que más rinden respecto a su mediana; convierte los transferibles en ideas (`source: reference:<cuenta>`, anotando el patrón y su ×), nunca copias de un sketch concreto. Notas del análisis en `ideas/referencias/<cuenta>-<fecha>.md`.

## Al terminar
Commit y push (en la rama de trabajo; si es un chat solo de ideas, en `main`). `python3 tools/library.py check`.
