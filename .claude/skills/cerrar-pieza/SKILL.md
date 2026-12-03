---
name: cerrar-pieza
description: Pasos finales comunes cuando un reel, carrusel o lote de stories está terminado y aprobado por el dueño. Lo usan /producir-reel, /producir-carrusel y /producir-stories al final; también sirve suelto («cierra la pieza»).
---

# Cerrar pieza

Se hace igual para cualquier pieza terminada. Todo lo que diga «aprobado» tiene que venir del dueño, de forma explícita, en este chat.

## 1. Comprobar que está de verdad terminada
- Ficheros finales en `output/` (reel: el MP4/MOV final; carrusel: `01.png…NN.png`; stories: un PNG/MP4 por story). La hoja de contactos `contact-sheet.jpg` es solo para revisar: nunca se publica.
- Reel y carrusel: `post.md` con el texto **aprobado por el dueño junto con la pieza** (bloque `### Caption`, hashtags incluidos). Stories: sin texto, nunca.
- `post.md` → línea `- Status:` sin palabras de borrador («borrador», «pendiente», «revisar»…): pon «approved (dueño, AAAA-MM-DD)».
- Si el dueño ha dado feedback que sirve para otras piezas: añádelo a `learnings.md` (con fecha y fuente) y a `feedback.md` de la pieza.
- Actualiza **todos** los sitios que describan la pieza en el mismo turno (post.md, notas de la biblioteca, idea). Nada a medias.

## 2. Preguntar el destino
Pregunta, tal cual: **«¿Lo dejo listo para el plan del lunes o lo programamos ya?»** (pregunta de opción múltiple, «listo para el lunes» primero: es lo que el dueño prefiere por defecto).

### a) Listo para el plan del lunes (por defecto)
1. Merge de la rama de la pieza en `main` y push de `main` (en conflictos conservar los dos lados: `ideas/ideas.json`, `learnings.md` y `schedule/queue.json` son compartidos; después `python3 tools/ideas.py page` y `python3 tools/library.py page`).
2. Registrar en la biblioteca (si no lo está ya):
   `python3 tools/library.py add '{"id": "<reel|carousel|story>-<slug>", "type": "reel|carousel|story", "title": "…", "pillar": "humour|app|league|know-how|community", "folder": "…", "files": […], "post": "…/post.md", "evergreen": true}'`
   Stories: sin `post`, con `"use": "support|weekly|question|recycle|app"` y, si es de apoyo, `"for": "<id de la pieza>"`.
   `add` rechaza un reel o carrusel sin texto en su `post.md`.
3. La idea pasa sola a `ready` (la biblioteca la actualiza por la carpeta). Comprueba que la idea tiene `folder` (`python3 tools/ideas.py set <id> folder=<carpeta>` si no).
4. **No** se añade a la cola.
5. `/actualizar-dashboard`.

### b) Programarlo ya
Sigue `/programar` con esta pieza (propone 2–3 franjas; la que elija el dueño es la aprobación).

## 3. Antes de terminar el turno
`python3 tools/library.py check` y arreglar todo lo que salga. Commit y push (rama de la pieza y `main`). La rama no se borra (la sesión no puede): el dueño las limpia cuando quiere.
