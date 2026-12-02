# Feedback: ¿Cuántos has hecho?

## v1 (2026-12-02): build check (Claude)
- VO: `eleven_v4`, stability 0.3, Martin Osborne, `assets/vo-takes/script-v1.txt` (21.2 s raw, 56 words) + pauses 0.25 s before «Crea tu cuenta» and 0.3 s before «¡y haz…» (snapped to 16.215 / 18.857 s, faded: no hard edges added; the only hard onsets are the raw take's own word onsets after silence).
- Video 22.7 s, 1080×1920, 30 fps, H.264 + AAC.
- Titles: «¿CUÁNTOS HAS HECHO?» (0–1.42 s) → «UN 4» (lime 4) on «Un cuatro»; «EN ROJO» (red #E5484D) on «¡sale en rojo!». Captions off while a title says the same, and on the end card.
- Bunker: wide explosion, then snap zoom to the ball (ends at y ≈ 73 %, above the UI zone) with captions raised to y 700.
- App: Jugadores (marcador: ana) on «tu tarjeta también la apunta tu marcador», red scorecard (Diferencia: tu marcador anotó 5) on «Y si no coincide…», result with photos on «Compite con tu hándicap».
- `tools/build_reel.py`: `title` can now be a list, with `until` and an `accent` colour.
