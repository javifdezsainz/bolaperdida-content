# Feedback: La gran evasión (título de trabajo)

## v1 (2026-12-28)
- `output/la-gran-evasion-v1.mp4`: 34,3 s, 1080×1920, 30 fps, −16,2 LUFS, solo voz (la música la pone el owner en CapCut).
- Voces: narrador Martin Osborne (×1,07), Raúl Pepe Joker, Inés Maite. Dos tomas por frase en `assets/vo-takes/` (a/b); se usa la «a» salvo en la 10 («b»). Los susurros van 2 dB por debajo.
- Para rehacer: `assets/stitch_vo.py` → `assets/make_timeline.py` → `tools/build_reel.py timeline.json`.
- Encuadres: imagen 2 recortada sin la linterna; la ardilla se descubre en «con un sand wedge»; en la app se señalan el 3/4 y «Proponer partida».
- Revisado en fotogramas y por medición del audio, no de oído: Claude no puede escuchar las tomas.
- Pendiente: OK del owner al vídeo y al texto de `post.md`.

## v2 y música (2026-12-28)
- Owner sobre la v1: «The only change you have to do is that it says “bola pérdida” instead of “bola perdida”». Adjunta su export de CapCut con música (`output/la-gran-evasion-capcut-original.mp4`, 720×1280). «The only change» se toma como OK al resto del vídeo y al texto.
- Frase 08: se cambia a la toma «b» (en la «a» el tono y la fuerza caían en «per»; en la «b» suben en «di»).
- Frase 09: nueva toma «c», escrita «bola perdída punto es» para forzar el acento (el subtítulo no sale en el end card).
- `output/la-gran-evasion-v2.mp4`: solo voz, mismos tiempos que la v1, alargada a 34,5 s como el export.
- `output/la-gran-evasion-final.mp4`: 1080×1920, v2 + música del owner (`duck_music.py swap`). Voz sobre música: mediana 14,4 → 23,2 dB; ventanas < 10 dB: 45/158 → 15/161. Sin negros. La voz antigua no queda debajo.
- Pendiente: que el owner confirme de oído «Bola Perdida» (0:21) y «bolaperdida punto es» (0:26). Si vale, anotar la pronunciación en `brand/voice.md`.
