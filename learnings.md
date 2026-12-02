# Learnings

Long-term memory: what works, what doesn't, owner preferences. Newest first. Each entry: date, lesson, source (owner feedback / metrics / reel).

## Style & preferences
- 2026-12-02: **App screens: tell the viewer where to look.** Highlight the one element the VO is talking about (lime outline + rest dimmed, `"spot"` in `tools/build_reel.py`) and keep each screen shot static: small pans inside a shot read as confusing «mini scrolls». (owner, reel 4)
- 2026-12-02: **On-screen hook text must make sense on its own** («HOYO 12 / 0 BARRAS» didn't; «0 BARRAS DE COBERTURA» does). And in a reaction shot, frame the person who speaks from the first frame (no zoom-out from someone else). (owner, reel 4)
- 2026-12-02: **Vary the cast's age, skew younger**: reels 2–3 had 50-something protagonists; for reel 4 the owner asked for «gente un poco más joven» (protagonist ~30, partners 25–38). Don't default to middle-aged golfers. (owner, reel 4)
- 2026-12-02: **Phone screens in carousels/stories always in real phone proportion (iPhone 19.5:9, e.g. 780×1688 / 1080×2338), the whole screen, never a crop** (a squat crop inside the phone frame doesn't look like a phone). Use the full `brand/app-screens/` images; chats via `tools/chat-screen` with `"phone": true`. If the needed content isn't on an existing screen, pick another full screen or re-shoot (`tools/app-screens.md`). (owner, carrusel C4)
- 2026-12-02: **The app punchline must be friendly, never suspicious or accusatory** («no hace falta preguntar ¿cuántos?», «tu marcador también apunta», «el 4 se comprueba» felt aggressive) and **plain, not a clever wordplay** («la tarjeta no se traduce» wasn't understood). What worked: a known saying with a good-vibes tone («cuentas claras y amistades largas»). (owner, carrusel C5)
- 2026-12-02: Humour must be **recognisably golf**: references only a real amateur golfer lives (búnker, swing de práctica, bola perdida, marcador, tee del 1). Generic jokes («viento», «alguien tosió» as a story poll) didn't ring true to the owner. Also discarded: «¿Mejor golpe del finde? que nadie lo vio» as a story. (owner, story bank)
- 2026-12-02: **Dialogue scenes need different voices** per character (one voice for a conversation sounds strange). Woman Marta, man Gaspar, narrator Martin Osborne (`brand/voice.md`). (owner, reel 3)
- 2026-12-02: **Before starting a piece, propose 3–4 options** (from the backlog + new ideas, each with hook and a short beat outline, recommended one first) as a multiple-choice question and let the owner pick; only then write the brief. Don't jump straight into the next backlog number. (owner, reel 3)
- 2026-12-02: **Images the owner sends in the chat may not land on disk** (no file in `/mnt/user-data/uploads`). Don't ask them to re-send: extract them from the session transcript (`~/.claude/projects/<project>/<session>.jsonl`, base64 `"media_type":"image/jpeg","data":"…"`). (carrusel C2)
- 2026-12-02: **Show player photos in app screens** (ranking, players list, results): the profile photo is a social feature worth showing. `brand/app-screens/` re-shot with photos for 4 demo players (`tools/app-screens.md`); prefer screens with faces over faceless ones (e.g. result over scorecard). (owner, reel 2)
- 2026-12-02: **Image workflow:** paste the ChatGPT image prompts directly in the chat (ready to copy, one block each), not only in the brief; the owner generates them and sends the images back. Keep doing this until there is an OpenAI image integration. (owner, reel 2)
- 2026-12-02: On story/cover frames with a photo, **headline and labels must not cover faces**: faces sit below the text block (shift the photo down with a blurred extension if needed). (owner, stories week 1)
- 2026-12-01: **App screenshots full-bleed in iPhone proportion** (full width, vertical pan like a screen recording), even if Instagram's UI covers part of them. A small rounded screenshot on green looked like "a weird device". Captions over app screens go on a dark translucent band. (owner, reel 1)
- 2026-12-01: Voice needs **energy and a clear call to action**: use ElevenLabs `eleven_v4` with audio tags, never the flat multilingual v2 read. (owner, reel 1)
- 2026-12-01: Ending order that works for the owner: problem → app → Bola Perdida end card with «Crea tu cuenta gratis en bolaperdida.es» → **final image of people celebrating** with «¡Y haz de cada partida un torneo!» as the closing line. Keep the CTA script tight (no extra lines like «sin encuestas…»). (owner, reel 1)
- 2026-12-01: Chat/app parodies must be **instantly recognisable** (e.g. a group chat has to look like **WhatsApp on an iPhone**: iOS status bar, frosted header, big bubbles with tails, blue ticks; there's no WhatsApp branding inside a chat anyway). A generic on-brand chat didn't read as WhatsApp. Never use the real logo or name on screen. Template: `tools/chat-screen/`. (owner)
- 2026-12-01: Voiceover must be **acted, not plain**: use ElevenLabs audio tags (now on `eleven_v4`; v3 also supports them) (`[euphoric]`, `[nervous]`, `[sighs]`…) on every line. See `brand/voice.md`. (owner)
- 2026-12-02: **Never modify the logo.** Use only the full logo as in the style guide (emblem + «BOLA PERDIDA» on one line; inverted version on light backgrounds). No stacked ball-over-name, no outlines, no new lockups. Templates use `brand/logo/emblem*.svg`. (owner, carrusel C1)
- 2026-12-01: Hook scenes are a **sequence of still AI images** (not animated video); same character across 3–5 stills telling the joke. (owner)
- 2026-12-01: Caption active-word highlight = lime box `#C8F25A` + green text `#0B3D2E`. Voice = ElevenLabs Martin Osborne. Owner adds music in CapCut (deliver VO-only). Cadence ≥ 2 reels/week. Hook scenes generated by owner in ChatGPT. (owner)
- 2026-12-01: **Humour is a key factor**: we target the amateur golfer. (owner)
- 2026-12-01: Bola Perdida operates in **all of Spain**, not only Madrid. Never say or imply Madrid-only. (owner)
- 2026-12-01: House format = AI-generated cinematic hook scenes + ElevenLabs voiceover + word-by-word captions → real app screen recording → green end card "CADA PARTIDA, UN TORNEO. / bolaperdida.es". 22–30 s. (owner's reels 01–05)

- **No loose ends** (owner, 2026-12-02): reel 2 was approved (video + copy) but the backlog still said «slot TBD» and the library «texto en borrador»; reel 1 and C1 were also stale. When something is approved, update every place that describes it in the same turn; `python3 tools/library.py check` (also a Stop hook) catches what was missed.

## What performs well
- 2026-12-02 (first metrics, 50 followers, `metrics/2026-12-02-instagram.json`):
  - Best reels = **humour / relatable pain point**: «¿Estás empezando… prefieres ir por tu cuenta?» 413 views (avg watch 7.2 s), «El mejor golpe de tu vida» 335 views. The feature-list ad reel («¿Quieres jugar al golf? Organiza…») was the worst: 52 views, 3.2 s avg watch. → humour first, product as punchline.
  - Avg watch time is 3–8 s on 22–45 s reels (≈ 20–30 % of the length): people leave early. → test 15–20 s reels, stronger first 2 s (on-screen hook text + punchline sooner), reach the app part faster.
  - «Cuñado» (45 s) had the best avg watch (7.7 s) but only 151 views: long reels get less distribution.
  - Carousel got ~3 views per person reached (95 views / 31 reach): people swipe through → carousels worth alternating.
  - **0 comments and 0 saves on every post**, including the CUÑADO keyword CTA; only 2 shares total. → engagement CTAs need to be easier/funnier (tag a friend, poll-style questions) and the account needs reach first.
- 2026-12-01: Reel 1 «El grupo de WhatsApp» approved at v2: running gag over the days of the week (photo + chat), funny group name/photo as hook, pigeon callback. Owner reaction: «está perfecto». Add metrics after posting.

## What to avoid
- Inserting silence into the VO **inside a word** sounds like an audio dropout (owner heard «small interruptions», reel 2 v1). `build_reel.py` now snaps `vo_pauses` to the quietest point and fades; after any VO edit, check for hard onsets/offsets. (2026-12-02)
- 2026-12-02 (reel 2): the CapCut music again sat too close to the voice, worst in the **hook** (median 9.7 dB). Use `tools/duck_music.py check|fix` on every music export (side-chain + extra dip in the hook).
- Music masking the CTA: keep the voice **≥ 10 dB over the music** (speech band) while it speaks, especially in the CTA; and **no black frames at the end** (the reel loops). Claude checks every music export from CapCut and can re-duck the music itself (the original VO is subtracted from the mix). Owner chose the ducked mix on reel 1. (2026-12-01)
- End card v1 (owner's): «UN TORNEO.» and «bolaperdida.es» sat under Instagram's username/caption area, and the app card's scores sat under the like/comment buttons. Keep **every** element out of the top 250 px, below y 1520 and the right column (x > 900, y > 1000). Use `tools/end-card/`. (Claude's review, 2026-12-01)
- Captions on top of app UI text (hard to read). (Claude's review of reel 01)
