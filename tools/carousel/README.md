# Carousel / story template

Composes Bola Perdida carousel slides (1080×1350) and story frames (1080×1920) from a JSON spec, with the real fonts, the official logo, real app screenshots and the brand shapes (HTML → PNG with Playwright). Style rules: `brand/carousels-stories.md`.

```bash
node tools/carousel/render.js posts/<slug>/slides.json            # all slides
node tools/carousel/render.js posts/<slug>/slides.json --only 2,9  # re-render some
```

Output: `posts/<slug>/output/01.png … NN.png` + `contact-sheet.jpg` (review only, don't post it).
Text is auto-shrunk to fit; if a slide still overflows the script prints `! slide N` → shorten the copy.

## Files
- `render.js`: layouts (HTML) + renderer. Add new layouts to `LAYOUTS`.
- `style.css`: all the look (colours, type, decorations). Fonts from `brand/fonts/`.
- `icons/`: Lucide icons (ISC, `icons/LICENSE-lucide.txt`). More at lucide.dev: copy the `.svg` here and use its file name.
- `brush.svg`: brush-stroke underline under lime boxes (light theme).

## Spec (`posts/<slug>/slides.json`)
```json
{ "format": "feed",          // feed 1080×1350 | story 1080×1920 (keeps top 250 / bottom 340 px free)
  "theme": "dark",           // default theme: dark (deep green) | light (#F2F6F3); override per slide
  "slides": [ { "layout": "cover", ... }, ... ] }
```

Text mini-markup (all text fields): `[[texto]]` skewed lime box · `**texto**` lime on titles / bold in body text · `\n` line break.

| layout | fields |
|---|---|
| `cover` | `title`, `kicker` (usually `[[…]]`), `sub` (small text line under the kicker, e.g. a scale «1 = … · 10 = …»; `subSize` px to enlarge it, e.g. a numbered list), `icons` (row of icon tiles, optional), `swipe` (default «Desliza», `false` to hide), `flag` (`false` hides the corner + flag) |
| `item` | `num`, `of` (shows `1/7`), `icon`, `title`, `card` (speech-bubble card), `punch` (lime box under the card, the joke) |
| `app` | `title`, `text` (list of paragraphs), `sticker` (e.g. «GRATIS»), `screen` (path to a real screenshot, shown in a phone; **always a full screen in phone proportion ~19.5:9, never a crop**) |
| `recycle` | story «Por si te lo perdiste»: `title`, `post` (the recovered post's cover, e.g. `posts/<slug>/output/01.png`, shown as a tilted card), `kicker`. Example: `posts/2026-12-03-banco-stories` R1 |
| `quiz` | daily test: `tag` (+ `tagIcon`), `title` (question), `options` (3), `answer` (0-2: right option lime ✓, others faded), `note` (explanation), `kicker` (lime box). Example: `posts/2026-12-12-test-diario` |
| `cta` | `title`, `comment` (`{user, text}`, example comment bubble), `slogan`, `url`. With a photo: `"stack": "top", "header": true` puts the logo in the header and the whole text block at the top, so the people in the photo stay visible (C4) |

Every slide: the official full logo (emblem + «BOLA PERDIDA», one line; inverted emblem on light slides) top-left and `NN/NN` counter top-right (`"counter": false` to hide). The `cta` layout shows a bigger copy of the same one-line logo instead of the header. Don't build other logo lockups (style guide p. 2).

## Photos (hybrid method)
Any slide accepts a background photo:
```json
"bg": "posts/<slug>/assets/cover.jpg", "bgPos": "60% 30%", "bgFade": "top"
```
- `bgPos`: focal point (CSS background-position). `bgFade`: `top` (green gradient behind text at the top, default), `sky` (lighter, keeps the sky colour: best with golden-hour photos), `left`, or `none`.
- `"stack": "top"` (item layout): card + punch right under a smaller title, so the bottom of the photo (the subject) stays visible.
- Example: C1 slides 1 and 8 (`posts/2026-12-02-7-golfistas/`).
- Use **vertical photos (4:5 or 9:16, ≥ 1080 px wide)** with clean sky/space where the text goes. The landing photos in `brand/photos/` are 16:9 at 1600×900: cropped to 4:5 the subject ends up behind the headline and the image is upscaled (soft). Their rights are also still TBD.
- Photos come from ChatGPT (owner generates; Claude writes the prompt in the post's `brief.md`): no text, no logos, no recognisable real people.
