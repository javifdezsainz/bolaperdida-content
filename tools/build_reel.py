#!/usr/bin/env python3
"""Build a house-style reel from a timeline JSON (stills + app screens + end card + VO + captions).

Usage:
  python3 tools/build_reel.py reels/<slug>/timeline.json

Timeline JSON:
{
  "out": "reels/<slug>/output/<name>.mp4",
  "voiceover": "reels/<slug>/assets/voiceover.mp3",
  "words": "reels/<slug>/assets/voiceover.words.json",
  "duration": 33.6,
  "captions_until": 26.3,             # no captions after this time
  "no_captions": [[21.2, 24.15]],     # optional: windows without captions (e.g. the end card)
  "vo_pauses": [[24.0, 0.35]],        # optional: insert silence into the VO (word times shift too)
  "shots": [
    {"src": "...jpg", "start": 0, "end": 2.3, "z": [1.15, 1.0], "focus": [0.5, 0.4], "label": "LUNES"},
    {"src": "...webp", "start": 18.1, "end": 19.5, "card": {"crop_y": [0, 300]}}   # app screen on green
  ]
}
- Photo shots are scaled to cover 1080x1920, then zoomed from z[0] to z[1] toward focus (x, y in 0..1).
- "screen" shots: {"screen": {"crop_y": [y0, y1]}} full-bleed phone screenshot (iPhone proportion), vertical pan; add "band": true
  for a dark band behind the captions; "spot" zooms toward one part of the screen and dims the rest (see spotlight()).
- "frames" shots play pre-rendered 1080x1920 frames: {"frames": "dir/%04d.png", "start": a, "end": b}; frame k = (t - start) * 30
  (holds the last one). For animations built outside this tool (e.g. a mock app with swipes); captions still go on top.
- "card" shots show a 780-wide app screenshot on brand green, panned vertically from crop_y[0] to crop_y[1].
- "label": small lime-on-green tag top-left (y 290); "label_y" (per shot or timeline) moves it, e.g. 1180 just above the captions.
- "tag": {"num": "3", "name": "EL DE LAS EXCUSAS"} big lime number + white caps name (list reels); "tag_y" = block centre (default 1180);
  "plate": true puts the name on a green plate, "right" = max x of the name.
- Optional per shot: "crop": [x0, y0, x1, y1] (0..1) uses only that part of the image (e.g. one photo of a collage);
  "cap_y": caption centre y for this shot (default 1440); "title": {"lines": ["INVICTO DESDE *2019*"], "y": 330, "size": 150,
  "from": 12.4, "until": 13.0, "accent": "#E5484D"} big Barlow 800 on-screen text (words in *stars* in lime, or in "accent"),
  shown from "from" to "until" (absolute s, default whole shot); "title" may also be a list of such specs.
- Format B (sketch): "subs": [[start, end, "text"], ...] replaces the word captions with film-style subtitles
  (sentence case, Barlow 700 ~60 px, white with dark outline, at "sub_y" (default 1430), wrapped to 2 lines, no lime box);
  per shot "timer": {"t0": 171, "t1": 180, "from": 0, "until": 4.6, "x": 80, "y": 300, "size": 120} draws a ticking
  m:ss stopwatch from t0 to t1 seconds (blinks red once it reaches t1).
  "subs_off": [[a, b], ...] goes back to the lime word captions in those windows (e.g. the app part); "subs_style": "doc" = sober
  documentary subtitles (Inter, no outline, soft shadow).
- "doc": [{"x": 80, "y": 300, "from": s, "until": s, "bar": true, "align": "left", "lines": [["ANDRÉS", 54, 700], ["Hándicap 22", 40, 400]]}]
  per shot: small sober documentary titles ([text, size, weight] per line) that fade in and out.
- "talk": {"src": "abierta.jpg", "box": [x0, y0, x1, y1] (px), "from": s, "to": s} makes a puppet talk: "src" of the shot = mouth
  closed, talk.src = same picture with the mouth open; only the box is swapped, following the voice (tools/puppet_talk.py).
- "stamp": {"ok": false, "at": s} pops a red ✗ / lime ✓ badge at the right end of the tag. "confetti": true = brand confetti.
- "list" shots: a handwritten paper list over the blurred "src": {"list": {"title": "...", "items": [...], "done": [0], "strike": 1,
  "strike_at": s, "hl": 2, "hl_at": s, "check": 3, "check_at": s}}: "done" already crossed out, "strike" gets crossed out live,
  "hl" lime highlighter on the current item, "check" gets a ✓. (0-based indexes, absolute seconds.)
- Captions: 1–3 words per chunk, Barlow caps, white, active word in a lime box (#C8F25A, text #0B3D2E), at y≈1440.
Frames are drawn with Pillow and piped to ffmpeg (H.264 + AAC, 30 fps). The VO is loudness-normalised to -16 LUFS / -1.5 dBTP.
"""
import json, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
GREEN, LIME, DGREEN, WHITE = (11, 61, 46), (200, 242, 90), (11, 61, 46), (255, 255, 255)
FONT = "brand/fonts/barlow-condensed-700.ttf"
FONT800 = "brand/fonts/barlow-condensed-800.ttf"
CAP_Y = 1440


def ensure_font():
    import os
    from fontTools.ttLib import TTFont
    for ttf in (FONT, FONT800):
        if not os.path.exists(ttf):
            f = TTFont(ttf.replace(".ttf", ".woff2")); f.flavor = None; f.save(ttf)


def ease(t):
    return t * t * (3 - 2 * t)


_cache = {}
def load(src, crop=None):
    key = (src, tuple(crop) if crop else None)
    if key not in _cache:
        im = Image.open(src).convert("RGB")
        if crop:
            x0, y0, x1, y1 = crop
            im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        _cache[key] = im
    return _cache[key]


def opened(sh):
    """Closed-mouth picture with only the mouth box taken from the open-mouth one (feathered edge)."""
    if "_open" not in sh:
        c, o = load(sh["src"]), load(sh["talk"]["src"])
        o = o.resize(c.size, Image.LANCZOS)
        x0, y0, x1, y1 = sh["talk"]["box"]
        m = Image.new("L", c.size, 0)
        ImageDraw.Draw(m).rectangle((x0 + 24, y0 + 24, x1 - 24, y1 - 24), fill=255)
        sh["_open"] = Image.composite(o, c, m.filter(ImageFilter.GaussianBlur(11)))
    return sh["_open"]


def photo_frame(sh, p, mouth=False):
    im = opened(sh) if mouth else load(sh["src"], sh.get("crop"))
    s = max(W / im.width, H / im.height)
    z0, z1 = sh.get("z", [1.0, 1.06])
    z = z0 + (z1 - z0) * ease(p)
    cw, ch = W / (s * z), H / (s * z)
    fx, fy = sh.get("focus", [0.5, 0.5])
    # move the window centre from the image centre (at z=1) toward the focus as we zoom in
    k = 0 if max(z0, z1) == 1 else (z - 1) / (max(z0, z1) - 1)
    cx = im.width / 2 + (fx * im.width - im.width / 2) * k
    cy = im.height / 2 + (fy * im.height - im.height / 2) * k
    if "pan" in sh:  # explicit centre path [[x0,y0],[x1,y1]] in 0..1
        (ax, ay), (bx, by) = sh["pan"]
        cx = (ax + (bx - ax) * ease(p)) * im.width
        cy = (ay + (by - ay) * ease(p)) * im.height
    cx = min(max(cx, cw / 2), im.width - cw / 2)
    cy = min(max(cy, ch / 2), im.height - ch / 2)
    box = (max(cx - cw / 2, 0), max(cy - ch / 2, 0), min(cx + cw / 2, im.width), min(cy + ch / 2, im.height))
    return im.resize((W, H), Image.LANCZOS, box=box)


def frames_frame(sh, t):
    import glob, os
    if "_n" not in sh:
        sh["_n"] = len(glob.glob(sh["frames"].replace("%04d", "*")))
    k = min(int(round((t - sh["start"]) * FPS)), sh["_n"] - 1)
    return Image.open(sh["frames"] % k).convert("RGB")


def screen_frame(sh, p):
    """Full-bleed phone screenshot: keeps the iPhone proportion (width = 1080), pans vertically."""
    im = load(sh["src"])
    s = W / im.width
    vis = H / s
    y0, y1 = sh["screen"].get("crop_y", [0, 0])
    y = min(max(y0 + (y1 - y0) * ease(p), 0), max(im.height - vis, 0))
    return im.resize((W, H), Image.LANCZOS, box=(0, y, im.width, y + vis))


def spotlight(f, sh, t):
    """Point the viewer at one part of an app screen: zoom toward it, dim the rest, lime outline.
    "spot": {"rect": [x0, y0, x1, y1] (px of the source screenshot), "from": abs s, "ramp": 0.4,
             "zoom": 1.2 (capped so the rect fits the width), "dim": 0.6}. Hold shots static (no crop_y pan) when using it."""
    sp = sh["spot"]
    k = ease(min(max((t - sp.get("from", sh["start"])) / sp.get("ramp", 0.4), 0), 1))
    if k <= 0:
        return f
    im = load(sh["src"])
    sc = W / im.width
    ycrop = sh["screen"].get("crop_y", [0, 0])[0]
    x0, y0, x1, y1 = sp["rect"]
    r = [x0 * sc, (y0 - ycrop) * sc, x1 * sc, (y1 - ycrop) * sc]
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    zmax = max(1.0, min(sp.get("zoom", 1.2), (W - 40) / (r[2] - r[0] + 20)))  # the rect always fits the width
    z = 1 + (zmax - 1) * k
    tx, ty = cx, cy  # zoom in place: scaling about a point inside the frame never exposes an edge
    # new = (old - c) * z + t  →  old = new / z + (c - t / z)
    f = f.transform((W, H), Image.AFFINE, (1 / z, 0, cx - tx / z, 0, 1 / z, cy - ty / z), Image.BICUBIC)
    nr = [(r[0] - cx) * z + tx, (r[1] - cy) * z + ty, (r[2] - cx) * z + tx, (r[3] - cy) * z + ty]
    pad, rad = 10, 34
    nr = [nr[0] - pad, nr[1] - pad, nr[2] + pad, nr[3] + pad]
    shade = Image.new("L", (W, H), int(255 * sp.get("dim", 0.6) * k))
    ImageDraw.Draw(shade).rounded_rectangle(nr, rad, fill=0)
    f.paste((0, 0, 0), (0, 0), shade)
    if k > 0.5:
        ImageDraw.Draw(f).rounded_rectangle(nr, rad, outline=LIME, width=8)
    return f


HAND = "brand/fonts/caveat-brush.ttf"


def _wobble(i, x0, x1, y):
    import math
    return [(x, y + 5 * math.sin(x / 47 + i * 2) + 3 * math.sin(x / 19 + i) - (x - x0) * .025) for x in range(int(x0), int(x1) + 1, 6)]


def list_frame(sh, t):
    L = sh["list"]; q = 2
    if "_bg" not in sh:
        im = photo_frame({"src": sh["src"], "z": [1.12, 1.12], "focus": sh.get("focus", [.5, .5])}, 0).filter(ImageFilter.GaussianBlur(16))
        sh["_bg"] = Image.blend(im, Image.new("RGB", (W, H), (7, 20, 15)), .28)
    # settled frames are identical: reuse them (drawing the page at 2x is slow)
    marks = [(sh["start"], .22)] + [(L[k], d) for k, d in (("hl_at", .3), ("strike_at", .28), ("check_at", .25)) if k in L]
    key = tuple(round(min(max((t - a) / d, 0), 1), 4) for a, d in marks) + (t >= L.get("check_at", 1e9),)
    if sh.get("_key") == key:
        return sh["_last"].copy()
    f = sh["_bg"].copy()
    pw, ph = 900, 960
    pg = Image.new("RGBA", (pw * q, ph * q), (250, 246, 232, 255)); d = ImageDraw.Draw(pg)
    tf, itf = ImageFont.truetype(HAND, 104 * q), ImageFont.truetype(HAND, 76 * q)
    ink, red = (24, 44, 38), (222, 52, 58)
    top, step = 300, 160
    for k in range(5):
        d.line((0, (top + 58 + k * step - step) * q, pw * q, (top + 58 + k * step - step) * q), fill=(190, 210, 215), width=3 * q)
    d.line((92 * q, 0, 92 * q, ph * q), fill=(236, 170, 165), width=3 * q)
    d.text((120 * q, 62 * q), L["title"], font=tf, fill=ink)
    for k, it in enumerate(L["items"]):
        cy = (top + k * step) * q; x = 120 * q; tw = d.textlength(it, font=itf)
        if L.get("hl") == k:
            g = ease(min(max((t - L.get("hl_at", sh["start"])) / .3, 0), 1))
            if g > 0:
                d.rounded_rectangle((x - 16 * q, cy - 46 * q, x - 16 * q + (tw + 32 * q) * g, cy + 50 * q), 18 * q, fill=LIME)
        num = f"{k + 1}"
        d.text((46 * q, cy), num, font=itf, fill=red, anchor="mm")
        d.text((x, cy), it, font=itf, fill=ink, anchor="lm")
        g = 1 if k in L.get("done", []) else ease(min(max((t - L["strike_at"]) / .28, 0), 1)) if L.get("strike") == k else 0
        if g > 0:
            pts = _wobble(k, x - 18 * q, x - 18 * q + (tw + 36 * q) * g, cy + 6 * q)
            if len(pts) > 1:
                d.line(pts, fill=red, width=11 * q, joint="curve")
        if L.get("check") == k and t >= L["check_at"]:
            g = ease(min((t - L["check_at"]) / .25, 1)); a, b, c = (x + tw + 26 * q, cy + 4 * q), (x + tw + 52 * q, cy + 34 * q), (x + tw + 106 * q, cy - 46 * q)
            m = min(g / .35, 1); d.line([a, (a[0] + (b[0] - a[0]) * m, a[1] + (b[1] - a[1]) * m)], fill=(20, 130, 80), width=15 * q)
            if g > .35:
                m = (g - .35) / .65; d.line([b, (b[0] + (c[0] - b[0]) * m, b[1] + (c[1] - b[1]) * m)], fill=(20, 130, 80), width=15 * q)
    e = 1 - ease(min((t - sh["start"]) / .22, 1)) if not L.get("still") else 0  # slides up into place
    pg = pg.rotate(1.6, Image.BICUBIC, expand=True); pg = pg.resize((pg.width // q, pg.height // q), Image.LANCZOS)
    x, y = (W - pg.width) // 2, 330 + int(260 * e)
    a = Image.new("L", (W, H), 0); a.paste(pg.getchannel("A").point(lambda v: v * 120 // 255), (x + 8, y + 22))
    f.paste((0, 0, 0), (0, 0), a.filter(ImageFilter.GaussianBlur(20)))
    f.paste(pg, (x, y), pg)
    sh["_key"], sh["_last"] = key, f
    return f.copy()


def card_frame(sh, p):
    im = load(sh["src"])
    c = sh["card"]
    dw, dh, top = 760, 1060, 290
    scale = dw / im.width
    ch = dh / scale
    y0, y1 = c.get("crop_y", [0, 0])
    y = y0 + (y1 - y0) * ease(p)
    crop = im.resize((dw, dh), Image.LANCZOS, box=(0, y, im.width, y + ch))
    f = Image.new("RGB", (W, H), GREEN)
    mask = Image.new("L", (dw, dh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, dw - 1, dh - 1), 44, fill=255)
    sh_ = Image.new("L", (dw + 80, dh + 80), 0)
    ImageDraw.Draw(sh_).rounded_rectangle((40, 50, dw + 40, dh + 50), 44, fill=120)
    f.paste((0, 0, 0), ((W - dw) // 2 - 40, top - 40), sh_.filter(ImageFilter.GaussianBlur(18)))
    f.paste(crop, ((W - dw) // 2, top), mask)
    return f


def label(f, text, y=290):
    d = ImageDraw.Draw(f)
    font = ImageFont.truetype(FONT, 64)
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    x = 60
    d.rounded_rectangle((x, y, x + r - l + 44, y + 92), 18, fill=DGREEN)
    d.text((x + 22 - l, y + 46 - (t + b) / 2), text, font=font, fill=LIME)


def tag(f, spec, y=1180):
    """List-reel tag: a big lime number with the item name in white caps beside it (e.g. «3  EL DE LAS EXCUSAS»).
    spec = {"num": "3", "name": "EL DE LAS EXCUSAS"}; y = vertical centre of the block."""
    d = ImageDraw.Draw(f)
    nf = ImageFont.truetype(FONT800, 240)
    tf = ImageFont.truetype(FONT800, 74)
    num = str(spec["num"])
    l, t, r, b = d.textbbox((0, 0), num, font=nf)
    nw = r - l
    x = 60
    d.text((x - l, y - (t + b) / 2), num, font=nf, fill=LIME, stroke_width=8, stroke_fill=(7, 20, 15))
    # name: wrap to 2 lines in the space right of the number
    maxw = spec.get("right", W - 60) - (x + nw + 34)
    words, lines, cur = spec["name"].split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=tf) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    lines.append(cur)
    lh = 78
    ty = y - lh * len(lines) / 2
    if spec.get("plate"):  # brand-green plate behind the name (light backgrounds)
        tw = max(d.textlength(ln, font=tf) for ln in lines)
        d.rounded_rectangle((x + nw + 12, ty - 14, x + nw + 34 + tw + 24, ty + lh * len(lines) + 14), 20, fill=DGREEN)
    for i, ln in enumerate(lines):
        l2, t2, r2, b2 = d.textbbox((0, 0), ln, font=tf)
        d.text((x + nw + 34 - l2, ty + i * lh + (lh - (b2 - t2)) / 2 - t2), ln, font=tf, fill=WHITE,
               stroke_width=0 if spec.get("plate") else 6, stroke_fill=(7, 20, 15))


def stamp(f, spec, t, y=1180):
    """Round badge that pops in at spec["at"]: red with a white ✗, or lime with a green ✓."""
    k = (t - spec["at"]) / 0.2
    if k < 0:
        return
    s = 1.0 if k >= 1 else 1.7 - 0.7 * ease(k)
    q, S = 3, 170  # supersampled for clean diagonals
    b = Image.new("RGBA", (S * q, S * q), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    col, ink = (LIME, DGREEN) if spec["ok"] else ((229, 72, 77), WHITE)
    d.ellipse((6, 6, S * q - 6, S * q - 6), fill=col, outline=(7, 20, 15), width=18)
    u = S * q / 100
    segs = [[(27, 53), (43, 69), (74, 35)]] if spec["ok"] else [[(32, 32), (68, 68)], [(68, 32), (32, 68)]]
    for sg in segs:
        pts = [(a * u, c * u) for a, c in sg]
        d.line(pts, fill=ink, width=int(11 * u), joint="curve")
        for a, c in pts:
            d.ellipse((a - 5.5 * u, c - 5.5 * u, a + 5.5 * u, c + 5.5 * u), fill=ink)
    b = b.resize((int(S * s), int(S * s)), Image.LANCZOS)
    if k < 1:
        b.putalpha(b.getchannel("A").point(lambda v: int(v * min(1, .35 + k))))
    f.paste(b, (spec.get("x", 930) - b.width // 2, y - b.height // 2), b)


def confetti(f, t, n=90):
    import math, random
    r = random.Random(7); d = ImageDraw.Draw(f)
    for i in range(n):
        x0, v, w, ph = r.uniform(0, W), r.uniform(330, 620), r.uniform(14, 26), r.uniform(0, 6.28)
        y = (r.uniform(-1500, H) + v * t) % (H + 80) - 40
        x = x0 + 40 * math.sin(2.2 * t + ph); a = 3.5 * t + ph; h = w * .55 * abs(math.cos(4 * t + ph)) + 3
        c, s_ = math.cos(a), math.sin(a)
        d.polygon([(x + p_ * c - q_ * s_, y + p_ * s_ + q_ * c) for p_, q_ in ((-w, -h), (w, -h), (w, h), (-w, h))],
                  fill=(LIME, WHITE, (207, 227, 217), (229, 72, 77))[i % 4])


def title(f, spec):
    """Big on-screen text (hook / punchline). Words wrapped in *stars* are lime. Lines centred."""
    d = ImageDraw.Draw(f)
    size = spec.get("size", 150)
    font = ImageFont.truetype(FONT800, size)
    y = spec.get("y", 330)
    for line in spec["lines"]:
        toks = line.split(" ")
        acc = tuple(int(spec["accent"].lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) if spec.get("accent") else LIME
        segs = [(t.strip("*"), acc if t.startswith("*") else WHITE) for t in toks]
        space = d.textlength(" ", font=font)
        widths = [d.textlength(t, font=font) for t, _ in segs]
        x = (W - (sum(widths) + space * (len(segs) - 1))) / 2
        for (t, col), w in zip(segs, widths):
            d.text((x, y), t, font=font, fill=col, stroke_width=max(4, size // 22), stroke_fill=(7, 20, 15))
            x += w + space
        y += int(size * 1.0)


def clean(w):
    return re.sub(r"[.,:;…!¡]+", "", w).upper()


SMALL = {"y", "a", "de", "el", "la", "los", "las", "un", "una", "en", "que", "se", "tu", "con", "del", "al", "no"}


def chunks(words):
    """1-3 words per chunk; break at punctuation; never end a 3-word chunk on a small word (de, un, la...)."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.,:?!…]$", w["word"]):
            out.append(cur); cur = []
        elif len(cur) == 3:
            if re.sub(r"[^\wáéíóúñü]", "", cur[-1]["word"].lower()) in SMALL:
                out.append(cur[:2]); cur = cur[2:]
            else:
                out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def band(f, cy=CAP_Y):
    """Dark translucent band behind the captions, used over app UI so text never fights UI text."""
    ov = Image.new("RGBA", (W, 200), (7, 20, 15, 190))
    f.paste(ov, (0, cy - 100), ov)


def captions(f, chs, t, CAP_Y=CAP_Y):
    # the latest chunk that has started; hold it until 0.25 s after its last word
    started = [c for c in chs if c[0]["start"] - 0.05 <= t]
    if not started or t >= started[-1][-1]["end"] + 0.25:
        return
    ch = started[-1]
    d = ImageDraw.Draw(f)
    font = ImageFont.truetype(FONT, 92)
    toks = [clean(w["word"]) for w in ch]
    gap = 26
    sizes = [d.textbbox((0, 0), s, font=font) for s in toks]
    widths = [b[2] - b[0] for b in sizes]
    total = sum(widths) + gap * (len(toks) - 1)
    x = (W - total) / 2
    active = max((k for k, w in enumerate(ch) if w["start"] - 0.05 <= t), default=0)
    for k, s in enumerate(toks):
        l, tp, r, bt = sizes[k]
        if k == active:
            d.rounded_rectangle((x - 16, CAP_Y - 62, x + widths[k] + 16, CAP_Y + 62), 16, fill=LIME)
            d.text((x - l, CAP_Y - (tp + bt) / 2), s, font=font, fill=DGREEN)
        else:
            d.text((x - l, CAP_Y - (tp + bt) / 2), s, font=font, fill=WHITE, stroke_width=6, stroke_fill=(0, 0, 0))
        x += widths[k] + gap


def subtitle(f, text, y=1430):
    """Film-style subtitle: sentence case, white with a dark outline, centred, wrapped to 900 px."""
    d = ImageDraw.Draw(f)
    font = ImageFont.truetype(FONT, 62)
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) > 900 and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    lines.append(cur)
    lh = 72
    y0 = y - lh * (len(lines) - 1) / 2
    for i, ln in enumerate(lines):
        l, t, r, b = d.textbbox((0, 0), ln, font=font)
        x = (W - (r - l)) / 2 - l
        yy = y0 + i * lh - (t + b) / 2
        d.text((x + 3, yy + 4), ln, font=font, fill=(0, 0, 0, 120), stroke_width=5, stroke_fill=(0, 0, 0))
        d.text((x, yy), ln, font=font, fill=WHITE, stroke_width=5, stroke_fill=(7, 20, 15))


_inter = {}
def inter(size, weight):
    import os
    if (size, weight) not in _inter:
        p = "/tmp/inter-wght.ttf"
        if not os.path.exists(p):
            from fontTools.ttLib import TTFont
            ft = TTFont("brand/fonts/inter-latin-wght.woff2"); ft.flavor = None; ft.save(p)
        fo = ImageFont.truetype(p, size); fo.set_variation_by_axes([weight]); _inter[size, weight] = fo
    return _inter[size, weight]


def _soft(f, draw, k=1.0):
    """Draw white text through a mask (opacity k) over a soft dark shadow."""
    m = Image.new("L", (W, H), 0); draw(ImageDraw.Draw(m))
    bx = m.getbbox()
    if not bx:
        return
    bx = (max(bx[0] - 40, 0), max(bx[1] - 40, 0), min(bx[2] + 40, W), min(bx[3] + 40, H)); m = m.crop(bx)
    f.paste((0, 0, 0), bx, m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(min(v * 1.7, 215) * k)))
    f.paste((246, 246, 244), bx, m.point(lambda v: int(v * k)))


def subtitle_doc(f, text, y=1430):
    font = inter(50, 500); lines = [""]
    for w in text.split():
        if font.getlength((lines[-1] + " " + w).strip()) > 800 and lines[-1]: lines.append(w)
        else: lines[-1] = (lines[-1] + " " + w).strip()
    if len(lines) == 2:  # balance the two lines (no orphan word)
        ws = text.split()
        lines = min(([" ".join(ws[:k]), " ".join(ws[k:])] for k in range(1, len(ws))), key=lambda p: max(map(font.getlength, p)))
    _soft(f, lambda d: [d.text((W / 2, y + (i - (len(lines) - 1) / 2) * 66), ln, font=font, fill=255, anchor="mm") for i, ln in enumerate(lines)])


def doc_title(f, sp, t, sh):
    a, b = sp.get("from", sh["start"]), sp.get("until", sh["end"])
    if not a <= t < b:
        return
    k = ease(min((t - a) / .35, 1)) * (ease(min((b - t) / .2, 1)) if sp.get("fade_out") else 1)
    def draw(d):
        y = sp["y"]; top = y; mid = sp.get("align") == "center"
        for txt, size, wt in sp["lines"]:
            d.text((W / 2 if mid else sp["x"] + (26 if sp.get("bar") else 0), y), txt, font=inter(size, wt), fill=255, anchor="mt" if mid else "lt")
            y += int(size * 1.36)
        if sp.get("bar"):
            d.rectangle((sp["x"], top - 4, sp["x"] + 4, y - 8), fill=255)
    _soft(f, draw, k)


def timer(f, spec, t):
    """Ticking stopwatch m:ss from t0 to t1 over [from, until]; blinks red at t1."""
    a, b = spec.get("from", 0), spec["until"]
    t0, t1 = spec["t0"], spec["t1"]
    hold = spec.get("hold", 0.6)  # reach t1 this long before "until"
    k = min(max((t - a) / max(b - a - hold, 0.01), 0), 1)
    v = int(t0 + (t1 - t0) * k + 1e-6)
    if v >= t1 and int((t - a) * 4) % 2 == 1:
        return
    col = (229, 72, 77) if v >= t1 else WHITE
    d = ImageDraw.Draw(f)
    font = ImageFont.truetype(FONT800, spec.get("size", 120))
    txt = f"{v // 60}:{v % 60:02d}"
    x, y = spec.get("x", 80), spec.get("y", 300)
    d.text((x, y), txt, font=font, fill=col, stroke_width=6, stroke_fill=(7, 20, 15))


def main():
    ensure_font()
    tl = json.load(open(sys.argv[1]))
    words = json.load(open(tl["words"]))
    vo_src = tl["voiceover"]
    pauses = sorted(tl.get("vo_pauses", []))  # [[at_seconds, extra_seconds], ...] inserted silence
    if pauses:
        import numpy as np, wave
        raw = tl["out"].replace(".mp4", ".raw.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vo_src, "-ac", "1", "-ar", "48000", raw], check=True)
        with wave.open(raw) as wv:
            a = np.frombuffer(wv.readframes(wv.getnframes()), dtype=np.int16)
        # Snap each insertion point to the quietest 20 ms within ±0.2 s (never split a word) and fade 10 ms
        # either side, so the inserted silence can't chop a word onset or click.
        sr, win, fade = 48000, 960, 480
        e = np.convolve(a.astype(float) ** 2, np.ones(win) / win, "same")
        snapped = []
        for at, extra in pauses:
            lo, hi = max(int((at - 0.2) * sr), 0), min(int((at + 0.2) * sr), len(a) - 1)
            k = lo + int(np.argmin(e[lo:hi]))
            snapped.append((k, extra))
            words_at = k / sr
            print(f"vo pause {at:.2f}s -> {words_at:.3f}s (+{extra}s)")
        a = a.astype(float)
        parts, last = [], 0
        for k, extra in snapped:
            seg = a[last:k].copy(); seg[-fade:] *= np.linspace(1, 0, fade)
            if last: seg[:fade] *= np.linspace(0, 1, fade)
            parts += [seg, np.zeros(int(extra * sr))]; last = k
        seg = a[last:].copy(); seg[:fade] *= np.linspace(0, 1, fade); parts.append(seg)
        pauses = [[k / sr, extra] for k, extra in snapped]
        with wave.open(raw, "wb") as wv:
            wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(48000); wv.writeframes(np.concatenate(parts).astype(np.int16).tobytes())
        for w in words:
            sh_ = sum(e for at, e in pauses if at <= w["start"])
            w["start"] += sh_; w["end"] += sh_
        vo_src = raw
    chs = chunks(words)
    dur = tl["duration"]
    n = round(dur * FPS)
    vo_norm = tl["out"].replace(".mp4", ".vo.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vo_src, "-af",
                    "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000", "-ar", "48000", vo_norm], check=True)
    mouths = {}
    if any("talk" in s for s in tl["shots"]):
        from puppet_talk import flaps
        for k, s in enumerate(tl["shots"]):
            if "talk" in s:
                mouths[k] = flaps(vo_norm, FPS, talk=(s["talk"].get("from", s["start"]), s["talk"].get("to", s["end"])))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", vo_norm, "-filter_complex", f"[1:a]apad=whole_dur={dur}[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", str(dur), "-movflags", "+faststart",
                           tl["out"]], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        sh = next(s for s in tl["shots"] if s["start"] <= t < s["end"]) if t < tl["shots"][-1]["end"] else tl["shots"][-1]
        p = (t - sh["start"]) / (sh["end"] - sh["start"])
        f = list_frame(sh, t) if "list" in sh else frames_frame(sh, t) if "frames" in sh else card_frame(sh, p) if "card" in sh else screen_frame(sh, p) if "screen" in sh else photo_frame(sh, min(p, 1), any(sh is tl["shots"][k] and i < len(m) and m[i] for k, m in mouths.items()))
        if sh.get("confetti"):
            confetti(f, t - sh["start"])
        if "spot" in sh and "screen" in sh:
            f = spotlight(f, sh, t)
        if sh.get("tag"):
            tag(f, sh["tag"], sh.get("tag_y", tl.get("tag_y", 1180)))
        if sh.get("stamp"):
            stamp(f, sh["stamp"], t, sh.get("tag_y", tl.get("tag_y", 1180)))
        if sh.get("label"):
            label(f, sh["label"], sh.get("label_y", tl.get("label_y", 290)))
        tts = sh.get("title") or []
        for tt in (tts if isinstance(tts, list) else [tts]):
            if tt.get("from", sh["start"]) <= t < tt.get("until", 1e9):
                title(f, tt)
        if sh.get("timer") and sh["timer"].get("from", sh["start"]) <= t < sh["timer"]["until"]:
            timer(f, sh["timer"], t)
        cy = sh.get("cap_y", CAP_Y)
        off = any(a <= t < b for a, b in tl.get("no_captions", []))
        for sp in sh.get("doc", []):
            doc_title(f, sp, t, sh)
        if "subs" in tl and not any(a <= t < b for a, b in tl.get("subs_off", [])):
            for a_, b_, txt in tl["subs"]:
                if a_ <= t < b_:
                    if sh.get("band"):
                        band(f, sh.get("sub_y", tl.get("sub_y", 1430)))
                    (subtitle_doc if tl.get("subs_style") == "doc" else subtitle)(f, txt, sh.get("sub_y", tl.get("sub_y", 1430)))
        elif t < tl.get("captions_until", dur) and not off:
            if sh.get("band") and any(c[0]["start"] - 0.05 <= t < c[-1]["end"] + 0.25 for c in chs):
                band(f, cy)
            captions(f, chs, t, cy)
        ff.stdin.write(f.tobytes())
    ff.stdin.close(); ff.wait()
    import os; os.remove(vo_norm)
    if pauses: os.remove(vo_src)
    print(tl["out"])


if __name__ == "__main__":
    main()
