# Feedback: El rey de su grupo

## v1 (2026-12-02): build check (Claude)
- VO: `eleven_v4`, stability 0.3, Martin Osborne, tagged script `assets/vo-takes/script-v1.txt` (24.2 s raw, 64 words) + 0.3 s pause before «¡y haz de cada partida un torneo!».
- Video 25.8 s, 1080×1920, 30 fps, H.264 + AAC; −16.0 LUFS integrated, peak −4.3 dBFS.
- Cuts land in VO pauses (2.6, 4.4, 8.85 s checked against detected silences); others on word boundaries.
- On-screen titles «INVICTO DESDE 2019» (0–2.6 s) and «PUESTO 47» (from «cuarenta», 12.4 s). Captions are off while a title repeats the same words (no «DOS MIL DIECINUEVE» / «CUARENTA Y SIETE» duplicates) and on the end card.
- App: Clasificación (Liga) on «hasta que se apuntó a la liga…», tarjeta (recibe 1 golpe) on «compite con tu hándicap», En racha on «golfistas de toda España»; full-bleed with caption band.
- Length 25.8 s: longer than the ~20 s target (the VO alone is 24 s). If the owner wants it shorter, cut «Mismo campo, mismas apuestas… el mismo trofeo de plástico» (−4.4 s) or the «Compite…» line (−3.2 s).
- `tools/build_reel.py` gained per-shot `crop` (collage quadrants), `cap_y` and `title`.

### Owner feedback on v1
- 2026-12-02: «Everything is ok, but the audio has small interruptions».
- Cause (measured): the 0.3 s pause before «¡y haz…» was inserted at 22.04 s, 15 ms after the «y» had started → a fragment of the word, a hard cut to silence, then the rest of the word (hard edges at 22.045 / 22.33 s). The raw ElevenLabs take itself has no hard edges.

## v2 (2026-12-02)
- `tools/build_reel.py`: each `vo_pauses` point now snaps to the quietest 20 ms within ±0.2 s and gets 10 ms fades either side (applies to all future reels). Here: 22.04 → 21.98 s.
- Check: no hard onsets/offsets anywhere; the speech envelope matches the raw take frame by frame (0 frames off by > 6 dB); −16.0 LUFS. Picture unchanged.

### Owner feedback on v2
- 2026-12-02: «me gusta», but we're wasting a social feature: screens with players should show **profile photos**, not only initials (e.g. the ranking).

## v3 (2026-12-02)
- Re-shot all app screenshots from the real app (golf-league demo build) with photos for javi, ana, luis, pepe (AI faces from this reel: the protagonist is «javi (tú)», his new partners are ana, luis and pepe). Procedure: `tools/app-screens.md`. All `brand/app-screens/` updated.
- Reel: «Compite con tu hándicap» now plays on the round result (Jugadores 4/4 with photos, points and «1.º · 100 de liga») instead of the scorecard (which has no faces). Liga and En racha podiums now show faces.
- Audio identical to v2.

## Final with music (owner's CapCut export, 2026-12-02)
- Owner's export kept as `output/el-rey-de-su-grupo-capcut-original.mov` (HEVC, 25.82 s). Picture = v3 (frame diff ~1.5 %), no black frames at the end.
- Check (speech band, windows where the voice is within 15 dB of its peak): VO over music **median 13.2 dB but 49/154 windows under 10 dB**, worst in the hook (median 9.7 dB, 27/51 under 10 dB: the music's hits at 0–3 s sit on «¡Invicto desde 2019!»). CTA 8/21 under.
- Re-ducked by Claude with the new `tools/duck_music.py` (VO subtracted from the mix → music side-chained by the voice + −5 dB during the hook): median 23.3 dB, p10 12.9 dB, 9/154 windows under 10 dB (syllable edges only). Music back to full level after the voice ends (24.7 s). −14.7 LUFS. → `output/el-rey-de-su-grupo-final.mov`.
- 2026-12-02: Owner approved the re-ducked final (`output/el-rey-de-su-grupo-final.mov`). Publication slot: Monday planning meeting.
- 2026-12-02: Owner validated the publishing copy (`post.md`).
