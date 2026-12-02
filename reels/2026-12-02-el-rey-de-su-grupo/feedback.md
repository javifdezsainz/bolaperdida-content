# Feedback: El rey de su grupo

## v1 (2026-12-02): build check (Claude)
- VO: `eleven_v4`, stability 0.3, Martin Osborne, tagged script `assets/vo-takes/script-v1.txt` (24.2 s raw, 64 words) + 0.3 s pause before «¡y haz de cada partida un torneo!».
- Video 25.8 s, 1080×1920, 30 fps, H.264 + AAC; −16.0 LUFS integrated, peak −4.3 dBFS.
- Cuts land in VO pauses (2.6, 4.4, 8.85 s checked against detected silences); others on word boundaries.
- On-screen titles «INVICTO DESDE 2019» (0–2.6 s) and «PUESTO 47» (from «cuarenta», 12.4 s). Captions are off while a title repeats the same words (no «DOS MIL DIECINUEVE» / «CUARENTA Y SIETE» duplicates) and on the end card.
- App: Clasificación (Liga) on «hasta que se apuntó a la liga…», tarjeta (recibe 1 golpe) on «compite con tu hándicap», En racha on «golfistas de toda España»; full-bleed with caption band.
- Length 25.8 s: longer than the ~20 s target (the VO alone is 24 s). If the owner wants it shorter, cut «Mismo campo, mismas apuestas… el mismo trofeo de plástico» (−4.4 s) or the «Compite…» line (−3.2 s).
- `tools/build_reel.py` gained per-shot `crop` (collage quadrants), `cap_y` and `title`.
