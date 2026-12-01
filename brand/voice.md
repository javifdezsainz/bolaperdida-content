# Voiceover settings (ElevenLabs)

> The API key is NOT stored here. It's a network secret in the cloud environment.

- Default voice name: **Martin Osborne** (ElevenLabs voice library)
- Voice ID: `D7dkYvH17OKLgp4SLulf` ("Martin Osborne - Polished and Energetic", professional, es)
- Model: **`eleven_v4`** (since 2026-12-01; owner found `eleven_multilingual_v2` flat, with no call to action). v4 has no speed/style settings and no SSML `<break>`; delivery is steered with inline audio tags in brackets, e.g. `[excited]`, `[sarcastic]`, `[exasperated]`, `[deadpan]`, `[enthusiastic]`. Tags are not spoken; `tools/tts.py` keeps them out of the captions.
- Language: Spanish (Spain)
- Stability **0.3** / similarity 0.8 (v4). Reel 1 compared 0.0 / 0.3 / 0.5: 0.0 ran sections together with no breath; 0.3 had the most regular pauses. Old v2 settings (stability 0.45, style 0.35, speed 1.05) kept in `tools/tts.py` as LEGACY_V2.
- Script tips: no colon after a name that must flow («Grupo Los Severianos», not «Grupo: Los Severianos», which left an odd pause); «¡…!» on the punchlines and CTA; one tag per beat. Extra silence for a beat (e.g. before the closing line) goes in at edit time via `vo_pauses` in the timeline.
- Speed / pacing notes: TODO
- Pronunciation notes: write the web as «bolaperdida punto es» in the voiceover text.
- Generate with: `python3 tools/tts.py "texto" reels/<slug>/assets/voiceover` → `.mp3` + `.words.json` (word timestamps for captions).
