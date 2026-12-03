---
name: producir-stories
description: Producir stories de Instagram de Bola Perdida (1080×1920) para el banco reutilizable o para la semana (apoyo de un reel/carrusel, semanales, preguntas, app, «por si te lo perdiste») y registrarlas en la biblioteca. Úsala para «banco de stories», «stories de la semana» o una story concreta.
argument-hint: "[tipo o tema: apoyo, semanal, pregunta, app, recycle]"
---

# Producir stories

## 0. Leer antes
`brand/carousels-stories.md` (Stories), `brand/calendar.md` (qué story va cada día), `learnings.md`, `library/README.md` (qué hay ya: no repetir), `tools/carousel/README.md`. Ejemplo completo: `posts/2026-12-03-banco-stories/`.

## 1. Qué producir
- Primero mira la biblioteca: `python3 tools/library.py list --type story`. Solo se produce lo que falta.
- Si el dueño no ha concretado: **3–4 opciones** con su texto, la recomendada primero, en pregunta de opción múltiple.
- Rama `stories/<AAAA-MM-DD>-<slug>`; carpeta `posts/<fecha>-<slug>/` con `brief.md` (tipo stories, texto de cada frame, uso, cuándo) y `slides.json` con `"format": "story"`.
- OK del dueño al texto antes de renderizar.

## 2. Reglas
- **1080×1920**, libres los 250 px de arriba y los 340 de abajo (lo respeta la plantilla).
- **Nunca llevan texto de post** (caption).
- Se publican por API, que **no permite stickers** (enlace, encuesta, pregunta): el propio frame dice «Enlace en la bio» o pide respuesta («respóndenos con el número»). En el brief, si quieres, anota qué sticker iría si el dueño la sube a mano.
- Usos (`use` en la biblioteca): `support` (apoyo de un feed, 30 min después, desde su portada: «Nuevo reel/carrusel»), `weekly` (viernes «¿Juegas este finde?» / «¿Plan para el sábado?» + app), `question` (sáb/dom/lunes), `recycle` («Por si te lo perdiste 👀», layout `recycle` con la portada del post), `app` (cómo funciona; evergreen).
- Humor reconociblemente golfista (nada de chistes genéricos tipo «el viento»); preguntas que dudan de uno mismo, no del compañero; «3+» en vez de «3 O MÁS».
- Foto: prompts de ChatGPT pegados en el chat, sin texto ni logos, caras en la mitad de abajo y **nunca tapadas por el titular**. Pantallas de la app: enteras, en proporción de móvil real.
- Copy de las semanales: distinto cada semana.
- Evergreen (♻️): las que se pueden repetir cada ~4 semanas llevan `"evergreen": true`.

## 3. Render
`node tools/carousel/render.js posts/<slug>/slides.json` → `output/NN.png` + `contact-sheet.jpg` (solo para revisar). Story en vídeo (p. ej. 15 s de un reel para «Por si te lo perdiste»): recorte con ffmpeg a 1080×1920.

## 4. Registrar
Cuando el dueño apruebe: **cada story por separado** en la biblioteca (`/cerrar-pieza` §2a, con `use`, `evergreen` y, si es de apoyo, `for`). Destacadas (Cómo funciona, Liga, Modalidades, FAQ): anota en el brief cuáles valen; las añade el dueño en la app (opcional).
