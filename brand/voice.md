# Voiceover settings (ElevenLabs)

> The API key is NOT stored here. It's a network secret in the cloud environment.

- Default voice name: **Martin Osborne** (ElevenLabs voice library)
- Voice ID: `D7dkYvH17OKLgp4SLulf` ("Martin Osborne - Polished and Energetic", professional, es)
- Model: **`eleven_v4`** (since 2026-12-01; owner found `eleven_multilingual_v2` flat, with no call to action). v4 has no speed/style settings and no SSML `<break>`; delivery is steered with inline audio tags in brackets, e.g. `[excited]`, `[sarcastic]`, `[exasperated]`, `[deadpan]`, `[enthusiastic]`. Tags are not spoken; `tools/tts.py` keeps them out of the captions.
- **Character voices for dialogue** (owner, reel 3, 2026-12-02): when characters talk to each other, give them their own voices and keep Martin Osborne as narrator. Woman: **Marta** `F0l0zg5A8H7I6s7HBQb9` (Warm & Clear, Spain). Man / protagonist: **Gaspar** `nMvZRihyU408YNgNXHuX` (Raspy, Grumpy, Spain; comes out ~5 dB quieter: add gain). Generate each line separately with `tts.py --voice`, normalise and stitch (see `reels/2026-12-02-cuantos-has-hecho/feedback.md` v2).
- **Young male character (~30–40), recurring cast «Los Severianos»** (owner, R8b, 2026-12-04): **Dani** `7QQzpAyzlKTVrRzQJmTE` (Hurried, Dynamic and Engaging, Spain). Use it instead of Gaspar for characters under 40.
- **Comic voices for puppets / cartoon characters** (owner, Propósitos 2027, 2026-12-23): man **Pepe Joker** `VS8EG6AwAt596OVil44L`, woman **Maite** `xIAbv0BYZ5cojoDC3CXk` (both Spain). Other options tried: `reels/2026-12-23-propositos-2027/assets/casting/README.md`.
- Language: Spanish (Spain)
- Stability **0.3** / similarity 0.8 (v4). Reel 1 compared 0.0 / 0.3 / 0.5: 0.0 ran sections together with no breath; 0.3 had the most regular pauses. Old v2 settings (stability 0.45, style 0.35, speed 1.05) kept in `tools/tts.py` as LEGACY_V2.
- Script tips: no colon after a name that must flow («Grupo Los Severianos», not «Grupo: Los Severianos», which left an odd pause); «¡…!» on the punchlines and CTA; one tag per beat. Extra silence for a beat (e.g. before the closing line) goes in at edit time via `vo_pauses` in the timeline.
- Alternative: `eleven_v3` (tested in another session on 2026-12-01, sample `tools/samples/voice-test-martin-osborne-v3-tags.mp3`; stability 0.0 "Creative"). Use with `--model eleven_v3 --stability 0.0`. v4 is the default since the owner approved it on reel 1.
- Speed / pacing notes: TODO
- **«Bola Perdida» can come out as «Bola Pérdida»** (owner, La gran evasión, 2026-12-28). Generate 2–3 takes and check that pitch and loudness peak on «di», not «per»; if not, write «bola perdída» in the TTS text and restore «Perdida» in the `.words.json`. Owner approved both fixes by ear (line 08 take b, line 09 take c).
- Pronunciation notes: write the web as «bolaperdida punto es» in the voiceover text. Write **«bánker»** for «búnker» (golfers say «bánker»; owner, reel 3); restore «búnker» in the `.words.json` so captions keep the normal spelling.
- Generate with: `python3 tools/tts.py "texto" reels/<slug>/assets/voiceover` → `.mp3` + `.words.json` (word timestamps for captions).

## Audio tags (always use them)
The owner wants an expressive, acted read, never plain. Direct every line with v3 tags in square brackets, in English, before the line they affect. They are not spoken and `tools/tts.py` removes them from the caption timings.

- Emotions: `[euphoric]` `[excited]` `[nervous]` `[in disbelief]` `[deflated]` `[frustrated]` `[sarcastic]` `[proud]` `[confident]` `[upbeat, energetic]`
- Delivery: `[shouting]` `[whispers]` `[pause]` `[fast]` `[slowly]`
- Reactions: `[sighs]` `[laughs]` `[chuckles]` `[gasps]` `[clears throat]`
- Combine: `[euphoric, shouting]`. Use CAPITALS and «…» for emphasis and hesitation.

Example (reel 01):
`[euphoric, shouting] ¡Ha entrado! ¡HA ENTRADO! [in disbelief] No te lo puedes creer… El mejor golpe de tu vida. [pause] [deflated] Pero nadie lo ha visto. [sighs] Porque estás jugando solo. [upbeat, energetic] Crea tu cuenta gratis en bolaperdida punto es… [confident] y haz de cada partida un torneo.`
