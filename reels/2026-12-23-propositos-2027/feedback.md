# Feedback: Propósitos 2027

## 2026-12-23
- Owner: las fotos realistas se parecen a los demás anuncios con IA → marionetas de fieltro originales.
- Owner: con marionetas hace falta una voz cómica → casting de 8 voces; elige **Pepe Joker** (protagonista) y **Maite** (Nuria).
- Locución v1: 30,5 s (`output/voz-v1-animatica.mp4`, rótulos provisionales). Narrador a ×1,07 y silencios internos recortados. Pendiente de OK.
- Prueba de habla (`output/prueba-putter-habla.mp4`): «queda bien».
- Imagen 1 v1 (búnker): «un desastre, no es una imagen golfística» → v2 sin swing.
- Imagen 1 v2: «el jugador y la bola no están en el mismo plano… estas marionetas no tienen pies» → v3 con la bola a la altura de la cara.
- Imagen 6 (brindis): ChatGPT la bloquea dos veces por parecido con contenido de terceros, también en versión solo manos → se cierra con la celebración.

## v1 (2026-12-23)
- `output/propositos-2027-v1.mp4`: 31,0 s, 1080×1920, 30 fps, −16,2 LUFS, solo voz (la música la pone el owner en CapCut).
- Marionetas que hablan (`talk` en `build_reel.py`), rótulos con placa verde y sello ✗/✓ (`stamp`), confeti de marca (`confetti`).
- Subtítulos dentro de la zona segura; imagen 4 con cielo ampliado arriba e imagen 5 subida 130 px en el cierre.
- Pendiente: OK del owner al vídeo y al texto de `post.md`; aviso de parecido de ChatGPT comunicado (decide el owner).
- Owner sobre la v1: «no se entiende lo de Triple Bogey… estaría bien tener imágenes como una lista que se van tachando los propósitos para darle más contexto».

## v2 (2026-12-23)
- `output/propositos-2027-v2.mp4`: 32,3 s, −16,1 LUFS, solo voz.
- «Triple bogey» → «ocho golpes» / «¡OTRO OCHO!» (nuevas tomas 01 y 07).
- Lista manuscrita que se subraya y se tacha (`list` en `build_reel.py`, fuente Caveat Brush, OFL). Sustituye a los rótulos con número y sello.
- 2026-12-23 · **Owner: «Apruebo vídeo y texto»** (v2). Conocía el aviso de parecido de ChatGPT. Siguiente: export con música → `duck_music.py check` → `ready`.

## Música de CapCut (2026-12-23)
- `output/propositos-2027-capcut-original.mov`: imagen igual a la v2; voz sobre música mediana 13,1 dB, 40/167 ventanas < 10 dB; 0,1 s en negro al final.
- `duck_music.py fix --hook-end 4.4` → `output/propositos-2027-final.mov`: mediana 22,8 dB, 5/167 < 10 dB; sin negro al final. Enviada al owner.
- 2026-12-23 · **Owner: «Para el plan del lunes»** → `ready` en la biblioteca; proponer jue 31 dic 13:30.
