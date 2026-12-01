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

### Owner feedback
- (pending)
