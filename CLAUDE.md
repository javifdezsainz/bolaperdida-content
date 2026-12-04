# bolaperdida: content hub

This repo is the shared memory for producing short-form vertical video (Instagram Reels / TikTok / YouTube Shorts) for **bolaperdida**. Claude acts as the content creator: ideas, scripts, voiceover, editing and delivery of finished reels.

## Read before any task
1. `brand/guidelines.md`: who we are, audience, voice, pillars, do/don't. **Brand rules override general best practice.**
2. `learnings.md`: accumulated feedback and performance lessons. Apply them.
3. `ideas/backlog.md`: idea pipeline and status.
4. For an existing reel, its folder in `reels/`.

## Repo layout
- `brand/`: guidelines, references, voice settings, logo, fonts, colors
- `ideas/backlog.md`: idea list (idea → approved → in production → review → posted / discarded)
- `reels/YYYY-MM-DD-short-slug/`: one folder per reel:
  - `brief.md`: concept, hook, script, shot list, on-screen text, caption, hashtags (from `reels/_template/brief.md`)
  - `assets/`: source clips/photos/audio for this reel
  - `output/`: final MP4 (+ .srt, thumbnails)
  - `post.md`: **publishing copy**, ready to paste (caption, hashtags, first comment, cover, UTM link, TikTok/Shorts variants) + what was actually published and the metrics (from `reels/_template/post.md`)
  - `feedback.md`: owner feedback per version and what changed
- `tools/`: reusable scripts (ffmpeg pipelines, subtitle styles, ElevenLabs calls, intro/outro)
- `learnings.md`: what works / what doesn't. **Update it whenever the owner gives feedback that generalizes.**

## Workflow rules
- One reel (or batch) per conversation. Always save work here and push before finishing; the container is ephemeral.
- **Git (owner's explicit instruction, 2026-12-02):** draft on this chat's own branch, **with a readable name** (owner's request): as soon as the piece is known, create and push a branch named `<tipo>/<YYYY-MM-DD>-<slug>` (`reel/2026-12-03-grupo-whatsapp`, `carrusel/2026-12-09-excusas-amateur`, `stories/2026-12-07-plan-semana`, `herramientas/<slug>` for tool changes) and work there instead of the auto-generated `claude/<random>` branch; one branch per piece. Sessions can't delete branches (GitHub proxy refuses it): after merging, leave the branch; the GitHub Action `.github/workflows/delete-merged-branches.yml` deletes branches fully merged into `main` whose last commit is >24 h old (on every push to `main` and daily), so never delete branches by hand and never keep unmerged work only on an old branch. When a piece is final, ask the owner: **«¿Lo dejo listo para el plan del lunes o lo programamos ya?»**. Default (owner's preference, 2026-12-02): **ready for Monday's plan**: merge the branch into `main`, push, **register it in the content library** (`python3 tools/library.py add '{…}'`, status `ready`, with its final files and `post.md`) and mark the idea `ready` in `ideas/backlog.md`; don't queue it. If the owner wants it scheduled now, **propose 2–3 publication slots** (day + time) taken from `brand/calendar.md`, avoiding slots already used in `schedule/queue.json` and alternating the time-slot test; give the recommended one first with a one-line reason, ideally as a multiple-choice question. The owner picks one (that pick is the approval). Then merge the branch into `main` and push `main` (keep both sides in conflicts; `ideas/backlog.md`, `learnings.md` and `schedule/queue.json` are shared), then add it to the queue and schedule it: scheduled tasks only read `main`. The owner never handles branches. Process overview: `docs/workflow.html`.
- **Publishing is automatic, but only what the owner approved.** Approved pieces go into `schedule/queue.json` with `"status": "approved"` and a time from `brand/calendar.md`; `tools/publish.py` publishes them (reels, carousels, stories; final media is copied to the PUBLIC repo `javifdezsainz/bolaperdida-media`). When the owner approves a piece: add it to the queue, run `python3 tools/publish.py check <id>` (validates without publishing) and create a one-shot scheduled task at its time that runs `python3 tools/publish.py due --window 30`. **How to schedule (learned 2026-12-02):** sessions fired with «new session on each run» have NO push access, so publication tasks must run in the main session: create them with `create_trigger(persistent_session_id="session_01FK2U37XYVC4FNBDJmnJQim", run_once_at=…)` (the «Content creation bolaperdida» session, which has the three repos with push). Push notifications only work on new-session tasks, so for anything the owner must see (a reel published, Monday's plan) also create a read-only new-session task a few minutes later with `notifications: {push: true}` that checks the result (Instagram API or the repo) and reports it. Never set an item to approved without the owner's explicit OK. After editing the queue by hand, run `python3 tools/publish.py page` so `schedule/README.md` (the owner's calendar view) stays current. Reels: the owner shares them to their story from the app (the API can't); their automatic support story has `skip_if_shared` and is skipped if the owner already did (option C, owner's choice 2026-12-02). Stickers (link, poll) and trending music are not possible via API: stories say «Enlace en la bio»; music is mixed into the MP4.
- **Weekly plan:** every Monday the report proposes `schedule/plans/YYYY-MM-DD.md` covering all calendar slots for the week: **3 new feed pieces** (2 reels + 1 carousel) taken from `ready` items in the **content library** (`library/library.json`; gaps if none are ready), support stories, weekly stories and re-publications, **also taken from the library first** (ready or evergreen stories; produce new ones only to fill what's missing, and register them in the library) (rules in `brand/calendar.md`). When the owner approves the plan (in that session), render the stories/re-publications, add them **and the ready feed pieces assigned to slots** to the queue as approved, run `publish.py check` on each, schedule one task per time, merge to `main` and refresh the dashboard. The owner's goal: produce a backlog of ready pieces during the week, and on Monday just approve.
- **Cierre de turno / de pieza (owner's request, 2026-12-02: «no quiero que vuelvan a quedar cosas incompletas»):** before ending any turn run `python3 tools/library.py check` and fix everything it lists. It audits: final files and caption present; no draft notes («borrador», «revisar», «pendiente»…) on a ready/scheduled piece, in the library or in its `post.md` Status line; backlog status = library status (every library save rewrites the backlog row automatically, `library.py sync` fixes drift); nothing marked ready/scheduled/posted in the backlog without being in the library; queue items linked to the library; dashboard data (`metrics/dashboard/`) matching the library and queue; a ready piece merged into `main`; no uncommitted or unpushed work. It also runs as a **Stop hook** (`.claude/settings.json`), so a turn that leaves loose ends gets sent back once. When the owner approves something (copy, final cut), update in the same turn **every** place that says otherwise (post.md Status, library notes, backlog), not just the file being discussed.
- Before production, confirm the brief (hook + script) with the owner unless told to run autonomously.
- Update `ideas/backlog.md` status as work moves.
- **Dashboard always current (owner's request, 2026-12-02):** every time the library or the queue changes (a piece registered `ready`, a piece or plan approved and scheduled, a status change), refresh the dashboard following `tools/dashboard.md` **before finishing the turn**. Publication runs and the Monday report already do it.
- **Content library** (`library/library.json`, owner's view `library/README.md`): every produced piece (reels, carousels, **stories too**) is registered there as soon as it is final, so everything is ready before Monday's plan. Stories can be produced in advance in their own chat (a «banco de stories»: weekly, questions, app, recycle). Queue items carry `"library": "<id>"`; `publish.py` keeps the library status in step (scheduled → published + link). Captions for the queue: `python3 tools/library.py caption <id>`.
- **Reels and carousels always carry their caption; stories never do** (owner's rule, 2026-12-02). `library.py add` refuses a reel/carousel whose `post.md` has no caption, and `publish.py` refuses to publish one without it. The caption must be approved by the owner together with the piece.
- Every reel ships with its `post.md`. When the owner posts, record the date, link and any text changes there, then the metrics at 48 h and 7 days.
- Don't use footage, music, logos or people's likeness without confirmed rights. Flag anything risky.
- Keep files under ~50 MB in git; large raw footage is provided per session or via Git LFS (TBD).
- Secrets (ElevenLabs, Meta, etc.) are never stored in this repo. They live in the cloud environment's network secrets.

## Technical defaults (until guidelines say otherwise)
- Format: 1080×1920, 9:16, 30 fps, H.264 + AAC, MP4. Target length 22–30 s (max 45 s). Follow the house template in `brand/guidelines.md` §7.
- Safe zones: keep text out of the top ~250 px and bottom ~400 px (platform UI).
- Captions burned in, large, high contrast; hook visible within the first 1–2 s.
- Voiceover: ElevenLabs (voice settings in `brand/voice.md`).
- Instagram metrics/comments: `python3 tools/instagram.py report` / `comments` (system user token, never expires, injected by the environment proxy for graph.facebook.com). Save snapshots in `metrics/`. Publishing: see Workflow rules (`tools/publish.py`, `schedule/queue.json`). Visual dashboard for the owner: https://claude.ai/artifact/94MV7CGvSNiGa2eJHoujze, refresh its data with `tools/dashboard.md` after publishing and in the Monday report.
- Tools in container: ffmpeg, ImageMagick, Python, Node.

## Assets
- Logo `brand/logo/`, fonts `brand/fonts/`, colours `brand/colors.md`, full style guide `brand/bola-perdida-guia-de-estilo.pdf`.
- App screenshots `brand/app-screens/` (demo data, safe to use). Landing photos `brand/photos/` (rights TBD).
- Owner reference reels + breakdown: `brand/references.md`, `brand/references/reels/`.
- Post copy (captions, hashtags, CTAs): `brand/captions.md`.
- Weekly publishing calendar + time-slot test: `brand/calendar.md`. TikTok: manual for now (owner posts; weekly TikTok Studio screenshot/export for the report).
- Content library (everything produced, ready / scheduled / published): `library/README.md`.
- Carousels & stories (formats, structure, cadence): `brand/carousels-stories.md`. They live in `posts/YYYY-MM-DD-slug/`; render them with `tools/carousel/` (README there).
- The app source (for fresh screen recordings with demo data) is the repo `javifdezsainz/golf-league` (`scripts/landing-screenshots/`).
