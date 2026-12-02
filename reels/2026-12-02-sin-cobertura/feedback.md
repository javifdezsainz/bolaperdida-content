# Feedback: Sin cobertura en el hoyo 12

## Brief (2026-12-02)
- Owner approved hook + script; asked for a **younger cast** (protagonist ~30, partners 25–38). Prompts updated.

## VO v1 (2026-12-02)
- `eleven_v4`, stability 0.3. Narrator Martin Osborne (`vo-takes/a-narrador`, `c-narrador`) + Marta (`b-marta`, «¡Que te toca!»), each loudness-normalised (narrator −16.5, Marta −15 LUFS: she's shouting) and stitched with 0.2 / 0.3 s gaps → `assets/voiceover.mp3` (24.0 s, −16.8 LUFS) + merged `voiceover.words.json`.

## v1 (2026-12-02): build check (Claude)
- 24.6 s, 1080×1920, 30 fps, H.264 + AAC. `timeline.json` → `output/sin-cobertura-v1.mp4` (VO only, no music).
- Cuts on VO pauses: img 1 0–4.4 («HOYO 12 / 0 BARRAS» title, captions only on «Tu primer birdie»), img 2 4.4–8.85 (tilt-up bag → phone; headcover pseudo-lettering blurred in `02-rey-leon-edit.jpg`), img 3 8.85–10.4 (starts ×2.4 on the silhouette on the rock, pulls back to her on «¡Que te toca!»), offline card 10.4–14.55 (banner «Sin conexión · 3 cambios pendientes») and 14.55–16.65 (panned so «guardado en el móvil, sin enviar» sits just above the caption band on «se guarda en el móvil»), «Todo enviado» 16.65–19.05 (on «se envía sola»), end card 19.05–21.99, celebration 21.99–24.6.
- 0.3 s pause before «¡y haz…»: snapped to 21.69 s, which is real silence (21.55–21.70 s, measured; ElevenLabs word times run ~0.1 s late here).
