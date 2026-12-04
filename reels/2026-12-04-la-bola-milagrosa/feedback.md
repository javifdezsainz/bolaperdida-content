# Feedback: La bola milagrosa

## v1 (2026-12-04)
- `output/la-bola-milagrosa-v1.mp4`, 40.6 s, 1080×1920, 30 fps, −15.7 LUFS. Built with `tools/build_reel.py` (`timeline.json`); VO assembled with `assemble_vo.py` (Dani / Marta / Martin Osborne, each take normalised to −16 LUFS and placed by its first word).
- Format B: film-style subtitles (new `subs` option in `build_reel.py`), ticking stopwatch 2:51 → 3:00 blinking red (new `timer` option), no hook title.
- App: `tarjeta.webp` with the spot on «– no jugado» when the narrator says «recoges».
- Known compromises: in img 9 the ball sits at y ≈ 1540 (edge of the bottom UI); img 8/10 caps touch the top 250 px.

### Music cue sheet (for CapCut)
| Time | Music |
|---|---|
| 0–4.6 s | Light tension, low (dialogue on top) |
| 4.6–10.1 s | **Suspense** (he's alone, hand in the pocket, the ball drops) |
| 10.1–15.2 s | **Epic swell** («¡AQUÍ ESTÁ!» + the miracle ball) |
| 15.2 s | **Hard cut to silence** (Ana's deadpan; no music under «Qué suerte, ¿no?» … «Se habrán borrado.») |
| 28.5–40.6 s | Light upbeat bed under the narrator and end card, ~20–30 % volume |
After the export: `tools/duck_music.py check|fix`.
