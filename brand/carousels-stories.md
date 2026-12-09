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

## Test del día (formato fijo, dueño 2026-12-09)
- **Sábado a jueves en stories, automático**: 09:00 la pregunta (3 opciones A/B/C, «Respóndenos A, B o C», «La respuesta, hoy a las 19:00») y 19:00 la respuesta **el mismo día** (misma pregunta, la correcta en lima con ✓ y una explicación de 1–2 líneas). Sin sticker de quiz (la API no puede): se responde por mensaje.
- **Viernes a las 09:00 en el feed**: carrusel «Test de la semana» con las 6: portada → las 6 preguntas → «Soluciones» → CTA «¿Cuántas has acertado? Dilo en comentarios» (9 slides: **la API de Instagram admite 10 como máximo**). Lleva caption, como todo el feed.
- Temas variados: reglas (citar la regla), majors, jugadores famosos, anécdotas, curiosidades. **Solo datos verificados**, con la fuente en el `brief.md`; nada de reglas dudosas. Una opción puede ser de humor golfista. Repartir la respuesta correcta entre A, B y C.
- Sin fotos de jugadores reales (derechos): solo texto con el layout `quiz` de `tools/carousel/`.
- **Cada semana, automático:** el informe del lunes produce la tanda de la semana siguiente (sábado → viernes) con `tools/quiz.py` (`used` → `quiz.json` → `build` → `register`) y la propone en el plan; con «plan aprobado», `quiz.py queue` la deja en la cola y las tareas diarias de las 09:00 y las 19:00 la publican. Procedimiento: `schedule/MONDAY.md`.

## Folder
`posts/YYYY-MM-DD-slug/` with `brief.md` (type: carousel | stories, copy per slide, caption, stickers) and `output/` (numbered PNGs).

## Cadence (proposal)
- Reels: 2/week · Carousels: 1–2/week · Stories: 3–5 days/week (short sequences).

## Owner's published carousels & stories (reference, 2026-12-02)
Files: `brand/references/carousels/`. Generated as full images in ChatGPT (photo + text + app mockups in one image).

### Keep (the house look)
- Deep green / lime palette, condensed **italic** heavy caps (Barlow Condensed 800 italic feel), key phrase in a **slightly skewed lime box** with a dark brush-stroke underline.
- Official full logo (emblem + «BOLA PERDIDA», one line, as in the style guide) top-left on every slide. No stacked versions, frames or tagline inside the lockup.
- Photo-real golf scenes (golden hour, sunny course) with clean sky area for text.
- Icon lists: lime rounded-square icons + short Inter text, thin divider lines.
- Diagonal green/lime corner shapes, small lime «burst» lines (///) as accent.
- Cover → problem → solution in the app → steps 1-2-3 → CTA («Únete hoy», QR, bolaperdida.es).

### Fix (artefacts of generating text inside the image)
- **Typos in AI-drawn app screens**: «PROPUEETA», «cabilelores Amarlitas», «escansa», «mózit», «Temporada 2028», «19 hoyos». → Use the **real app screenshots** (`brand/app-screens/`) placed in a phone frame instead of AI mockups.
- **Logo varies** from slide to slide (rounded-square app icon vs. circle, different dimple patterns, logo invented on a golf ball). → Always the official `brand/logo/icon.svg`.
- Prompt leftovers in the image («3 · VALOR» label).
- **Mixed sizes** (928×1152, 1024×1024, 1024×1536, 1199×1312, 941×1672). → Feed carousels all **1080×1350**; stories **1080×1920**; render at full resolution (no upscaled JPGs).
- Tone is mostly ad-like («La app de golf que te ayuda a jugar más y competir mejor»). → Add the **humour** of the reels: a joke on the cover, the app as the punchline.

### Production method (hybrid)
1. ChatGPT generates **only the photo**, with no text or logos, leaving empty sky/space for the headline (Claude writes the prompt).
2. Claude composes each slide with real fonts, the official logo, real app screenshots and brand shapes (HTML → PNG at exact size), so text is always correct and editable.
3. Slides without photos (green/lime graphic slides) are 100 % Claude.

**Template**: `tools/carousel/` (JSON spec → PNG; layouts cover / item / app / cta). See `tools/carousel/README.md`. First used on C1 `posts/2026-12-02-7-golfistas/`.
