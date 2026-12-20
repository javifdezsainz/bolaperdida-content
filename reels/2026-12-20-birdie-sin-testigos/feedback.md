# Feedback: Birdie sin testigos

## v1 (2026-12-20)
- `output/birdie-sin-testigos-v1.mp4`, 24.9 s, 1080×1920, 30 fps, −16 LUFS, voice only.
- VO: 4 takes (Martin Osborne / Dani / Marta), each gain-matched to −16 LUFS and stitched sample-exact (a first `loudnorm`+`apad` concat drifted the captions by up to 0.4 s); Marta's «Ya…» timing fixed by hand (ElevenLabs aligned it 0.45 s late); 0.35 s beat before «¡y haz de cada partida un torneo!».
- Image 5: Nike swooshes on two pairs of shoes removed (`assets/hook/05-celebracion-edit.jpg`).
- App: `assets/app/partidas-abiertas.png` = the real Partidas screen (`brand/app-screens/guia/partidas.webp`) with «Mis próximas partidas» taken out, so «Propuestas abiertas» sits up top (what a new user sees); spot on the open rounds. Then `unirme.webp`, spot on «Jugadores (3/4)» with photos for «y alguien que lo vea».
- Owner feedback: approved as is (sent the CapCut music export straight away).

## CapCut music (2026-12-20)
- Owner sent the CapCut export with music (`output/birdie-sin-testigos-capcut-original.mov`, picture = v1 unchanged). Check: VO over music median 20.0 dB but 4/123 windows < 10 dB (5.0, 15.8, and 22.9 / 23.5 = the closing «un torneo»).
- `duck_music.py fix --hook-end 3.9` → `output/birdie-sin-testigos-final.mov`: median 26 dB, p10 21.4, 1/123 < 10 dB (15.8 s, a gap between words). No black frames at the end.
- 2026-12-20 · **Final approved by the owner** (video + caption) → ready for the Monday plan.
