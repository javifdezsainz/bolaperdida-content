---
name: actualizar-dashboard
description: Refrescar los datos del dashboard de Instagram de Bola Perdida (artifact de claude.ai) desde la biblioteca, la cola y las métricas. Úsala cada vez que cambien la biblioteca o la cola (pieza lista, aprobada, programada, publicada, fallida), en el informe del lunes y tras cada publicación; también para cambiar la página del dashboard.
---

# Actualizar el dashboard

Dashboard: https://claude.ai/artifact/94MV7CGvSNiGa2eJHoujze («Bola Perdida Instagram», tipo Data/Dashboard). Dibuja 4 datasets de su store: `posts`, `followers`, `calendar`, `library`. Son copias: hay que subirlas cada vez.

## Refrescar datos
1. `python3 tools/dashboard_data.py` → `metrics/dashboard/{posts,followers,calendar,library}.json` (posts en vivo desde la API; followers de los snapshots `metrics/*-instagram.json`; calendar de la cola; library de la biblioteca).
2. Sube cada fichero al artifact: `mcp__claude-artifacts__upload_asset` (slug del dashboard, el JSON) → devuelve `/_blob/<id>` nuevo. Una llamada por fichero.
3. Para cada dataset (`posts`, `followers`, `calendar`, `library`): `db_get` colección `datasets`, doc `<id>` (apunta su `version`), y `db_write` con `if_version` y
   `{"source": {"url": "/_blob/<id nuevo>"}, "updated": {"at": "<ahora ISO UTC>", "by": "Claude"}}`. Mejor en un solo lote de cuatro.
4. Commit de `metrics/dashboard/*.json` (son el registro de lo subido; `library.py check` los compara con la biblioteca y la cola) y push.
5. Opcional: borrar el blob anterior, solo si ningún dataset lo nombra ya.

**Nunca** cambies `files/index.html` al refrescar. **Nunca** escribas `dash/certification` ni `dash/settings`.

## Cambiar la página
Solo si el dueño lo pide: leer `files/index.html` (apunta `version`), editar, escribir con `if_version`, y copiar el resultado a `tools/dashboard-page.html`. Colores de estado (opción B del dueño, `brand/colors.md`): lista lima, programada azul, publicada verde, pendiente ámbar, error rojo, no hizo falta / archivada gris, en pastel.
