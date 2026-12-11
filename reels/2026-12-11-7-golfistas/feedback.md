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

## Music (owner's CapCut export, 2026-12-11)
- Owner's export (HEVC .MOV, 44.6 s, 51 MB) = v2 picture (SSIM 0.998, alignment lag 0). Kept re-encoded to H.264 as `output/7-golfistas-capcut-original.mp4` (the 51 MB original would exceed the repo's ~50 MB limit).
- `duck_music.py check`: VO over music median 13.8 dB but 86/252 windows under 10 dB (music too close to the voice in many lines) → `duck_music.py fix --hook-end 4.2 --music-db -4`: median 25.3 dB, 1/252 windows under 10 dB (24.2 s). Re-encoded to H.264 CRF 19: **`output/7-golfistas-final.mp4`** (44.6 s, 20.7 MB).
- 2026-12-11 · Owner approved the final (v2 + own music, re-ducked) and the caption; «para el lunes» → ready for Monday's plan.
