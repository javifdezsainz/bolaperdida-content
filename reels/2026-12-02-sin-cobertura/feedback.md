# Feedback: Sin cobertura en el hoyo 12

## Brief (2026-12-02)
- Owner approved hook + script; asked for a **younger cast** (protagonist ~30, partners 25–38). Prompts updated.

## VO v1 (2026-12-02)
- `eleven_v4`, stability 0.3. Narrator Martin Osborne (`vo-takes/a-narrador`, `c-narrador`) + Marta (`b-marta`, «¡Que te toca!»), each loudness-normalised (narrator −16.5, Marta −15 LUFS: she's shouting) and stitched with 0.2 / 0.3 s gaps → `assets/voiceover.mp3` (24.0 s, −16.8 LUFS) + merged `voiceover.words.json`.

## v1 (2026-12-02): build check (Claude)
- 24.6 s, 1080×1920, 30 fps, H.264 + AAC. `timeline.json` → `output/sin-cobertura-v1.mp4` (VO only, no music).
- Cuts on VO pauses: img 1 0–4.4 («HOYO 12 / 0 BARRAS» title, captions only on «Tu primer birdie»), img 2 4.4–8.85 (tilt-up bag → phone; headcover pseudo-lettering blurred in `02-rey-leon-edit.jpg`), img 3 8.85–10.4 (starts ×2.4 on the silhouette on the rock, pulls back to her on «¡Que te toca!»), offline card 10.4–14.55 (banner «Sin conexión · 3 cambios pendientes») and 14.55–16.65 (panned so «guardado en el móvil, sin enviar» sits just above the caption band on «se guarda en el móvil»), «Todo enviado» 16.65–19.05 (on «se envía sola»), end card 19.05–21.99, celebration 21.99–24.6.
- 0.3 s pause before «¡y haz…»: snapped to 21.69 s, which is real silence (21.55–21.70 s, measured; ElevenLabs word times run ~0.1 s late here).

### Owner feedback on v1 (2026-12-02)
1. «HOYO 12 / 0 BARRAS» doesn't make sense → 2. say «0 barras **de cobertura**».
3. On «¡Que te toca!» the zoom-out starts on the other player and she's barely seen.
4. The app screen is good, but show the viewer where to look (shade the rest or zoom).
5. On «se envía» the mini scrolls make it unclear where to look: point at «Todo enviado».

## v2 (2026-12-02)
- VO: first narrator line regenerated: «…y cero barras **de cobertura**» (`vo-takes/a-narrador-v2`); re-stitched (Marta 9.37 s, narrator 10.82 s), everything after shifts +0.42 s. Pause before «¡y haz…» snapped to 22.11 s (silence).
- Title «**0 BARRAS** / DE COBERTURA» (no «HOYO 12»: the VO and captions say it); captions off while the VO says the title.
- Img 3: no zoom-out; framed on her (×1.5→1.62 on her face) for the whole line.
- App screens static (no pans inside a shot) + new `spot` in `tools/build_reel.py`: lime outline on the element, rest dimmed 60 %, gentle zoom capped so the element always fits: banner «Sin conexión · 3 cambios pendientes» (from «con Bola Perdida»), the card «3 · guardado en el móvil, sin enviar» (cut, offset so it sits above the captions), banner «Todo enviado» (on «se envía sola»).
- 25.0 s, −15.8 LUFS.

### Owner feedback on v2 (2026-12-02)
- Remove «0 BARRAS / DE COBERTURA»: redundant with the subtitle.

## v3 (2026-12-02)
- Hook title removed; captions run from the first word («HOYO DOCE» from 0.07 s), so there's still text on screen from frame 1. Everything else = v2. → `output/sin-cobertura-v3.mp4`

## Final with music (owner's CapCut export, 2026-12-02)
- Owner's export kept as `output/sin-cobertura-capcut-original.mov` (HEVC, 25.07 s, −12.6 LUFS). Picture = v3 (frames compared), no black frames.
- Check: VO over music **median 1.6 dB, 123/158 windows under 10 dB**: the music bed itself is loud, not just the hook.
- Standard re-duck (side-chain + −5 dB hook to 4.8 s) only reached median 11.3 dB, 69/158 under. Added `--music-db` to `tools/duck_music.py` (overall music gain before ducking): −8 dB → **median 19.3 dB, p10 10.4 dB, 16/158 under 10 dB** (syllable edges). −14.5 LUFS, peak −2.7 dBFS. → `output/sin-cobertura-final.mov`.
- 2026-12-02: Owner approved the re-ducked final (`output/sin-cobertura-final.mov`) and the publishing copy (`post.md`). Ready for Monday's plan.
