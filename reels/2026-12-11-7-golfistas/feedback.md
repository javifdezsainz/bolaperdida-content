# Feedback: Los 7 golfistas

## v1 (2026-12-11)
- `output/7-golfistas-v1.mp4`, 44.6 s, 1080×1920, 30 fps. `timeline.json` + `assemble_vo.py` (narrator Martin Osborne; Dani = él, Marta = Ana, Bernat = polo negro for types 4 and 6; Antonio unused after image 6 came out with polo negro).
- House format A: word-by-word lime captions; type label «N/7 · …» just above the captions (`label_y` 1180, new option in `build_reel.py`) so it never covers faces.
- App: `partidas.webp` with the spot on an open round «3/4 jugadores · Propuesta» on «juegas con todos ellos».
- Known: 44.6 s is above the 22–30 s target (narrator's close alone ~14 s); in 6/7 the ball sits low (near the bottom UI). Closing image is reel 4's celebration (different woman from Ana).

### Owner feedback on v1 (2026-12-11)
- «Esta me la das, ¿no?» sounded canned (Bernat) → owner picked **Antonio** from 4 options (Tony, Tony v3, Carlos, Antonio).
- The «N/7 · TIPO» tags looked too plain; drop the «/7», keep only the number.

## v2 (2026-12-11)
- Polo negro now voiced by **Antonio** in both lines (commentator regenerated, «Esta me la das» = casting take) so he has one voice.
- New `tag` style in `build_reel.py`: big lime number (Barlow 800, 240 px, dark outline) + type name in white caps beside it, block centred at y 1150 (above the captions). No «/7».
- Same timing, 44.6 s. `output/7-golfistas-v2.mp4`.
