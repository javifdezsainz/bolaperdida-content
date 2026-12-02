# Feedback: ¿Cuántos has hecho?

## v1 (2026-12-02): build check (Claude)
- VO: `eleven_v4`, stability 0.3, Martin Osborne, `assets/vo-takes/script-v1.txt` (21.2 s raw, 56 words) + pauses 0.25 s before «Crea tu cuenta» and 0.3 s before «¡y haz…» (snapped to 16.215 / 18.857 s, faded: no hard edges added; the only hard onsets are the raw take's own word onsets after silence).
- Video 22.7 s, 1080×1920, 30 fps, H.264 + AAC.
- Titles: «¿CUÁNTOS HAS HECHO?» (0–1.42 s) → «UN 4» (lime 4) on «Un cuatro»; «EN ROJO» (red #E5484D) on «¡sale en rojo!». Captions off while a title says the same, and on the end card.
- Bunker: wide explosion, then snap zoom to the ball (ends at y ≈ 73 %, above the UI zone) with captions raised to y 700.
- App: Jugadores (marcador: ana) on «tu tarjeta también la apunta tu marcador», red scorecard (Diferencia: tu marcador anotó 5) on «Y si no coincide…», result with photos on «Compite con tu hándicap».
- `tools/build_reel.py`: `title` can now be a list, with `until` and an `accent` colour.

### Owner feedback on v1
- 2026-12-02: it's a conversation, so one voice for everything sounds strange → a woman's voice for Ana. Owner picked **Marta** (ElevenLabs `F0l0zg5A8H7I6s7HBQb9`, "Warm & Clear", Spain) for Ana and **Gaspar** (`nMvZRihyU408YNgNXHuX`, "Raspy, Grumpy Spanish Man", Spain) for him; narrator stays Martin Osborne.

## v2 (2026-12-02)
- Dialogue: Ana «¿Cuántos has hecho?» · Gaspar «Un cuatro.» · Ana «Un cuatro… ¿sin contar el del búnker?» · Gaspar «Era un swing de práctica.» · narrator from «Pero en Bola Perdida…» unchanged.
- Each line generated separately (`assets/vo-takes/v2/`), each normalised to −16 LUFS, Gaspar +5.5–6 dB and Ana's first line +3.5 dB to match (speech medians now −20.6 to −24.6 dB), stitched with 0.15–0.35 s gaps → `assets/voiceover.mp3` + merged `.words.json`.
- Pauses 0.25 s before «Crea tu cuenta», 0.3 s before «¡y haz…» (clean fades). Video 23.1 s, −15.7 LUFS. Shots retimed to the new VO.

### Owner feedback on v2
- 2026-12-02: «búnker se pronuncia bánker».

## v3 (2026-12-02)
- Ana's line regenerated with «bánker» in the TTS text; caption word kept as «BÚNKER». Same timing (offsets unchanged), rest identical to v2. Pronunciation note added to `brand/voice.md`.

## Final with music (owner's CapCut export, 2026-12-02)
- Owner's export kept as `output/cuantos-has-hecho-capcut-original.mov` (HEVC, 23.1 s). Picture = v3 (SSIM 0.998), no black frames at the end.
- Check (speech band): VO over music median 15.0 dB, p10 6.9 dB, **31/140 windows under 10 dB** (hook, the app part 10–12.4 s and the CTA 17.4–21.2 s).
- Re-ducked with `tools/duck_music.py fix` → median 24.1 dB, p10 16.1 dB, 4/140 under 10 dB (syllable edges only). −15.0 LUFS. → `output/cuantos-has-hecho-final.mov`.
- 2026-12-02: Owner approved the re-ducked final. Ready for Monday's plan.
