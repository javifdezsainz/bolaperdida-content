# Feedback: El grupo de WhatsApp

## v1 (2026-12-01): VO/video integration check (Claude)
Checked by measurement and frame sampling (Claude can't listen to the audio).

| Check | Result |
|---|---|
| Streams | 1080×1920, 30 fps, H.264 + AAC stereo 48 kHz; video and audio both start at 0.000 s and last 33.600 s |
| Sync (speech onsets detected in the final MP4 vs ElevenLabs timestamps) | Lunes 2.38→2.38 · Martes 4.87→4.85 · yo 5.83→5.83 · Miércoles 7.59→7.59 · Viernes 12.25→12.26 · Con 18.17→18.22 · Crea 26.42→26.48 · Haz 29.42→29.46 s. Difference ≤ 0.09 s (under 3 frames), no drift over 30 s |
| Cuts | All 15 cuts fall between words; 14 land in a pause of the VO (0.2–0.55 s). The only mid-phrase cut is 19.40 s («propones │ la partida»), on a word boundary |
| Picture ↔ line | Each line plays on its own shot: «Lunes: ¿golf el sábado?» on Monday photo + Monday chat; «yo a las nueve no puedo» on the Tuesday chat; «Jueves: tengo una comunión» on the Thursday photo + chat; «sesenta y tres mensajes» on the Friday chat; «estás tú solo» on the Saturday tee; «propones / se apuntan» on Proponer partida / Jugadores 3/4; «sin encuestas» on the new group; CTA on the end card |
| Captions | Sampled at the midpoint of all 63 words before the end card: the highlighted word matches the spoken word every time (except 20 ms words like «a», which no viewer can see). A gap at 19.9–23.2 s was found and fixed before delivery |
| Loudness | −16.6 LUFS integrated, true peak −1.4 dBFS, LRA 2.6 LU: leaves headroom for the owner's music in CapCut |
| Pauses | Longest pause in the VO 0.56 s (no dead air). VO ends at 31.3 s; sharp end card held 2.3 s |
| Length | 33.6 s: over the 22–30 s target (within the 45 s max) |

### Owner feedback on v1
1. Voice lacks emphasis/impact, no call to action; were we on Eleven v4? → **No, v1 used `eleven_multilingual_v2`.** Switched to `eleven_v4` with audio tags.
2. Odd pause between «Grupo» and «Los Severianos» → colon removed from the script; the acoustic pause is now gone (0.08 s between words in the alignment, no silence detected).
3. Screenshots must keep the iPhone proportion even if Instagram covers part → full-bleed screens + caption band. Saved in `learnings.md`.
4. Celebration photo goes last, with «y haz de cada partida un torneo».
5. Cut «Sin encuestas. Sin audios de cuatro minutos.»
6. New ending: lonely tee → app → Bola Perdida end card with «crea tu cuenta gratis» → celebration photo with the closing line.

## v2 (2026-12-01)
- VO: `eleven_v4`, stability 0.3, tagged script (`assets/vo-takes/script-v2.txt`). 3 takes in `assets/vo-takes/` (0.0 / 0.3 / 0.5; v1 kept for comparison). Measured against v1: pitch range +36 % (24.5 vs 18 semitones, p5–p95), pitch spread 7.2 vs 6.2 st, pace 2.7 vs 2.4 words/s. No tag was read aloud (first word at 0.08 s; every tag sits in a 0.24–0.28 s pause); the words match the script exactly.
- +0.35 s silence inserted before «¡Y haz de cada partida un torneo!» so the cut to the final photo has a beat.
- Length 28.5 s (VO ends 26.5 s, final photo held 2 s). In the 22–30 s target.
- Check: video and audio both start at 0 and last 28.5 s; −16.3 LUFS integrated; all 15 cuts on word boundaries, 13 in VO pauses (only «Con Bola Perdida │ propones» and «Martes: │ yo» cut between words); speech onsets within 0.04–0.14 s of the timestamps (v4 timestamps are quantised to ~0.04 s), no drift. Captions regrouped so no chunk ends on «de/un/la» («DE CADA PARTIDA | UN TORNEO»).

### Owner feedback on v2
- 2026-12-01: «Está perfecto». **Approved.** Owner adds music in CapCut and posts.

## Final with music (owner, 2026-12-01)
- Owner's CapCut export checked: music too close to the voice in the CTA (+3.5…+5.5 dB) and 0.53 s of black at the end. Claude offered mix B (music −9 dB under the voice, tail trimmed). **Owner chose B** → `output/el-grupo-de-whatsapp-final.mov`. Original kept as `output/el-grupo-de-whatsapp-capcut-original.mov`.
