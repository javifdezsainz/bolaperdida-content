---
name: producir-reel
description: Producir un reel de Bola Perdida de la idea al vídeo final registrado en la biblioteca (opciones, brief, prompts de imagen, voz ElevenLabs, montaje, subtítulos, música, texto del post). Úsala cuando el dueño pida un reel nuevo o seguir con uno («reel 5», «/producir-reel R8»).
argument-hint: "[id de la idea o tema]"
---

# Producir un reel

## 0. Leer antes
`brand/guidelines.md` (§4 voz, §6 identidad, §7 formato, §9 derechos), `brand/voice.md`, `brand/captions.md`, `brand/references.md`, `learnings.md` (entero: manda sobre lo general), `ideas/README.md`. Si es un sketch: `ideas/formato-b-sketch.md`. Si la pieza ya existe: su carpeta `reels/<fecha>-<slug>/` (brief, feedback, post).

## 1. Elegir qué reel
- Si el dueño no ha dicho cuál: propón **3–4 opciones** (de `python3 tools/ideas.py list --type reel --status idea`/`approved` + alguna nueva), cada una con gancho y 3–4 golpes del guion, la recomendada primero, en una **pregunta de opción múltiple**. No empieces por el siguiente número sin preguntar.
- Pon la idea en marcha: `python3 tools/ideas.py set <id> status="in production" folder=reels/<AAAA-MM-DD>-<slug>` (si es nueva, `ideas.py add` primero: rechaza duplicados).
- Rama: crea y sube `reel/<AAAA-MM-DD>-<slug>` y trabaja ahí (no en `claude/…`). Una rama por pieza.

## 2. Brief (confirmar antes de producir)
`reels/<fecha>-<slug>/brief.md` desde `reels/_template/brief.md`: concepto, gancho, guion con tiempos, plano a plano, texto en pantalla, voces, assets, texto del post. Pide el OK al dueño del gancho y el guion (salvo que haya dicho que vaya en autónomo).

Reglas del guion:
- Humor **reconociblemente golfista** (bánker, swing de práctica, bola perdida, marcador, tee del 1…), reímos **con** el amateur, nunca de él. Español de España, tú/vosotros.
- Formato de la casa (A): gancho con persona + emoción en el primer plano y pregunta o remate en 1–2 s → 2–4 escenas que escalan → giro «…con Bola Perdida» → pantallas reales de la app → tarjeta final con «Crea tu cuenta gratis en bolaperdida.es» → imagen final de gente celebrando con «¡Y haz de cada partida un torneo!». CTA corto.
- Formato B (piloto, `ideas/formato-b-sketch.md`): diálogo corto entre personajes, silencios con música, sin narrador. Solo si el dueño lo pide o elige.
- El remate de la app, **amable y llano**: nunca acusador ni con juegos de palabras. Un dicho conocido con buen rollo funciona.
- Duración: **la pide la idea** (no hay una fija); tan corto como permita el chiste. Los datos dicen que la gente se va a los 3–8 s y que los largos se distribuyen menos: llega antes a la app. Máx ~45 s.
- Texto del gancho en pantalla: solo si se entiende solo y **no repite** la VO; si no, los subtítulos son el gancho.
- Una «O» junto a un número en mayúsculas condensadas se lee como cero: «3+».
- Siempre toda España, nunca solo Madrid. Siempre GRATIS.

## 3. Imágenes (el dueño las genera en ChatGPT)
- Escenas del gancho = **secuencia de imágenes fijas** fotorrealistas (no vídeo), mismo personaje en 3–5, campo de golf en España, luz nublada o dorada.
- Reparto variado y **más joven** (protagonista ~30, compañeros 25–38), nunca parecido a una persona real; sin logos ni nombres de clubes reales; sin leyendas reales (si hace falta una, genérica).
- **Pega los prompts en el chat**, un bloque por imagen listo para copiar (además de en el brief).
- Si las imágenes que manda el dueño no aparecen en disco, no se las vuelvas a pedir: sácalas del transcript (`~/.claude/projects/<proyecto>/<sesión>.jsonl`, `"media_type":"image/jpeg","data":"…"` en base64).

## 4. Voz (ElevenLabs, `brand/voice.md`)
- `python3 tools/tts.py "<texto con etiquetas>" reels/<slug>/assets/voiceover` → `.mp3` + `.words.json`. Por defecto Martin Osborne, `eleven_v4`, estabilidad 0.3.
- Lectura **actuada**, nunca plana: etiquetas en inglés entre corchetes antes de cada golpe (`[euphoric]`, `[deadpan]`, `[sighs]`…), MAYÚSCULAS y «…» para énfasis, «¡…!» en remates y CTA.
- Diálogos: una voz por personaje (Marta `F0l0zg5A8H7I6s7HBQb9`, Gaspar `nMvZRihyU408YNgNXHuX` +~5 dB), Martin de narrador; cada frase por separado con `--voice`, normalizar y unir.
- Escribe «bolaperdida punto es» y «bánker» (y devuelve «búnker» en el `.words.json` para los subtítulos). Sin dos puntos tras un nombre que debe fluir.
- Pausas: `vo_pauses` en el timeline (nunca dentro de una palabra; tras editar la VO, escucha que no haya cortes).

## 5. Montaje (`tools/build_reel.py`, ver su docstring)
- `reels/<slug>/timeline.json` → `python3 tools/build_reel.py reels/<slug>/timeline.json`. 1080×1920, 30 fps, H.264 + AAC.
- Pantallas de la app: capturas reales de `brand/app-screens/` (datos demo; mejor las que tienen fotos de jugadores), **a sangre en proporción iPhone**, plano estático (sin mini scrolls), resaltando lo que dice la VO con `"spot"`, subtítulos sobre banda oscura (`"band": true`), nunca encima del texto de la app. Para capturas nuevas: `tools/app-screens.md`.
- Parodias de chat: `tools/chat-screen/` (WhatsApp en iPhone reconocible, sin logo ni nombre).
- Subtítulos quemados: mayúsculas condensadas blancas, 2–4 palabras, palabra activa en **caja lima `#C8F25A` con texto verde `#0B3D2E`**.
- Zonas seguras: nada en los 250 px de arriba, por debajo de y 1520 ni en la columna derecha (x > 900 desde y 1000). Tarjeta final `tools/end-card/` (nítida ≥ 2 s). Sin negros al final (el reel hace bucle). En planos de reacción, encuadra a quien habla desde el primer fotograma.
- Logo: solo el oficial (`brand/logo/emblem*.svg`), nunca modificado.
- Hoja de contactos y vista previa al dueño; feedback por versión en `feedback.md`.

## 6. Música
Claude entrega la versión **solo voz**; el dueño pone la música en CapCut (consejo: música al 20–30 %). Con cada export de CapCut: `python3 tools/duck_music.py check <capcut.mov> <solo-voz.mp4>`; si la voz no queda ≥ 10 dB por encima (sobre todo en el gancho y el CTA): `fix` (con `--music-db -8` si la música entera está alta). Solo música con licencia o de la biblioteca de la plataforma.

## 7. Texto del post (`post.md`)
Desde `reels/_template/post.md`, siguiendo `brand/captions.md`: gancho con emoji + MAYÚSCULAS, 2–5 líneas que siguen el chiste (no lo repiten), línea de valor, **un** CTA, «Cada partida, un torneo.», 3–5 hashtags en español; versión TikTok; portada; enlace con UTM `bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=<slug>`. El dueño aprueba el texto **junto con** el vídeo.

## 8. Cerrar
Cuando el dueño apruebe vídeo y texto: `/cerrar-pieza`.
