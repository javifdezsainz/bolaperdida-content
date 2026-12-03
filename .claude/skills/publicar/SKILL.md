---
name: publicar
description: Lo que ejecuta una tarea programada de publicación a su hora: publicar en Instagram lo aprobado en schedule/queue.json que toca ahora (con skip_if_shared), refrescar el dashboard y avisar. Solo para las tareas de publicación en la sesión central o si el dueño pide publicar ya algo aprobado.
---

# Publicar (tarea programada)

Nunca publiques nada que no esté `"status": "approved"` en `schedule/queue.json`. Nunca respondas comentarios. No cambies la cola a mano salvo lo que hace `publish.py`.

1. Repos: `/home/user/bolaperdida-content` y `/home/user/bolaperdida-media` con push (esta sesión lo tiene). Si falta alguno: `add_repo` (acceso push) y `git clone --depth 1`. `git pull` en los dos (en content, en `main`: `git checkout main && git pull`).
2. Desde `/home/user/bolaperdida-content`: `python3 tools/publish.py due --window 30`.
   - Publica cada ítem aprobado cuya hora ha llegado (media copiada al repo público, contenedor, publicación), lo marca `published` / `failed` / `skipped` (story de apoyo con `skip_if_shared` si el dueño ya compartió el reel), sincroniza la biblioteca y las ideas, y hace commit + push de `main`.
   - «Nothing due.» → termina con una línea, sin más.
3. Si se ha publicado, saltado o fallado algo: `/actualizar-dashboard`.
4. Si algo ha **fallado**: envía una PushNotification de una línea («⚠️ No se ha publicado <qué>: <error corto>»); el dueño debe enterarse al instante (la tarea de aviso de +8 min lo repite por si esta no llega). Intenta entender el error (token, formato, media) y déjalo explicado en la respuesta; no reintentes publicar sin el OK del dueño salvo un fallo claramente transitorio de red en los 30 min de ventana.
5. Respuesta de 1–3 líneas en español. Si se ha publicado un reel, termina con: «Compártelo en tu story desde la app (avión de papel → Añadir a tu historia) antes de HH:MM; si no, sale la story automática» (HH:MM = hora de su story de apoyo en la cola).
6. `python3 tools/library.py check` y arreglar lo que salga.
