# Carousels & Stories

Alternate with reels. Both are images + text, so Claude can produce them almost fully autonomously: brand typography, colours, app screenshots, optional ChatGPT images (hybrid).

## Feed carousels (posts)
- Format: **1080×1350 (4:5)**, 5–10 slides, PNG/JPG.
- Purpose: **saves and shares** (lists, guides, jokes people forward to their group). Instagram re-shows a carousel from slide 2 to people who skipped it, so slide 2 must also hook.
- Structure:
  1. **Cover**: one big joke/promise in Barlow Condensed 800 caps (key word in lime), image or emoji-free graphic. Must work alone.
  2. **Slides 2–N-1**: one idea per slide, ≤ 25 words, big type, numbered.
  3. **Final slide**: CTA («Escribe X en comentarios» / «Guárdalo para tu próxima partida» / «Mándaselo a tu grupo») + logo + «Cada partida, un torneo.» + bolaperdida.es.
- Visual: deep green `#0B3D2E` / light `#F2F6F3` backgrounds, lime highlights, rounded cards like the app, logo small in a corner on every slide.
- Caption: follows `brand/captions.md`.

## Stories
- Format: **1080×1920 (9:16)**, 3–6 frames per sequence; keep the top 250 px and bottom 340 px free.
- Purpose: talk to **current followers** and drive **sign-ups**: stories have the **clickable link sticker** (use a UTM link: `?utm_source=instagram&utm_medium=story&utm_campaign=<slug>`).
- Interactive stickers: polls («¿Excusa favorita: viento o green?»), quizzes (golf rules/formats), sliders, questions («¿Con quién juegas siempre?»).
- Typical sequences: poll + result + app feature + link; reel teaser («nuevo reel 👇»); "¿Sabías que…?" quiz; weekly «partidas abiertas este finde».
- Stickers, polls and link are added by the owner in the Instagram app (not via API). Claude delivers the frames + a note of which sticker goes where.
- Highlights: group evergreen stories into highlight covers (Cómo funciona, Liga, Modalidades, FAQ).

## Folder
`posts/YYYY-MM-DD-slug/` with `brief.md` (type: carousel | stories, copy per slide, caption, stickers) and `output/` (numbered PNGs).

## Cadence (proposal)
- Reels: 2/week · Carousels: 1–2/week · Stories: 3–5 days/week (short sequences).
