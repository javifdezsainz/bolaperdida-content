---
name: programar
description: Llevar al calendario de publicación una pieza que el dueño aprueba ahora (o las piezas de un plan semanal aprobado): elegir franja, merge a main, cola, publish.py check y crear las tareas programadas de publicación y de aviso. Úsala cuando el dueño diga «prográmalo», elija una franja, o desde /plan-semanal al aprobar el plan. Con «comprobación» solo valida, sin tocar nada.
argument-hint: "[id de la biblioteca] [comprobación]"
---

# Programar

**Nunca** se pone nada en `approved` sin el OK explícito del dueño en este chat. Elegir una franja que le propones = aprobación.

## Modo comprobación (prueba en seco)
Si se pide «comprobación»/«en seco»: solo `python3 tools/library.py caption <id>` (texto presente), comprobar ficheros y franja libre, y `python3 tools/publish.py check <queue-id>` **solo si el ítem ya está en la cola como approved**. No editar la cola, no merge, no tareas. Ojo: `check` sube la media al repo público `bolaperdida-media`.

## 1. Proponer franja (pieza suelta)
- Lee `brand/calendar.md` y `schedule/queue.json` (`python3 tools/publish.py list`).
- Propón **2–3 franjas** (día + hora, Europe/Madrid) de la tabla del calendario: libres en la cola, feed separado ≥ 1 día de otro feed, nunca sáb/dom 8–14 h, y **alternando el test de franjas** de reels (13:30 / 20:00, una semana cada una hasta ~2027-01-03; mira qué franja tuvo el último reel). Recomendada primero con su motivo en una línea, como **pregunta de opción múltiple**.

## 2. Al aprobar
1. Merge de la rama de la pieza en `main` y push (en conflictos, los dos lados; `python3 tools/ideas.py page` / `library.py page` si tocaron esos JSON). Las tareas solo leen `main`. Si la pieza no está en la biblioteca, regístrala (`/cerrar-pieza` §2a, paso 2).
2. Añade a `schedule/queue.json`:
   `{"id": "<AAAA-MM-DD>-<tipo>-<slug>", "when": "AAAA-MM-DD HH:MM", "type": "reel|carousel|story", "files": […], "caption": "<python3 tools/library.py caption <id>>", "status": "approved", "library": "<id de la biblioteca>"}`
   Reel: `cover_ms` si hay portada elegida. Stories: sin `caption`. Story de apoyo de un reel: `"skip_if_shared": "<id del reel en la cola>"` (opción C: si el dueño ya compartió el reel en su story, no sale).
3. Para cada ítem: `python3 tools/publish.py check <id>` (crea el contenedor sin publicar). Si falla, arréglalo antes de seguir.
4. `python3 tools/library.py sync` · `python3 tools/publish.py page` · commit y push de `main`.
5. **Tareas** (una por hora distinta; agrupa ítems de la misma hora):
   - **Publicación**, ligada a la sesión central: `create_trigger(persistent_session_id="session_01FK2U37XYVC4FNBDJmnJQim", run_once_at="AAAA-MM-DDTHH:MM:00[Europe/Madrid]", name="Publicar <qué> (<día> HH:MM)", prompt=…)`, sin campo `notifications` (no se permite en tareas ligadas). Prompt: «[Tarea programada · publicación] Sigue /publicar.» (las sesiones nuevas no tienen push al repo: por eso va en la central).
   - **Aviso** (siempre, para cualquier hora con publicación: el dueño quiere enterarse al instante de cualquier fallo): tarea de **solo lectura en sesión nueva**, `create_new_session_on_fire=true`, `notifications={"push": true}`, a la hora + 8 min. Prompt (rellena hora y, si hay reel, la hora de su story de apoyo):
     > Tarea de solo lectura (no modifiques nada en ningún sitio). Clona en solo lectura https://github.com/javifdezsainz/bolaperdida-content con `git clone --depth 1` (si hace falta, añádelo con add_repo con acceso de lectura). En `schedule/queue.json` mira los ítems con `"when": "AAAA-MM-DD HH:MM"`. Por cada uno: `published` → bien; `skipped` → bien (el dueño ya compartió el reel); `failed` → «⚠️ Falló <id>: <error>»; `approved` → «⚠️ <id> no se ha publicado (la tarea no ha corrido o sigue procesando)». Si hay un reel publicado, añade: «Reel publicado: <permalink>. Compártelo en tu story desde la app (avión de papel → Añadir a tu historia) antes de las HH:MM; si no, sale la story automática.» Si no puedes leer el repositorio, consulta `curl -s -H "Authorization: Bearer proxy-injected" "https://graph.facebook.com/v21.0/17841453824369500/media?fields=permalink,timestamp,media_product_type&limit=5"` (el token lo pone el proxy) y di qué hay publicado desde la hora prevista; si tampoco: «⚠️ No he podido comprobar la publicación de las HH:MM: abre la sesión "Content creation bolaperdida"». Si todo ha ido bien: «✅ Publicado a las HH:MM: <lista>». Español, 1–3 líneas.
6. `/actualizar-dashboard`.
7. Cuéntale al dueño en 2–3 líneas qué sale y cuándo, y que recibirá el aviso.

## Notas
- Música en tendencia y stickers no van por API: la música va mezclada en el MP4; las stories dicen «Enlace en la bio».
- Los reels los comparte el dueño en su story desde la app; la story de apoyo automática se salta sola si ya lo hizo.
- Para quitar algo programado: ítem a `draft` en la cola, `publish.py page`, `library.py sync`, borrar sus tareas (`delete_trigger`), push de `main`, dashboard.
