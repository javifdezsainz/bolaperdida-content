# Weekly publishing calendar (Instagram)

Times are Spain (Europe/Madrid). Version 1.2, 2026-12-14: **feed posts no longer go out in the evening** (owner: «20:00 es un poco tarde»); reels and carousels test **11:00 (mid-morning break) vs 13:30 (lunch break)**. (v1.1, 2026-12-02, had moved the evening slot from 21:00 to 20:00.) Based on audience habits (not enough account data yet: Instagram only shows follower activity/demographics from 100 followers).

## Logic
- Amateur golfers **play on weekend mornings** (Sat/Sun 8–14 h): don't post feed content then.
- They **plan the weekend's round Thu–Fri** ("¿quién juega el finde?") → perfect for the app's message (propose/join a round).
- Spanish scrolling peaks: **lunch break 13:30–15:00** and **evening 19:00–21:00 (peak 20:00)**. Sunday evening is relaxed scrolling.
- Instagram gives a post most of its reach in the first 24–48 h: space posts at least 1 day apart.

## Week (minimum: 2 reels + 1 carousel + stories)
| Day | Time | Content | Why |
|---|---|---|---|
| **Sat–Thu** | **09:00 / 19:00** | Story «Test del día»: question at 09:00, answer at 19:00 the same day (`brand/carousels-stories.md`) | Daily habit, morning slot under test |
| Mon | — | (no feed post; Monday report 07:36 → plan the week) | |
| **Tue** | **11:00 / 13:30** | **Reel A** (humour / pain point) | Slot test: alternates week to week with Thu |
| Tue | +30 min | Story: «Nuevo reel» frame (30 min after Reel A) | Push the reel to followers |
| **Wed** | **13:30** | **Carousel** (list / "¿cuál eres tú?" / guide) | Lunch break, time to swipe |
| Wed | 14:00 | Story: «Nuevo carrusel» | |
| **Thu** | **13:30 / 11:00** | **Reel B** (app as punchline: find people for the weekend) | Weekend planning starts; the other slot of the test |
| Thu | +30 min | Story: «Nuevo reel» | |
| **Fri** | **14:00** | Stories: «¿Juegas este finde? Partidas abiertas» + **link sticker** | Highest intent to play |
| **Fri** | **09:00** | **Carousel «Test de la semana»** (the week's 6 questions) | Same 09:00 habit as the daily test (owner, 2026-12-09); drives comments |
| Sat | 18:00 | Story (optional): light question «respóndenos con el número» | After the round, on the sofa |
| **Sun** | **20:30** | Story: recycled content («por si te lo perdiste») or interactive question; optional 3rd feed post when cadence grows | Relaxed Sunday-evening scroll |

## Slot test (from 2026-12-14, ~6 weeks: until end of January 2027)
- Owner's decision (2026-12-14): compare **11:00 vs 13:30** for reels (the evening slot is dropped: «20:00 es un poco tarde»). Week of 14 Dec: Tue reel A at **11:00**, Thu reel B at **13:30**; the following week they swap, and so on.
- Earlier data (13:30 vs 20:00, 2 weeks): 13:30 «¿Cuántos has hecho?» 141 views (holiday); 20:00 «El grupo de WhatsApp» 197 and «El rey de su grupo» 120. Not conclusive.
- The Monday report compares **reach and views per reel** by slot (and day), noting content type as a confounder.
- After ~4 reels per slot (or 100 followers, when Instagram's "most active times" appears): fix the best slot and update this file.

## Rules
- Avoid Saturday/Sunday 8:00–14:00 for feed posts.
- Reply to comments in the first hour after posting (boosts distribution).
- Holidays/events (Ryder Cup, majors, Christmas): adapt with topical content; plan them in `ideas/backlog.md`.

## Weekly plan (proposed every Monday, approved by the owner in one go)
The Monday report includes a **plan for the next 7 days** in `schedule/plans/YYYY-MM-DD.md` (date = that Monday), filling every slot above:

| Kind | Who decides | How it's produced |
|---|---|---|
| **New feed pieces: 3 a week** (Tue reel, Wed carousel, Thu reel) | Plan approval | Produced beforehand in their own chats and registered `ready` in the content library (`library/`); the plan assigns them to slots (best fit for the slot test and the week). *Gap* if none is ready |
| **Support stories** for each feed post («Nuevo reel/carrusel» 30 min after it) | Plan approval | Claude renders them from the piece's cover with `tools/carousel/` (story format). **Reels (owner's choice, option C):** the owner shares the reel to their story from the app when the «Publicado» notification arrives (tappable reel card, best result); the automatic support story carries `"skip_if_shared": "<reel queue id>"` and is skipped if a story was already posted after the reel |
| **Weekly stories** (Fri «¿Juegas este finde?» + app; Sat/Sun interactive question) | Plan approval | Claude renders them; copy varies week to week |
| **Re-publication** (see below) | Plan approval | Claude prepares from existing final files |

Re-publication rules:
- **Story re-share:** the best feed post of the last 2–4 weeks (by views, and saves/shares) goes back as a Sunday story «Por si te lo perdiste» (cover or a 15 s cut of the reel as a video story).
- **Remix, not repost:** a reel or carousel in the top third by views can return to the **feed after ≥ 6 weeks** only as a remix (new hook in the first 2 s, new caption, or carousel→reel / reel→carousel). Never the identical file (Instagram treats it as unoriginal and limits reach).
- **Evergreen app content** (how it works, formats explained) can be re-shared as stories every ~4 weeks.
- **Highlights** (Cómo funciona, Liga, Modalidades) are not available via API: the plan lists the stories worth adding and the owner adds them in the app (optional).
- At most **1 re-publication in the feed per week**, and never in a test slot that would distort the 11:00 vs 13:30 comparison.

Stories come first from the library (ready or evergreen ♻️, not used in the last ~4 weeks); new ones are produced only to fill what's missing. Days without new content (Mon, Fri, Sat, Sun) get stories built from existing content (support, weekly and re-publication stories). A feed remix counts as the 1 weekly feed re-publication and only appears once there are pieces ≥ 6 weeks old (from mid-January 2027).

The owner approves the plan by replying in the Monday report's session («plan aprobado», or with changes). That approval covers everything in it: ready feed pieces, stories and re-publications. Claude then renders what's missing, queues them as approved, validates them (`publish.py check`) and schedules one task per time.
