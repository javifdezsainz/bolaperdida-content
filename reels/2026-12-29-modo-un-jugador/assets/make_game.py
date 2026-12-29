"""Modo un jugador: dibuja las escenas de videojuego (30 fps), sintetiza los efectos de 8 bits y monta el reel.
Uso (desde la raíz del repo): python3 reels/2026-12-29-modo-un-jugador/assets/make_game.py <version> [--still t1,t2,...]"""
import json, math, os, random, re, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = "reels/2026-12-29-modo-un-jugador"; A = f"{R}/assets"; I = f"{A}/hook/"
W, H, FPS, SR = 1080, 1920, 30, 48000
LIME, DG, WHITE, INK, RED, YEL = (200, 242, 90), (11, 61, 46), (255, 255, 255), (7, 20, 15), (229, 72, 77), (255, 214, 64)
FT = "brand/fonts/pixel/press-start-2p-400.ttf"
TMP = "/tmp/modo"; P = 10
# --- tiempos (s) ---
MENU, LAGO, GREEN, OVER, APP, CARD, FIN, END = 0, 4.0, 9.3, 17.5, 23.1, 26.65, 30.0, 34.8
CUR1, CUR2, SEL1, SIEMPRE = 0.9, 1.9, 2.5, 2.85
VUELO = .75; HITS = [5.55, 7.5]; PLOF = [h + VUELO for h in HITS]   # golpe y caída de cada bola
PUTT, T1, T2, T3 = 10.9, 12.3, 14.45, 16.6     # texto del putt; intentos 1, 2 y plano final a 1,2 m
TOC = .75                                      # contacto del putter dentro de cada intento
CONT, MENU2, BAJA, SEL2 = 18.8, 20.9, 21.75, 22.4
DADA, SUPER = 31.4, 32.6
G5, G7, G12 = 170, 235, 400                    # px de 0,5 / 0,7 / 1,2 m
BY = 1515; BX = 380                            # bola junto al putter


# --- imágenes originales; solo la 5 va simplificada (assets/pixelate.py) ---
def cells(n): return np.array(Image.open(f"{I}px/{n}.png").convert("RGB"))
def up(a): return Image.fromarray(a.astype("uint8")).resize((W, H), Image.NEAREST)
OR, SK, SK2, NAVY, GR1, GR2, STEEL = (255, 122, 0), (255, 186, 130), (232, 140, 92), (28, 52, 122), (56, 62, 70), (98, 98, 106), (196, 206, 226)
K = (10, 14, 16)


def cover(p):
    im = Image.open(p).convert("RGB"); s = max(W / im.width, H / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    return im.crop((0, 0, W, H))


def calm_lake(im):
    """Quita los círculos dibujados en el agua (los animamos nosotros)."""
    a = np.array(im); x0, x1, y0, y1 = 470, 915, 1335, 1525
    r = a[y0:y1, x0:x1].astype(int); m = (r[..., 0] > 45) & (r[..., 2] > 190)
    m = np.array(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9))) > 0
    for k in range(r.shape[0]):
        ok = r[k][~m[k]]
        if len(ok): r[k][m[k]] = np.median(ok, axis=0)
    a[y0:y1, x0:x1] = r; return Image.fromarray(a.astype("uint8"))


def strip(a, y0, y1, x0, x1, src, w=10):
    """Tapa [x0,x1)x[y0,y1) (px) con la franja de fondo de ancho w que empieza en src."""
    for x in range(x0, x1, w): a[y0:y1, x:min(x + w, x1)] = a[y0:y1, src:src + min(w, x1 - x)].copy()


def lake_base():
    """Imagen original (nítida) sin los círculos del agua y Nico sin brazos ni palo, que se dibujan en cada fotograma."""
    a = np.array(calm_lake(cover(I + "02-lago.png"))); o = tuple(a[1130, 150]); n = tuple(a[1262, 165])
    strip(a, 1062, 1085, 48, 78, 0, 48); strip(a, 1085, 1270, 48, 100, 0, 48); strip(a, 1255, 1285, 48, 82, 0, 40)
    strip(a, 1085, 1280, 196, 352, 520, 156); grass = a[1300:1440, 226:232].copy()
    for x in range(196, 352, 6):   # orilla de hierba, bajando hacia la derecha
        yb = 1276 + (x - 196) // 24 * 6; a[1276:yb, x:x + 6] = a[1276:yb, 520 + x - 196:526 + x - 196]
        if x >= 222: a[yb:1300, x:x + 6] = grass[:1]; a[1300:1440, x:x + 6] = grass
        if x >= 196: a[yb:yb + 6, x:x + 6] = (38, 132, 52)
    a[1085:1180, 96:194] = o; a[1085:1180, 92:98] = K; a[1085:1180, 192:198] = K; a[1172:1180, 92:198] = K
    a[1180:1270, 98:128] = n; a[1180:1225, 98:104] = K; a[1225:1270, 92:98] = K; a[1225:1270, 98:104] = n
    return a


def green_base():
    a = np.array(cover(I + "03-ultimo-nivel.png")); o = tuple(a[1120, 120])
    strip(a, 1095, 1235, 198, 312, 330, 114); strip(a, 1200, 1400, 212, 372, 380, 160); strip(a, 1385, 1526, 231, 372, 380, 141)
    a[1100:1215, 82:192] = o; a[1095:1222, 74:80] = K; a[1095:1222, 190:196] = K; a[1214:1222, 74:196] = K; a[1165:1214, 80:104] = (206, 84, 0)
    return a


FINE = 6   # px de celda de brazos y palo, como la de las imágenes originales
YY, XX = np.mgrid[0:H // FINE, 0:W // FINE]; XX = (XX + .5) * FINE / 10 - .5; YY = (YY + .5) * FINE / 10 - .5
def limb(a, pts, r, col):
    """Trazo grueso entre puntos (en celdas de 10 px) sobre una capa RGBA fina."""
    best = np.full(XX.shape, 1e9)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0; k = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        best = np.minimum(best, np.hypot(XX - x0 - k * dx, YY - y0 - k * dy))
    a[best <= r] = (*col, 255)


def layer(): return np.zeros((H // FINE, W // FINE, 4), "uint8")
def merge(base, a):
    f = Image.fromarray(base); o = Image.fromarray(a).resize((W, H), Image.NEAREST); f.paste(o, (0, 0), o); return f


def pose(a, A_, B_, h, c, glove):
    """Brazos y palo: hombros A_/B_, manos h, cabeza del palo c."""
    L = math.hypot(c[0] - h[0], c[1] - h[1]); u = ((c[0] - h[0]) / L, (c[1] - h[1]) / L); v = (u[1], -u[0]); O = .62
    grip = (h[0] + u[0] * 7, h[1] + u[1] * 7); toe = (c[0] + v[0] * 4, c[1] + v[1] * 4)
    limb(a, [h, c], .5 + O, K); limb(a, [c, toe], 1.0 + O, K); limb(a, [h, c], .5, STEEL); limb(a, [h, grip], .6, GR1); limb(a, [c, toe], 1.0, STEEL)
    mid = lambda s: (s[0] + (h[0] - s[0]) * .45, s[1] + (h[1] - s[1]) * .45)
    for s in (A_, B_):
        n = (.7, .7)
        limb(a, [s, h], 1.8 + O, K); limb(a, [s, h], 1.8, SK2); limb(a, [(s[0] - .4, s[1] - .4), (h[0] - .4, h[1] - .4)], 1.3, SK)
        limb(a, [s, mid(s)], 2.4 + O, K); limb(a, [s, mid(s)], 2.4, (222, 98, 0)); limb(a, [(s[0] - .5, s[1] - .5), (mid(s)[0] - .5, mid(s)[1] - .5)], 1.8, OR)
    limb(a, [h, h], 2.6 + O, K); limb(a, [h, h], 2.6, STEEL if glove else SK2); limb(a, [(h[0] - .4, h[1] - .4)] * 2, 2.1, WHITE if glove else SK)
    q = (h[0] + u[0] * 2.4, h[1] + u[1] * 2.4); limb(a, [q, q], 1.5, SK)


SWING = [(0, (18, 120), (27, 141)), (.12, (9, 119), (-11, 130)), (.24, (4, 101), (8, 79)), (.50, (10, 118), (-9, 132)), (.56, (19, 120), (28, 141)),
         (.64, (28, 112), (50, 107)), (.74, (30, 104), (43, 85)), (1.45, (18, 120), (27, 141))]
GOLPE = .56
def nico_lake(t):
    a = layer(); h, c = SWING[0][1:]
    for t0 in HITS:
        q = t - (t0 - GOLPE)
        if 0 <= q < 1.6:
            h, c = [(p_, q_) for k, p_, q_ in SWING if k <= q][-1]
            if .50 <= q < .74:   # estela del palo
                lo, hi = (100, 165) if q < .64 else (0, 88)
                for g in range(lo, hi, 2):
                    e = (18 + 27 * math.cos(math.radians(g)), 116 + 25 * math.sin(math.radians(g))); limb(a, [e, e], .7, WHITE)
    pose(a, (10, 107), (18, 108), h, c, True); return merge(BASE["lago"], a)


def nico_green(t, t0):
    """Golpe de putt: péndulo desde los hombros. t0 = momento del contacto."""
    a = layer(); q = t - t0; ang = 0
    for k, g in ((-.42, 6), (-.32, 13), (-.2, 17), (-.08, 9), (0, -2), (.08, -8), (.16, -12), (.7, 0)):
        if q >= k: ang = g
    g = math.radians(ang); O = (15, 108)
    rot = lambda p_: (O[0] + (p_[0] - O[0]) * math.cos(g) - (p_[1] - O[1]) * math.sin(g), O[1] + (p_[0] - O[0]) * math.sin(g) + (p_[1] - O[1]) * math.cos(g))
    pose(a, (11, 110), (18, 111), rot((18, 126)), rot((29, 149)), False); return merge(BASE["green"], a)


BG, BASE = {}, {"lago": lake_base(), "green": green_base()}
def bg(k):
    if k not in BG: BG[k] = up(cells("05")) if k == "fin" else cover(I + {"menu": "01b-menu-retocada", "green": "03-ultimo-nivel", "over": "04-game-over"}[k] + ".png")
    return BG[k].copy()


def text(f, s, x, y, size=64, col=WHITE, anchor="m", out=INK):
    """Texto de píxel sin suavizar, con contorno y sombra. y = arriba; anchor m/l."""
    d = ImageDraw.Draw(f); d.fontmode = "1"; ft = ImageFont.truetype(FT, size); w = d.textlength(s, font=ft); p = max(size // 8, 6)
    if anchor == "m": x = x - w / 2 + p / 2
    # la fuente encoge las mayúsculas con tilde: se escribe la letra entera y la tilde se dibuja encima
    q = size / 8; tildes = [(x + d.textlength(s[:k], font=ft), y) for k, c in enumerate(s) if c in "ÁÉÍÓÚ"]; s = s.translate(str.maketrans("ÁÉÍÓÚ", "AEIOU"))
    marks = [(tx + a * q, ty + b * q) for tx, ty in tildes for a, b in ((4, -3), (5, -3), (3, -2), (4, -2))]
    def put(dx, dy, c):
        d.text((x + dx, y + dy), s, font=ft, fill=c); [d.rectangle((mx + dx, my + dy, mx + dx + q - 1, my + dy + q - 1), fill=c) for mx, my in marks]
    for dx in (-p, 0, p):
        for dy in (-p, 0, p, 2 * p): put(dx, dy, out)
    put(0, 0, col)


def box(f, x0, y0, x1, y1, fill=DG, edge=WHITE):
    d = ImageDraw.Draw(f); p = P
    for r, c in (((x0 - 2 * p, y0 - 2 * p, x1 + 2 * p, y1 + 2 * p), INK), ((x0 - p, y0 - p, x1 + p, y1 + p), edge), ((x0, y0, x1, y1), fill)):
        a, b, c_, e = r; d.rectangle((a + p, b, c_ - p - 1, e - 1), fill=c); d.rectangle((a, b + p, c_ - 1, e - p - 1), fill=c)


BALL = ["..####..", ".#wwww#.", "#wwwwww#", "#wwwwgw#", "#wwwwww#", "#wwgwgg#", ".#wggg#.", "..####.."]
def ball(f, x, y, p=5, ghost=False):
    d = ImageDraw.Draw(f); c = {"#": INK, "w": (90, 110, 105) if ghost else WHITE, "g": (70, 85, 82) if ghost else (190, 205, 215)}
    x, y = round(x / 4) * 4 - 4 * p, round(y / 4) * 4 - 4 * p
    for j, r in enumerate(BALL):
        for i, q in enumerate(r):
            if q != ".": d.rectangle((x + i * p, y + j * p, x + i * p + p - 1, y + j * p + p - 1), fill=c[q])


def wball(f, x, y):
    d = ImageDraw.Draw(f); x, y = round(x / 5) * 5 - 25, round(y / 5) * 5 - 25
    for j, q in enumerate((".###.", "#www#", "#wwg#", "#wgg#", ".###.")):
        for i, c in enumerate(q):
            if c != ".": d.rectangle((x + i * 10, y + j * 10, x + i * 10 + 9, y + j * 10 + 9), fill={"#": K, "w": WHITE, "g": STEEL}[c])


def hole(f, x, y):
    d = ImageDraw.Draw(f); p = P
    d.rectangle((x - 4 * p, y - p, x + 4 * p - 1, y + p - 1), fill=INK); d.rectangle((x - 3 * p, y - 2 * p, x + 3 * p - 1, y + 2 * p - 1), fill=INK)
    d.rectangle((x - 3 * p, y + 2 * p, x + 3 * p - 1, y + 3 * p - 1), fill=(225, 240, 190))


def ring(f, cx, cy, r):
    d = ImageDraw.Draw(f); seen = set()
    for k in range(0, 360, 2):
        x = round((cx + r * math.cos(math.radians(k))) / P) * P; y = round((cy + r * .28 * math.sin(math.radians(k))) / P) * P
        if (x, y) not in seen: seen.add((x, y)); d.rectangle((x, y, x + P - 1, y + P - 1), fill=(190, 228, 250))


def menu(f, t, sel, chosen, y=300):
    box(f, 130, y, 950, y + 300)
    for k, s in enumerate(("1 JUGADOR", "4 JUGADORES")):
        yy = y + 62 + k * 120; on = sel == k
        flash = on and chosen is not None and t >= chosen and int((t - chosen) * 12) % 2 == 0
        text(f, s, 250, yy, 56, WHITE if flash else LIME if on else (150, 180, 168), "l")
        if on and (chosen is not None and t >= chosen or int(t * 5) % 3 != 2):
            d = ImageDraw.Draw(f); [d.rectangle((180 + i * P, yy + (i) * P, 180 + i * P + P - 1, yy + (7 - i) * P - 1), fill=LIME) for i in range(4)]


def dist(f, s, x, col=YEL): text(f, s, W / 2, 420, 128, col)


def shade(f, k): return Image.blend(f, Image.new("RGB", (W, H), (8, 4, 20)), k)


def putt(f, t, t0, start, d_, past, txt):
    """Bola en start, hoyo a d_ px (con signo); se pasa 'past' px y sale FALLO."""
    s = 1 if d_ > 0 else -1; hx = start + d_; end = hx + s * past; hole(f, hx, BY)
    k = min(max((t - t0 - TOC) / .85, 0), 1); k = 1 - (1 - k) ** 2; x = start + (end - start) * k
    wball(f, x, BY - 8 - (22 * max(0, 1 - abs(x - hx) / 60)))
    if t < t0 + 1.4: dist(f, txt, (start + hx) / 2 if abs(d_) > 200 else hx)
    if t >= t0 + 1.4: text(f, "FALLO", W / 2, 420, 128, RED if int((t - t0) * 10) % 4 != 3 else WHITE)


CONF = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(-900, 0), random.Random(i + 7).uniform(500, 900)) for i in range(80)]
def frame(t):
    if t < LAGO:
        f = bg("menu"); sel = 1 if CUR1 <= t < CUR2 else 0; menu(f, t, sel, SEL1)
        if t >= SIEMPRE: text(f, "COMO SIEMPRE", W / 2, 690, 64, YEL)
        return f
    if t < GREEN:
        f = nico_lake(t); cx, cy = 689, 1430; left = 3 - sum(t >= p for p in PLOF)
        for p in PLOF:
            for lag in (0, .28, .56):
                a = t - p - lag
                if 0 <= a < .95: ring(f, cx, cy, 24 + int(a * 11) * 16)
            if 0 <= t - p < .3:  # salpicadura
                d = ImageDraw.Draw(f); a = t - p
                for v in (-150, -80, 0, 80, 150):
                    x = cx + v * a * 2; y = cy - (620 - abs(v) * 1.5) * a + 1900 * a * a; x, y = round(x / P) * P, round(y / P) * P
                    d.rectangle((x, y, x + 2 * P - 1, y + 2 * P - 1), fill=(215, 240, 255))
            q = (t - p + VUELO) / VUELO; x0, y0 = 335, 1405
            if 0 <= q < 1: wball(f, x0 + (cx - x0) * q, y0 + (cy - y0) * q - 760 * 4 * q * (1 - q))
            if (LAGO if p == PLOF[0] else PLOF[0] + .45) <= t < p - VUELO: wball(f, x0, y0)
        text(f, "NIVEL 1", W / 2, 290, 56, LIME); text(f, "EL LAGO", W / 2, 380, 104)
        text(f, "BOLAS", 330, 580, 56, WHITE)
        for k in range(3):
            lost = k >= left; since = t - PLOF[2 - k] if k >= 1 else -1
            if not (lost and 0 <= since < .6 and int(since * 12) % 2): ball(f, 570 + k * 100, 606, 9, lost)
        return f
    if t < OVER:
        if t < T1:
            f = bg("green")
            if t < GREEN + 1.3:
                a = t - GREEN
                if a < .1 or .25 < a < .33: f = Image.blend(f, Image.new("RGB", (W, H), WHITE), .75)
                if a < .9:
                    dx, dy = [(16, -8), (-16, 8), (8, 16), (-8, -16)][int(a * 20) % 4]; g = Image.new("RGB", (W, H), (20, 10, 40)); g.paste(f, (dx, dy)); f = g
                if a > .3 and int(a * 6) % 4 != 3: text(f, "ÚLTIMO", W / 2, 350, 136, RED); text(f, "NIVEL", W / 2, 520, 136, RED)
                return f
            hole(f, BX + G5, BY); wball(f, BX, BY - 8)
            g = shade(f, .72); m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); cx = BX + G5 / 2 + 5
            if t >= PUTT:
                for k in range(-13, 14):
                    w = round(math.sqrt(max(0, 1 - (k / 13.5) ** 2)) * 12) * 16; d.rectangle((cx - w, BY + k * 8, cx + w, BY + k * 8 + 7), fill=255)
                g.paste(f, (0, 0), m); text(g, "EL PUTT DE", W / 2, 350, 88); text(g, "MEDIO METRO", W / 2, 470, 88, YEL)
            return g
        if t < T2: f = nico_green(t, T1 + TOC); putt(f, t, T1, BX, G5, G7, "0,5 m")
        elif t < T3: f = nico_green(t, T2 + TOC).transpose(Image.FLIP_LEFT_RIGHT); putt(f, t, T2, W - BX, -G7, G12, "0,7 m")
        else:
            f = nico_green(t, 1e6); hole(f, BX + G12, BY); wball(f, BX, BY - 8)
            text(f, "1,2 m", W / 2, 420, 128, YEL)
        return f
    if t < APP:
        f = bg("over")
        if t < MENU2:
            for r, (w, y) in enumerate((("GAME", 290), ("OVER", 460))):
                for k, c in enumerate(w):
                    a = (t - OVER - .12 * (r * 4 + k)) / .22
                    if a > 0: text(f, c, W / 2 + (k - 1.5) * 152, y - round((1 - min(a, 1)) * 40) * 8, 144, WHITE)
            if t >= CONT:
                if int((t - CONT) / .35) % 2 == 0: text(f, "¿CONTINUAR?", W / 2, 660, 72, YEL)
                text(f, str(9 - int((t - CONT) / .7)), W / 2, 770, 88, LIME)
        else: menu(f, t, 1 if t >= BAJA else 0, SEL2 if t >= BAJA else None)
        return f
    f = bg("fin"); hole(f, BX + G5, BY + 12); wball(f, BX, BY + 2)
    if t < SUPER:
        text(f, "EL PUTT DE", W / 2, 300, 72); text(f, "MEDIO METRO", W / 2, 400, 72, YEL)
        if t >= DADA:
            box(f, 390, 630, 810, 780, WHITE, INK); d = ImageDraw.Draw(f)
            for k in range(5): d.rectangle((570, 780 + k * 10, 639 - k * 10, 789 + k * 10), fill=INK)
            for k in range(4): d.rectangle((580, 770 + k * 10, 619 - k * 10, 779 + k * 10), fill=WHITE)
            text(f, "DADA.", 604, 672, 72, INK, out=WHITE)
    else:
        d = ImageDraw.Draw(f); a = t - SUPER
        for i, (x, y, v) in enumerate(CONF):
            y = round((y + v * a) / P) * P; x = round((x + 24 * math.sin(a * 4 + i)) / P) * P; d.rectangle((x, y, x + 15, y + 15), fill=(LIME, WHITE, YEL, RED)[i % 4])
        on = int(a * 6) % 4 != 3 or a > 1.2
        text(f, "¡NIVEL", W / 2, 330, 120, LIME if on else WHITE); text(f, "SUPERADO!", W / 2, 490, 104, LIME if on else WHITE)
    return f


def save(name, k, t): frame(t).save(f"{TMP}/{name}/{k:04d}.png", compress_level=1)


# --- audio ---
def tone(f0, d, f1=None, duty=.5, vol=.5, dec=None):
    n = int(d * SR); fr = np.linspace(f0, f1 or f0, n); ph = np.cumsum(fr) / SR % 1; x = np.where(ph < duty, 1., -1.) * vol
    env = np.exp(-np.arange(n) / SR / dec) if dec else np.ones(n); k = min(120, n // 2); env[:k] *= np.linspace(0, 1, k); env[-k:] *= np.linspace(1, 0, k); return x * env
def noise(d, vol, dec, hold=12):
    n = int(d * SR); r = np.random.default_rng(3).uniform(-1, 1, n // hold + 1); return np.repeat(r, hold)[:n] * np.exp(-np.arange(n) / SR / dec) * vol
def seq(ns, d, **k): return np.concatenate([tone(f, d if not isinstance(f, tuple) else f[1], **k) if not isinstance(f, tuple) else tone(f[0], f[1], **k) for f in ns])


def audio():
    out = np.zeros(int(END * SR))
    def put(t, x): i = int(t * SR); x = x[:len(out) - i]; out[i:i + len(x)] += x
    blip = tone(880, .06, vol=.3, duty=.25); ok = seq([988, (1319, .22)], .07, vol=.3, duty=.25, dec=.15)
    fail = np.concatenate([tone(220, .14, vol=.32), tone(147, .32, 110, vol=.32)])
    for t in (CUR1, CUR2, BAJA): put(t, blip)
    for t in (SEL1, SEL2): put(t, ok)
    for p in PLOF:
        put(p - VUELO, noise(.07, .7, .02, 5)); put(p - VUELO - .1, noise(.12, .16, .06, 3)); put(p - VUELO, tone(1500, VUELO, 500, vol=.1, duty=.25)); put(p, noise(.35, .5, .08)); put(p + .02, tone(420, .2, 110, vol=.35, dec=.09)); put(p + .35, seq([330, 247], .09, vol=.2, duty=.25))
    put(GREEN, noise(.9, .6, .3, 40)); [put(GREEN + .3 + k * .28, tone(185 if k % 2 else 262, .24, vol=.3)) for k in range(4)]
    put(PUTT, seq([131, (123, .5)], .16, vol=.3, dec=.3))
    for t0 in (T1, T2): put(t0 + TOC, noise(.05, .7, .012, 6)); put(t0 + 1.4, fail)
    put(T3 + .1, tone(98, .35, 82, vol=.28))
    put(OVER + .05, seq([523, 392, 330, (262, .5)], .2, vol=.26, duty=.25))
    for k in range(3): put(CONT + k * .7, tone(660, .07, vol=.24, duty=.25))
    put(MENU2, blip * .7); put(FIN, blip * .7); put(DADA, seq([784, 1047], .06, vol=.26, duty=.25))
    put(SUPER, seq([523, 523, 523, (659, .22), (523, .11), (659, .11), (784, .6)], .11, vol=.3, duty=.25))
    b = np.fft.rfft(out); fr = np.fft.rfftfreq(len(out), 1 / SR); b *= 1 / (1 + (fr / 6000) ** 4); out = np.fft.irfft(b, len(out)) * .42  # más suaves que la voz
    words = []
    for n, t in (("01-narrador-c", APP + .08), ("02-narrador-c", CARD + .02)):
        p = f"{A}/vo-takes/{n}.mp3"
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "apad=whole_dur=4,ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        g = -16 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", f"volume={g}dB,alimiter=limit=0.84:level=false", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
        put(t, x); ws = json.load(open(p.replace(".mp3", ".words.json")))
        words += [{"word": w["word"], "start": round(w["start"] + t, 3), "end": round(w["end"] + t, 3)} for w in ws]; print(n, "gain", round(g, 1), "fin", round(t + ws[-1]["end"], 2))
    json.dump(words, open(f"{A}/voiceover.words.json", "w"), ensure_ascii=False, indent=1)
    pcm = (np.clip(out, -.89, .89) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", f"{TMP}/mix.wav"], input=pcm, check=True)


if __name__ == "__main__":
    os.makedirs(TMP, exist_ok=True); v = sys.argv[1]
    if "--still" in sys.argv:
        ts = [float(x) for x in sys.argv[-1].split(",")]; s = Image.new("RGB", (len(ts) * 360, 640))
        for k, t in enumerate(ts): s.paste(frame(t).resize((360, 640), Image.LANCZOS), (k * 360, 0))
        s.save(f"{TMP}/still.png"); sys.exit()
    audio(); game = []
    for name, a, b in (("a", 0, APP), ("b", FIN, END)):
        os.makedirs(f"{TMP}/{name}", exist_ok=True); [os.remove(f"{TMP}/{name}/{x}") for x in os.listdir(f"{TMP}/{name}")]
        with Pool() as pool: pool.starmap(save, [(name, k, a + k / FPS) for k in range(round((b - a) * FPS))], chunksize=8)
        game.append({"frames": f"{TMP}/{name}/%04d.png", "start": a, "end": b})
    app = {"src": "reels/2026-12-23-propositos-2027/assets/app/partidas-abiertas-enero.png", "start": APP, "end": CARD, "screen": {"crop_y": [40, 40]},
           "band": True, "cap_y": 1450, "spot": {"rect": [32, 749, 748, 963], "from": APP + .9, "ramp": .25, "zoom": 1.0}}
    card = {"src": "brand/end-card/end-card.png", "start": CARD, "end": FIN, "z": [1, 1]}
    out = f"{R}/output/modo-un-jugador-{v}.mp4"; os.makedirs(f"{R}/output", exist_ok=True)
    json.dump({"out": f"{TMP}/video.mp4", "voiceover": f"{TMP}/mix.wav", "words": f"{A}/voiceover.words.json", "duration": END,
               "no_captions": [[CARD, END]], "shots": [game[0], app, card, game[1]]}, open(f"{R}/timeline.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, "tools/build_reel.py", f"{R}/timeline.json"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/video.mp4", "-i", f"{TMP}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", out], check=True); print(out)
