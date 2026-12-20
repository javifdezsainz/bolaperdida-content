#!/usr/bin/env python3
"""Mock «busco compañero» app (generic dating-app look, no real brand) for «Perfil de búsqueda»:
renders 0–11.4 s of the reel as 1080x1920 frames → assets/cards/%04d.png (played by build_reel.py "frames" shots)."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont

ROOT = "reels/2026-12-20-perfil-de-busqueda"
OUT = f"{ROOT}/assets/cards"
W, H, FPS, END = 1080, 1920, 30, 13.8
CX0, CY0, CW, CH = 60, 360, 960, 1020   # card box
os.makedirs(OUT, exist_ok=True)

TMP = "/tmp/claude-0/s/102649763599/scratchpad/"
def ttf(src, name):
    p = TMP + name
    if not os.path.exists(p):
        f = TTFont(src); f.flavor = None; f.save(p)
    return p
INTER = ttf("brand/fonts/inter-latin-wght.woff2", "inter-var.ttf")
BARLOW = "brand/fonts/barlow-condensed-800.ttf"
def inter(size, wght=b"Bold"):
    f = ImageFont.truetype(INTER, size); f.set_variation_by_name(wght); return f

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

def scaled(path, w):
    im = Image.open(path).convert("RGB")
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

def crop_at(im, oy):
    y = round((im.height - CH) * oy)
    return im.crop((0, y, CW, y + CH))

FULL = {}
PH = {}
for k, (v, oy) in {
    "ruben": ("01-ruben.jpg", 0.0), "lucia": ("02-lucia.jpg", 0.05), "toni_a": ("03a-toni-pro.jpg", 0.0),
    "toni_b": ("03b-toni-lago-edit.jpg", 0.0), "irene": ("04-irene.jpg", 0.0)}.items():
    FULL[k] = scaled(f"{ROOT}/assets/hook/{v}", CW); PH[k] = crop_at(FULL[k], oy)
PEOPLE = {
    "ruben": ("Rubén, 34", ["Hándicap 22", "Madrugador"]),
    "lucia": ("Lucía, 30", ["Hándicap 23", "Madrugadora"]),
    "toni": ("Toni, 38", ["Hándicap 9"]),
    "irene": ("Irene, 31", ["Hándicap 24", "Madrugadora"]),
}
MASK = Image.new("L", (CW, CH), 0); ImageDraw.Draw(MASK).rounded_rectangle((0, 0, CW - 1, CH - 1), 48, fill=255)
GRAD = Image.new("L", (CW, CH), 0)
gd = ImageDraw.Draw(GRAD)
for y in range(CH):
    k = max(0, (y - CH * 0.55) / (CH * 0.45)); gd.line((0, y, CW, y), fill=int(215 * k ** 1.3))

def card(who, photo, bars=None, busco=None, stamp=None, oy=None):
    c = (crop_at(FULL[photo], oy) if oy is not None else PH[photo]).copy()
    c.paste((0, 0, 0), (0, 0), GRAD)
    d = ImageDraw.Draw(c)
    name, chips = PEOPLE[who]
    base = CH - 60 if busco is None else CH - 60 - busco["h"]
    d.text((44, base - 190), name, font=inter(84, b"ExtraBold"), fill="white")
    x = 44
    for ch in chips:
        f = inter(40, b"SemiBold"); w = d.textlength(ch, font=f)
        d.rounded_rectangle((x, base - 80, x + w + 48, base - 14), 33, fill=None, outline="white", width=3)
        d.text((x + 24, base - 47), ch, font=f, fill="white", anchor="lm"); x += w + 68
    if bars:
        n, on = bars; bw = (CW - 48 - 12 * (n - 1)) / n
        for i in range(n):
            x0 = 24 + i * (bw + 12)
            d.rounded_rectangle((x0, 22, x0 + bw, 30), 4, fill=(255, 255, 255) if i == on else (150, 150, 150))
    if busco is not None:
        top = CH - busco["h"]
        d.rounded_rectangle((0, top, CW, CH + 60), 44, fill=(250, 249, 246))
        d.text((44, top + 50), "BUSCO", font=inter(40, b"Bold"), fill=(120, 120, 120))
        for i, item in enumerate(busco["items"]):
            y = top + 140 + i * 96
            d.ellipse((44, y - 26, 96, y + 26), fill=(46, 160, 90))
            d.line((58, y, 68, y + 11, 84, y - 12), fill="white", width=7)
            d.text((120, y), item, font=inter(54, b"SemiBold"), fill=(30, 30, 30), anchor="lm")
    if stamp:
        kind, a = stamp
        ov = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        r = 150 * (0.7 + 0.3 * a); cx, cy = (CW * 0.72, CH * 0.28) if kind == "no" else (CW * 0.28, CH * 0.28)
        col = (232, 62, 62, int(235 * a)) if kind == "no" else (46, 190, 100, int(235 * a))
        od.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, int(235 * a)), outline=col, width=14)
        if kind == "no":
            k = r * 0.45
            od.line((cx - k, cy - k, cx + k, cy + k), fill=col, width=26); od.line((cx - k, cy + k, cx + k, cy - k), fill=col, width=26)
        else:
            k = r * 0.5
            od.line((cx - k * 0.95, cy + k * 0.05, cx - k * 0.25, cy + k * 0.72, cx + k * 0.95, cy - k * 0.62), fill=col, width=30, joint="curve")
        c = Image.alpha_composite(c.convert("RGBA"), ov).convert("RGB")
    return c

def background():
    bg = Image.new("RGB", (W, H), (242, 240, 236))
    d = ImageDraw.Draw(bg)
    d.text((W / 2, 300), "Compañeros de golf cerca de ti", font=inter(40, b"SemiBold"), fill=(110, 110, 110), anchor="mm")
    return bg

SHADOW = Image.new("L", (CW + 120, CH + 120), 0)
ImageDraw.Draw(SHADOW).rounded_rectangle((60, 75, CW + 60, CH + 75), 48, fill=90)
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(24))

def place(bg, c, dx=0, rot=0, scale=1.0, alpha=1.0):
    c = c.convert("RGBA"); c.putalpha(MASK.point(lambda v: int(v * alpha)))
    sh = Image.new("RGBA", SHADOW.size, (0, 0, 0, 0)); sh.putalpha(SHADOW.point(lambda v: int(v * alpha)))
    layer = Image.new("RGBA", (CW + 120, CH + 120), (0, 0, 0, 0)); layer.alpha_composite(sh); layer.alpha_composite(c, (60, 60))
    if scale != 1: layer = layer.resize((round(layer.width * scale), round(layer.height * scale)), Image.LANCZOS)
    if rot: layer = layer.rotate(rot, Image.BICUBIC, expand=True)
    cx, cy = CX0 + CW / 2 + dx, CY0 + CH / 2 + abs(dx) * 0.08
    bg.paste(layer, (round(cx - layer.width / 2), round(cy - layer.height / 2)), layer)

def circle(path_key, d):
    im = PH[path_key].crop((CW / 2 - 330, 0, CW / 2 + 330, 660)).resize((d, d), Image.LANCZOS)
    m = Image.new("L", (d, d), 0); ImageDraw.Draw(m).ellipse((0, 0, d - 1, d - 1), fill=255)
    return im, m

def match(t):
    bg = Image.new("RGB", (W, H), (24, 26, 30))
    p = ease(t / 0.25)
    d = round(380 * (0.6 + 0.4 * p))
    for key, cx in (("ruben", W / 2 - 170), ("irene", W / 2 + 170)):
        im, m = circle(key, d)
        ring = Image.new("L", (d + 24, d + 24), 0); ImageDraw.Draw(ring).ellipse((0, 0, d + 23, d + 23), fill=255)
        bg.paste((255, 255, 255), (round(cx - d / 2 - 12), round(820 - d / 2 - 12)), ring)
        bg.paste(im, (round(cx - d / 2), round(820 - d / 2)), m)
    if t > 0.1:
        dr = ImageDraw.Draw(bg)
        f = ImageFont.truetype(BARLOW, round(170 * (0.8 + 0.2 * ease((t - 0.1) / 0.2))))
        dr.text((W / 2, 1180), "¡ES UN MATCH!", font=f, fill="white", anchor="mm")
    return bg

def frame(t):
    bg = background()
    if t < 5.45:                                   # Rubén, then his «busco» panel
        sc = 0.94 + 0.06 * ease(t / 0.3)
        busco = None
        if t >= 2.1:
            items = ["Hándicap 20–25"] + (["Madrugador/a"] if t >= 4.5 else [])
            busco = {"h": round(380 * ease((t - 2.1) / 0.3)), "items": items if t >= 2.25 else []}
        place(bg, card("ruben", "ruben", busco=busco), scale=sc)
    elif t < 7.6:                                  # Lucía → ✕
        place(bg, card("toni", "toni_a", bars=(2, 0)), scale=0.95)
        st = ("no", ease((t - 6.9) / 0.2)) if t >= 6.9 else None
        k = ease((t - 7.2) / 0.4)
        sc = 0.95 + 0.05 * ease((t - 5.45) / 0.25)
        place(bg, card("lucia", "lucia", stamp=st), dx=-1350 * k, rot=18 * k, scale=sc)
    elif t < 10.9:                                 # Toni: pro photo → lake photo (pan face → retriever) → ✕
        place(bg, card("irene", "irene"), scale=0.95)
        st = ("no", ease((t - 10.3) / 0.2)) if t >= 10.3 else None
        k = ease((t - 10.55) / 0.35)
        if t < 8.95:
            c = card("toni", "toni_a", bars=(2, 0))
        else:
            c = card("toni", "toni_b", bars=(2, 1), stamp=st, oy=0.75 * ease((t - 9.2) / 1.0))
        place(bg, c, dx=-1350 * k, rot=18 * k, scale=0.95 + 0.05 * ease((t - 7.6) / 0.25))
    elif t < 12.25:                                # Irene → ✓
        st = ("yes", ease((t - 11.35) / 0.2)) if t >= 11.35 else None
        k = ease((t - 11.9) / 0.35)
        place(bg, card("irene", "irene", stamp=st), dx=1350 * k, rot=-18 * k, scale=0.95 + 0.05 * ease((t - 10.9) / 0.25))
    else:
        bg = match(t - 12.25)
    return bg

if __name__ == "__main__":
    only = [float(a) for a in sys.argv[1:]]
    ts = only or [i / FPS for i in range(round(END * FPS))]
    for i, t in enumerate(ts):
        name = f"{TMP}card_{t:.2f}.png" if only else f"{OUT}/{i:04d}.png"
        frame(t).save(name)
    print("done", len(ts))
