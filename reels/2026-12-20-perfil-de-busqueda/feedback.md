# Feedback: Perfil de búsqueda

## v1 (2026-12-20)
- `output/perfil-de-busqueda-v1.mp4`, 28.1 s, 1080×1920, 30 fps, voice only. First reel in **3D family-animation style** (style test).
- 0–11.4 s: mock «busco compañero» app (generic look, no real app's name, logo, colours or icons), rendered by `tools/make_cards.py` into `assets/cards/` (frames are git-ignored: re-run the script to rebuild them) and played with the new `"frames"` shot type in `tools/build_reel.py`. Rubén's card + «BUSCO» list → Lucía ✕ (swipe left) → Toni: «pro» photo flips to the lake photo on «el de verdad» → ✕ → Irene ♥ (swipe right) → «¡ES UN MATCH!». Dark caption band over the light app background.
- 11.4–15.1 s first tee; 15.1–21.85 s real app (Partidas abiertas, then Jugadores 3/4); end card; terrace with 0.35 s beat before «¡y haz de cada partida un torneo!».
- Images: second batch (owner restarted generation); Nike-like swoosh removed from Toni's glove in 3b.
- Owner feedback on v1:
  1. «A Toni no se le ve que está recogiendo bolas porque sale cortado, se le descarta muy rápido y no se entiende por qué.»
  2. «Está muy acelerado desde "que su hándicap sea el de verdad" hasta "es un match". En décimas de segundo es un match.»
  3. «Cambia el corazón por un check.»

## v2 (2026-12-20)
- `output/perfil-de-busqueda-v2.mp4`, 30.4 s.
- 2.3 s of silence inserted in the VO after «…el de verdad» (`vo_pauses` [9.78, 2.3]): Toni's lake photo now stays ~2 s and **pans from his caught-out grin down to the soaked trousers, the ball retriever and the bucket of balls** before the ✕ (10.3 s); Irene holds ~1.35 s with a **green ✓** (instead of ♥) at 11.35 s, swipes right, and «¡ES UN MATCH!» lands with the VO at 12.25 s.
- Everything after shifts +2.3 s (first tee 13.8, app 17.4–24.15, end card, terrace to 30.4).
- Owner feedback: (pending)
