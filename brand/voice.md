# Voiceover settings (ElevenLabs)

> The API key is NOT stored here. It's a network secret in the cloud environment.

- Default voice name: **Martin Osborne** (ElevenLabs voice library)
- Voice ID: `D7dkYvH17OKLgp4SLulf` ("Martin Osborne - Polished and Energetic", professional, es)
- Model: **`eleven_v3`** (required for audio tags)
- Language: Spanish (Spain)
- Stability 0.0 ("Creative", most expressive) / similarity 0.8 / speaker boost on
- Speed / pacing notes: TODO
- Pronunciation notes: write the web as «bolaperdida punto es» in the voiceover text.
- Generate with: `python3 tools/tts.py "texto" reels/<slug>/assets/voiceover` → `.mp3` + `.words.json` (word timestamps for captions).

## Audio tags (always use them)
The owner wants an expressive, acted read, never plain. Direct every line with v3 tags in square brackets, in English, before the line they affect. They are not spoken and `tools/tts.py` removes them from the caption timings.

- Emotions: `[euphoric]` `[excited]` `[nervous]` `[in disbelief]` `[deflated]` `[frustrated]` `[sarcastic]` `[proud]` `[confident]` `[upbeat, energetic]`
- Delivery: `[shouting]` `[whispers]` `[pause]` `[fast]` `[slowly]`
- Reactions: `[sighs]` `[laughs]` `[chuckles]` `[gasps]` `[clears throat]`
- Combine: `[euphoric, shouting]`. Use CAPITALS and «…» for emphasis and hesitation.

Example (reel 01):
`[euphoric, shouting] ¡Ha entrado! ¡HA ENTRADO! [in disbelief] No te lo puedes creer… El mejor golpe de tu vida. [pause] [deflated] Pero nadie lo ha visto. [sighs] Porque estás jugando solo. [upbeat, energetic] Crea tu cuenta gratis en bolaperdida punto es… [confident] y haz de cada partida un torneo.`
