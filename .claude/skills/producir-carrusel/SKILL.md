---
name: producir-carrusel
description: Producir un carrusel de Instagram de Bola Perdida (1080×1350) de la idea a las imágenes finales registradas en la biblioteca, con tools/carousel. Úsala cuando el dueño pida un carrusel nuevo, cambios en uno, o re-renderizar uno existente.
argument-hint: "[id de la idea (C3…) o tema]"
---

# Producir un carrusel

## 0. Leer antes
`brand/carousels-stories.md`, `brand/captions.md`, `brand/guidelines.md` (§4 voz, §6 identidad, §9 derechos), `brand/colors.md`, `learnings.md`, `ideas/README.md`, `tools/carousel/README.md`.

## 1. Elegir y arrancar
- Si el dueño no ha dicho cuál: **3–4 opciones** (portada + esquema de slides), la recomendada primero, en pregunta de opción múltiple.
- `python3 tools/ideas.py set <id> status="in production" folder=posts/<AAAA-MM-DD>-<slug>` (o `ideas.py add` si es nueva).
- Rama `carrusel/<AAAA-MM-DD>-<slug>`.
- `posts/<fecha>-<slug>/brief.md` (tipo carousel, texto de cada slide, prompts de foto, texto del post) → OK del dueño antes de producir.

## 2. Contenido
- **1080×1350**, 5–10 slides. Objetivo: que se guarde y se comparta. Instagram vuelve a enseñar el carrusel desde la slide 2: también tiene que enganchar.
- Portada: un chiste o promesa grande (palabra clave en caja lima), funciona sola. Slides intermedias: una idea, ≤ 25 palabras, numeradas. Final: CTA («Escribe X en comentarios» / «Guárdalo» / «Mándaselo a tu grupo») + logo + «Cada partida, un torneo.» + bolaperdida.es.
- Humor de golfista de verdad; la app como remate **amable y llano**, nunca acusador. Nada de tono de anuncio. Nunca solo Madrid; siempre GRATIS.
- «3+» en vez de «3 O MÁS» (la O parece un cero).

## 3. Imágenes (método híbrido)
- ChatGPT genera **solo la foto**: sin texto ni logos, sin personas reales reconocibles, reparto 25–38 años, vertical (4:5 o 9:16, ≥ 1080 px), con cielo o espacio libre para el titular y las caras en la mitad de abajo. **Pega los prompts en el chat**, un bloque por imagen. Si las imágenes no llegan a disco, sácalas del transcript (ver /producir-reel §3).
- Claude compone todo lo demás con `tools/carousel/` (fuentes reales, logo oficial, formas de la marca). Slides sin foto: 100 % Claude.
- El titular **no tapa caras** (baja la foto con extensión desenfocada si hace falta; `"stack": "top"`).
- Pantallas de la app: capturas reales de `brand/app-screens/` (mejor con fotos de jugadores), **pantalla entera en proporción de móvil real**, nunca un recorte. Chats: `tools/chat-screen` con `"phone": true`.
- Logo: solo el oficial, una línea (lo pone la plantilla). Nunca texto lima sobre blanco.
- Fotos de la landing (`brand/photos/`): solo `grupo.webp` tiene derechos confirmados.

## 4. Render
`posts/<slug>/slides.json` → `node tools/carousel/render.js posts/<slug>/slides.json` (`--only 2,9` para rehacer algunas). Si sale `! slide N`, acorta el texto. Enseña `contact-sheet.jpg` al dueño (no se publica). Feedback por versión en el brief o `feedback.md`.

**Re-renderizar uno existente** (p. ej. para comprobar o cambiar algo): mismo comando sobre su `slides.json`; compara con lo publicado (`compare -metric AE`) antes de sustituir nada.

## 5. Texto del post
`posts/<slug>/post.md` (desde `reels/_template/post.md`, adaptado a carrusel) siguiendo `brand/captions.md`; UTM `utm_medium=carousel`. El dueño lo aprueba junto con las imágenes.

## 6. Cerrar
Cuando el dueño apruebe imágenes y texto: `/cerrar-pieza`. Cadencia orientativa: 1 carrusel por semana (el dueño decide qué se publica).
