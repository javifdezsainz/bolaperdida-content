#!/usr/bin/env python3
"""Draw a comic page (1080x1920): panels with ink frames and speech balloons on paper.

  python3 tools/comic_page.py page.json out.png

page.json: {"panels": [{"src": "img.jpg" | null, "note": "text if src is null", "box": [x, y, w, h],
  "focus": [0.5, 0.5], "pad_top": 0 (extra sky, image px), "balloons": [{"text": "LINE 1\\nLINE 2", "at": [cx, cy], "tail": [x, y], "size": 60}]}]}
"tails": [[x, y], ...] in a balloon (besides "tail") = several people say it at once; "paper": [r, g, b] in the page = paper colour.
All coordinates are page pixels. Keep panels inside y 250-1520 (Instagram safe area) and text >= 56 px.
"""
import json, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageOps
S = 2
FONT = "brand/fonts/comic/patrick-hand-400.ttf"
PAPER, INK = (250, 247, 238), (22, 22, 22)


def wobble(pts, seed, amp=1.6):
    r = random.Random(seed); a, b = r.random() * 6, r.random() * 6; n = len(pts)
    return [(x + amp * S * math.sin(a + 9 * math.tau * i / n), y + amp * S * math.sin(b + 7 * math.tau * i / n)) for i, (x, y) in enumerate(pts)]


def rect_pts(x, y, w, h, k=60):
    c = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
    return [(p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k) for p, q in zip(c, c[1:]) for i in range(k)]


def balloon(d, b, seed):
    f = ImageFont.truetype(FONT, b.get("size", 60) * S)
    cx, cy = (v * S for v in b["at"])
    kw = dict(font=f, align="center", spacing=2 * S, stroke_width=S)
    l, t, r, bt = d.multiline_textbbox((cx, cy), b["text"], anchor="mm", **kw)
    rx, ry = (r - l) / 2 + 34 * S, (bt - t) / 2 + 24 * S
    # superellipse: rounder than a box, tighter than an ellipse
    sg = lambda v: math.copysign(abs(v) ** .62, v)
    pts = wobble([(cx + rx * sg(math.cos(u)), cy + ry * sg(math.sin(u))) for u in (math.tau * i / 240 for i in range(240))], seed)
    o, w, tails = 5 * S, 20 * S, []
    for tx, ty in ((x * S, y * S) for x, y in b.get("tails", [b["tail"]])):
        an = math.atan2(ty - cy, tx - cx)
        bx, by = cx + .75 * rx * math.cos(an), cy + .75 * ry * math.sin(an)
        tails.append([(bx - w * math.sin(an), by + w * math.cos(an)), (tx, ty), (bx + w * math.sin(an), by - w * math.cos(an))])
    d.line(pts + pts[:2], fill=INK, width=2 * o, joint="curve")
    for tail in tails:
        tx, ty = tail[1]
        d.line(tail, fill=INK, width=2 * o, joint="curve"); d.ellipse((tx - o, ty - o, tx + o, ty + o), fill=INK)
    d.polygon(pts, fill="white")
    for tail in tails: d.polygon(tail, fill="white")
    d.multiline_text((cx, cy), b["text"], fill=INK, stroke_fill=INK, anchor="mm", **kw)


def pad_top(im, n, band=50):
    """Add n px of sky by mirroring the blank top band, to make room for balloons."""
    if not n: return im
    out = Image.new("RGB", (im.width, im.height + n)); out.paste(im, (0, n)); src = im.crop((0, 0, im.width, band)); y, flip = n, True
    while y > 0:
        y -= band; out.paste(ImageOps.flip(src) if flip else src, (0, y)); flip = not flip
    return out


def render(page):
    im = Image.new("RGB", (1080 * S, 1920 * S), tuple(page.get("paper", PAPER))); d = ImageDraw.Draw(im)
    for i, p in enumerate(page["panels"]):
        x, y, w, h = (v * S for v in p["box"])
        if p.get("src"):
            im.paste(ImageOps.fit(pad_top(Image.open(p["src"]).convert("RGB"), p.get("pad_top", 0)), (w, h), Image.LANCZOS, centering=p.get("focus", [.5, .5])), (x, y))
        else:
            d.rectangle((x, y, x + w, y + h), fill=(232, 228, 216))
            d.multiline_text((x + w / 2, y + h * .7), p.get("note", ""), font=ImageFont.truetype(FONT, 40 * S), fill=(120, 115, 100), anchor="mm", align="center")
        q = wobble(rect_pts(x, y, w, h), i + 1); d.line(q + q[:2], fill=INK, width=8 * S, joint="curve")
    for i, p in enumerate(page["panels"]):
        for j, b in enumerate(p.get("balloons", [])): balloon(d, b, 10 * i + j)
    return im.resize((1080, 1920), Image.LANCZOS)


class Animator:
    """Frames of one page: panels fade in with a small push, balloons pop out of their tail.
    panel_at = [t, ...]; balloon_at = [[t, ...], ...] (absolute seconds, one list per panel)."""
    def __init__(self, page, panel_at, balloon_at):
        blank = lambda p: {**p, "balloons": []}
        self.paper = Image.new("RGB", (1080, 1920), tuple(page.get("paper", PAPER))); self.items = []; self.cache = {}
        full = render({**page, "panels": [blank(p) for p in page["panels"]]})
        for i, p in enumerate(page["panels"]):
            x, y, w, h = p["box"]; m = 9; box = (x - m, y - m, x + w + m, y + h + m)
            self.items.append((panel_at[i], .22, "panel", full.crop(box).convert("RGBA"), box[:2], None))
            for j, b in enumerate(p.get("balloons", [])):
                ly = Image.new("RGBA", (1080 * S, 1920 * S), (255, 255, 255, 0)); balloon(ImageDraw.Draw(ly), b, 10 * i + j)
                ly = ly.resize((1080, 1920), Image.LANCZOS); bb = ly.getbbox()
                self.items.append((balloon_at[i][j], .15, "balloon", ly.crop(bb), bb[:2], b["tail"]))
        self.items.sort(key=lambda v: v[0])

    def frame(self, t):
        ks = tuple(round(min(max((t - a) / d, 0), 1), 3) for a, d, *_ in self.items)
        if ks in self.cache: return self.cache[ks].copy()
        f = self.paper.copy()
        for k, (_, _, kind, im, (x, y), tail) in zip(ks, self.items):
            if k <= 0: continue
            e = 1 - (1 - k) ** 3
            if kind == "panel":
                if k < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * e)))
                f.paste(im, (x, y + int(24 * (1 - e))), im)
            else:
                z = 1 if k == 1 else .35 + .72 * e if k < .8 else 1.04
                g = im.resize((max(1, round(im.width * z)), max(1, round(im.height * z))), Image.LANCZOS) if z != 1 else im
                f.paste(g, (round(tail[0] + (x - tail[0]) * z), round(tail[1] + (y - tail[1]) * z)), g)
        self.cache = {ks: f}
        return f.copy()


def turn(old, new, k):
    """Page turn: the new page slides in from the right over the old one, with a soft shadow. k = 0..1"""
    e = k * k * (3 - 2 * k); x = round(1080 * (1 - e)); f = Image.new("RGB", (1080, 1920)); f.paste(old, (-round(300 * e), 0))
    if x > 0:
        sh = Image.linear_gradient("L").rotate(90).resize((90, 1920)).point(lambda v: v * 110 // 255)
        f.paste((20, 20, 20), (x - 90, 0), sh)
    f.paste(new, (x, 0))
    return f


if __name__ == "__main__":
    render(json.load(open(sys.argv[1]))).save(sys.argv[2])
