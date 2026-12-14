#!/usr/bin/env node
/*
 * Bola Perdida carousel / story renderer (HTML -> PNG with Playwright).
 *
 *   node tools/carousel/render.js posts/<slug>/slides.json            # all slides
 *   node tools/carousel/render.js posts/<slug>/slides.json --only 3,9  # some slides
 *
 * Writes posts/<slug>/output/NN.png (1080x1350 feed or 1080x1920 story) and
 * output/contact-sheet.jpg (all slides side by side, for review).
 * Spec format and layouts: tools/carousel/README.md.
 */
const fs = require("fs");
const path = require("path");
const os = require("os");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright");

const ROOT = path.resolve(__dirname, "..", "..");
const TOOL = __dirname;
const url = (p) => "file://" + path.resolve(ROOT, p);
const SIZES = { feed: [1080, 1350], story: [1080, 1920] };

// ---------- text helpers ----------
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
// Mini markup: [[box]] lime box · **x** lime (dark) / bold (cards) · \n line break
const md = (s) =>
  esc(s || "")
    .replace(/\[\[(.+?)\]\]/g, "<mark>$1</mark>")
    .replace(/\*\*(.+?)\*\*/g, (_, x) => `<em><strong>${x}</strong></em>`)
    .replace(/\n/g, "<br>");
const mdText = (s) => md(s).replace(/<em><strong>(.+?)<\/strong><\/em>/g, "<strong>$1</strong>");

function icon(name) {
  const f = path.join(TOOL, "icons", name + ".svg");
  if (!fs.existsSync(f)) throw new Error(`icon not found: ${name} (add it to tools/carousel/icons/)`);
  return fs.readFileSync(f, "utf8").replace(/<!--.*?-->/gs, "").replace(/\s(width|height)="24"/g, "");
}

// Official full logo (style guide p.2): emblem + «BOLA PERDIDA» on ONE line, nothing else in the lockup.
// Never stack it, outline it, or add the tagline to it. Light backgrounds use the inverted emblem.
const logo = (theme, cls = "") =>
  `<div class="logo ${cls}"><img src="${url(theme === "light" ? "brand/logo/emblem-inverse.svg" : "brand/logo/emblem.svg")}"><span>BOLA PERDIDA</span></div>`;
const header = (s, i, n) =>
  `<div class="brand">${logo(s._theme)}</div>` +
  (s.counter === false ? "" : `<div class="counter"><b>${String(i + 1).padStart(2, "0")}</b>/${String(n).padStart(2, "0")}</div>`);
const flagDeco = `<div class="corner"></div><div class="flag"><div class="hole"></div><div class="pole"></div><div class="cloth"></div></div>`;

// Optional background photo: "bg": "path", "bgPos": "x% y%" (focal point), "bgFade": "top" | "left" | "none"
// "stack": "top" keeps the item card right under the title (leaves the bottom of the photo visible)
const photo = (s) => !s.bg ? "" :
  `<div class="photo" style="background-image:url('${url(s.bg)}'); background-position:${s.bgPos || "50% 50%"}"></div>` +
  `<div class="fade fade-${s.bgFade || "top"}"></div>`;

// ---------- layouts ----------
const LAYOUTS = {
  cover: (s) => `
    <div class="hill"></div>${s.flag === false ? "" : flagDeco.replace('"corner"', '"corner sm"')}
    <div class="content">
      <div class="h title fit">${md(s.title)}</div>
      ${s.kicker ? `<div class="h kicker"><span>${md(s.kicker)}</span><div class="burst"><i></i><i></i><i></i></div></div>` : ""}
      ${s.sub ? `<div class="t sub fit"${s.subSize ? ` style="font-size:${+s.subSize}px"` : ""}>${mdText(s.sub)}</div>` : ""}
      ${s.icons ? `<div class="lineup">${s.icons.map((n) => `<div class="tile">${icon(n)}</div>`).join("")}</div>` : ""}
    </div>
    ${s.swipe === false ? "" : `<div class="swipe">${esc(s.swipe || "Desliza")} <span>→</span></div>`}`,

  item: (s) => `
    <div class="hill"></div>
    <div class="content">
      <div class="top">
        <div class="num">${esc(s.num)}${s.of ? `<small>/${esc(s.of)}</small>` : ""}</div>
        ${s.icon ? `<div class="tile">${icon(s.icon)}</div><div class="burst"><i></i><i></i><i></i></div>` : ""}
      </div>
      <div class="h title fit">${md(s.title)}</div>
      ${s.card ? `<div class="card"><div class="t fit">${mdText(s.card)}</div></div>` : ""}
      ${s.punch ? `<div class="h punch"><mark>${esc(s.punch)}</mark></div>` : ""}
    </div>`,

  app: (s) => `
    <div class="hill"></div>
    <div class="content">
      <div class="h title fit">${md(s.title)}</div>
      <div class="row">
        <div class="col">
          ${(s.text || []).map((t) => `<div class="t${s._format === "story" ? "" : " fit"}">${mdText(t)}</div>`).join("")}
          ${s.sticker ? `<div class="sticker">${esc(s.sticker)}</div>` : ""}
        </div>
        ${s.screen ? `<div class="phone"><img src="${url(s.screen)}"></div>` : ""}
      </div>
    </div>`,

  // Story «Por si te lo perdiste»: the recovered feed post's cover (rendered slide 01.png) as a tilted card
  recycle: (s) => `
    <div class="hill"></div>${s.flag === false ? "" : flagDeco.replace('"corner"', '"corner sm"')}
    <div class="content">
      <div class="h title fit">${md(s.title)}</div>
      <div class="post"><img src="${url(s.post)}"></div>
      ${s.kicker ? `<div class="h kicker"><span>${md(s.kicker)}</span></div>` : ""}
    </div>`,

  // Quiz (daily test): question + 3 options A/B/C. With "answer" (0-2) the right option goes lime with ✓,
  // the others fade, and "note" explains it. Fields: tag, title, options[3], answer, note, kicker
  quiz: (s) => `
    <div class="hill"></div>
    <div class="content">
      ${s.tag ? `<div class="qtag">${s.tagIcon ? icon(s.tagIcon) : ""}<span>${md(s.tag)}</span></div>` : ""}
      <div class="h title fit">${md(s.title)}</div>
      <div class="opts${s.answer == null ? "" : " answered"}">${(s.options || []).map((o, k) => {
        const st = s.answer == null ? "" : (k === s.answer ? "ok" : "no");
        return `<div class="opt ${st}"><b>${"ABC"[k]}</b><div class="t">${mdText(o)}</div>${st === "ok" ? "<i>✓</i>" : ""}</div>`;
      }).join("")}</div>
      ${s.note ? `<div class="qnote t">${mdText(s.note)}</div>` : ""}
      ${s.kicker ? `<div class="h qkick"><mark>${md(s.kicker)}</mark></div>` : ""}
    </div>`,

  // Quiz solutions (feed carousel): "rows": [{"n": 1, "letter": "B", "text": "3 minutos"}, …], "title", "kicker"
  answers: (s) => `
    <div class="hill"></div>
    <div class="content">
      <div class="h title fit">${md(s.title)}</div>
      <div class="sols">${(s.rows || []).map((r) => `<div class="sol"><span class="n">${esc(r.n)}</span><b>${esc(r.letter)}</b><div class="t">${mdText(r.text)}</div></div>`).join("")}</div>
      ${s.kicker ? `<div class="h qkick"><mark>${md(s.kicker)}</mark></div>` : ""}
    </div>`,

  cta: (s) => `
    <div class="hill"></div>
    <div class="content">
      <div class="h title fit">${md(s.title)}</div>
      ${s.comment ? `<div class="comment"><div class="av">${esc(s.comment.avatar || s.comment.user.replace("@", "")[0].toUpperCase())}</div>
        <div class="t"><strong>${esc(s.comment.user)}</strong> ${mdText(s.comment.text)}</div></div>` : ""}
      <div class="sign">
        ${logo(s._theme, "big")}
        <div class="h slogan">${md(s.slogan || "Cada partida, **un torneo.**")}</div>
        <div class="url">${esc(s.url || "bolaperdida.es")}</div>
      </div>
    </div>`,
};

// Shrink every .fit element a little at a time until the content box stops overflowing.
// (layout boxes only: rotated stickers may poke out a few px on purpose)
const OVERFLOW = `const over = (c) => Math.max(...[...c.children].map((e) => e.offsetTop + e.offsetHeight)) > c.clientHeight + 1 || [...c.querySelectorAll('.title mark')].some((m) => m.offsetLeft + m.offsetWidth > c.clientWidth + 4);`;
const FIT_SCRIPT = OVERFLOW + `
  for (const c of document.querySelectorAll('.content')) {
    const fits = [...c.querySelectorAll('.fit')];
    for (let k = 0; k < 60 && over(c); k++)
      for (const el of fits) el.style.fontSize = (parseFloat(getComputedStyle(el).fontSize) * 0.97) + 'px';
  }`;

function page(spec, s, i, n) {
  const [w, h] = SIZES[spec.format || "feed"];
  const css = fs.readFileSync(path.join(TOOL, "style.css"), "utf8")
    .replaceAll("{{FONTS}}", url("brand/fonts"))
    .replaceAll("{{TOOL}}", "file://" + TOOL);
  const lay = LAYOUTS[s.layout];
  if (!lay) throw new Error(`slide ${i + 1}: unknown layout "${s.layout}" (${Object.keys(LAYOUTS).join(", ")})`);
  const theme = s.theme || spec.theme || "dark";
  s = { ...s, _theme: theme, _format: spec.format || "feed" };
  const showHeader = s.layout !== "cta" || s.header === true;
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
    <div class="slide ${theme} ${s.layout} ${spec.format === "story" ? "story" : ""} ${s.punch ? "has-punch" : ""} ${s.bg ? "has-photo" : ""} ${s.stack === "top" ? "stack-top" : ""}" style="--w:${w}px; --h:${h}px">
      ${photo(s)}${showHeader ? header(s, i, n) : ""}${lay(s)}
    </div></body></html>`;
}

(async () => {
  const args = process.argv.slice(2);
  const specPath = args.find((a) => !a.startsWith("--"));
  if (!specPath) { console.error("usage: node tools/carousel/render.js posts/<slug>/slides.json [--only 1,3]"); process.exit(1); }
  const oi = args.indexOf("--only");
  const only = oi >= 0 ? args[oi + 1].split(",").map(Number) : null;
  const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
  const outDir = path.resolve(path.dirname(specPath), spec.output || "output");
  fs.mkdirSync(outDir, { recursive: true });
  const [w, h] = SIZES[spec.format || "feed"];
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "carousel-"));

  const browser = await chromium.launch();
  const pg = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  const files = [];
  for (const [i, s] of spec.slides.entries()) {
    const out = path.join(outDir, String(i + 1).padStart(2, "0") + ".png");
    files.push(out);
    if (only && !only.includes(i + 1)) continue;
    const html = path.join(tmp, `s${i + 1}.html`);
    fs.writeFileSync(html, page(spec, s, i, spec.slides.length));
    await pg.goto("file://" + html);
    await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate(FIT_SCRIPT);
    const over = await pg.evaluate(OVERFLOW + `[...document.querySelectorAll(".content")].some(over)`);
    if (over) console.warn(`  ! slide ${i + 1}: text still overflows, shorten the copy`);
    await pg.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } });
    console.log("  " + path.relative(ROOT, out));
  }
  await browser.close();
  if (!process.env.KEEP) fs.rmSync(tmp, { recursive: true, force: true }); else console.log(tmp);

  // contact sheet for review (ImageMagick)
  try {
    const sheet = path.join(outDir, "contact-sheet.jpg");
    execFileSync("montage", [...files.filter(fs.existsSync), "-tile", "5x", "-geometry", "432x+12+12", "-background", "#222", "-quality", "85", sheet]);
    console.log("  " + path.relative(ROOT, sheet));
  } catch (e) { console.warn("  (no contact sheet: ImageMagick montage not available)"); }
})();
