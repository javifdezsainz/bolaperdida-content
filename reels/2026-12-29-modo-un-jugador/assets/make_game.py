"""Modo un jugador: dibuja las escenas de videojuego (30 fps), sintetiza los efectos de 8 bits y monta el reel.
Uso (desde la raíz del repo): python3 reels/2026-12-29-modo-un-jugador/assets/make_game.py <version> [--still t1,t2,...]"""
import json, math, os, random, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = "reels/2026-12-29-modo-un-jugador"; A = f"{R}/assets"; I = f"{A}/hook/"
W, H, FPS, SR = 1080, 1920, 30, 48000
LIME, DG, WHITE, INK, RED, YEL = (200, 242, 90), (11, 61, 46), (255, 255, 255), (7, 20, 15), (229, 72, 77), (255, 214, 64)
FT = "brand/fonts/pixel/press-start-2p-400.ttf"
TMP = "/tmp/modo"; P = 8
# --- tiempos (s) ---
MENU, LAGO, GREEN, OVER, APP, CARD, FIN, END = 0, 4.1, 8.7, 16.4, 22.2, 25.75, 29.1, 33.9
CUR1, CUR2, SEL1, SIEMPRE = 0.9, 1.9, 2.6, 2.95
PLOF = [5.9, 7.35]; VUELO = .6
PUTT, T1, T2, T3 = 10.4, 12.0, 13.75, 15.5     # texto del putt; intentos 1, 2 y plano final a 1,2 m
CONT, MENU2, BAJA, SEL2 = 17.8, 19.9, 20.8, 21.5
DADA, SUPER = 30.5, 31.7
G5, G7, G12 = 170, 235, 400                    # px de 0,5 / 0,7 / 1,2 m
BY = 1512; BX = 372                            # bola junto al putter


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


BG = {}
def bg(k):
    if k not in BG:
        BG[k] = {"menu": lambda: cover(I + "01b-menu-retocada.png"), "lago": lambda: calm_lake(cover(I + "02-lago.png")),
                 "green": lambda: cover(I + "03-ultimo-nivel.png"), "greenR": lambda: bg("green").transpose(Image.FLIP_LEFT_RIGHT),
                 "over": lambda: cover(I + "04-game-over.png"), "fin": lambda: cover(I + "05-cuatro.png")}[k]()
    return BG[k].copy()


def text(f, s, x, y, size=64, col=WHITE, anchor="m", out=INK):
    """Texto de píxel sin suavizar, con contorno y sombra. y = arriba; anchor m/l."""
    d = ImageDraw.Draw(f); d.fontmode = "1"; ft = ImageFont.truetype(FT, size); w = d.textlength(s, font=ft); p = max(size // 8, 6)
    if anchor == "m": x = x - w / 2 + p / 2
    for dx in (-p, 0, p):
        for dy in (-p, 0, p, 2 * p): d.text((x + dx, y + dy), s, font=ft, fill=out)
    d.text((x, y), s, font=ft, fill=col)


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
    k = min(max((t - t0 - .35) / .85, 0), 1); k = 1 - (1 - k) ** 2; x = start + (end - start) * k
    ball(f, x, BY - 6 - (16 * max(0, 1 - abs(x - hx) / 50)))
    if t < t0 + 1.0: dist(f, txt, (start + hx) / 2 if abs(d_) > 200 else hx)
    if t >= t0 + 1.0: text(f, "FALLO", W / 2, 420, 128, RED if int((t - t0) * 10) % 4 != 3 else WHITE)


CONF = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(-900, 0), random.Random(i + 7).uniform(500, 900)) for i in range(80)]
def frame(t):
    if t < LAGO:
        f = bg("menu"); sel = 1 if CUR1 <= t < CUR2 else 0; menu(f, t, sel, SEL1)
        if t >= SIEMPRE: text(f, "COMO SIEMPRE", W / 2, 690, 64, YEL)
        return f
    if t < GREEN:
        f = bg("lago"); cx, cy = 689, 1430; left = 3 - sum(t >= p for p in PLOF)
        for p in PLOF:
            for lag in (0, .28, .56):
                a = t - p - lag
                if 0 <= a < .95: ring(f, cx, cy, 24 + int(a * 11) * 16)
            if 0 <= t - p < .3:  # salpicadura
                d = ImageDraw.Draw(f); a = t - p
                for v in (-150, -80, 0, 80, 150):
                    x = cx + v * a * 2; y = cy - (620 - abs(v) * 1.5) * a + 1900 * a * a; x, y = round(x / P) * P, round(y / P) * P
                    d.rectangle((x, y, x + 2 * P - 1, y + 2 * P - 1), fill=(215, 240, 255))
            q = (t - p + VUELO) / VUELO
            if 0 <= q < 1: ball(f, -40 + (cx + 40) * q, 900 + (cy - 900) * q - 760 * q * (1 - q) * 2)
        text(f, "NIVEL 1", W / 2, 290, 56, LIME); text(f, "EL LAGO", W / 2, 380, 104)
        text(f, "BOLAS", 330, 580, 56, WHITE)
        for k in range(3):
            lost = k >= left; since = t - PLOF[2 - k] if k >= 1 else -1
            if not (lost and 0 <= since < .6 and int(since * 12) % 2): ball(f, 570 + k * 100, 606, 9, lost)
        return f
    if t < OVER:
        if t < T1:
            f = bg("green")
            if t < 10.0:
                a = t - GREEN
                if a < .1 or .25 < a < .33: f = Image.blend(f, Image.new("RGB", (W, H), WHITE), .75)
                if a < .9:
                    dx, dy = [(16, -8), (-16, 8), (8, 16), (-8, -16)][int(a * 20) % 4]; g = Image.new("RGB", (W, H), (20, 10, 40)); g.paste(f, (dx, dy)); f = g
                if a > .3 and int(a * 6) % 4 != 3: text(f, "ÚLTIMO", W / 2, 330, 136, RED); text(f, "NIVEL", W / 2, 510, 136, RED)
                return f
            hole(f, BX + G5, BY); ball(f, BX, BY - 6)
            g = shade(f, .72); m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); cx = BX + G5 / 2 + 5
            if t >= PUTT:
                for k in range(-13, 14):
                    w = round(math.sqrt(max(0, 1 - (k / 13.5) ** 2)) * 12) * 16; d.rectangle((cx - w, BY + k * 8, cx + w, BY + k * 8 + 7), fill=255)
                g.paste(f, (0, 0), m); text(g, "EL PUTT DE", W / 2, 350, 88); text(g, "MEDIO METRO", W / 2, 470, 88, YEL)
            return g
        if t < T2: f = bg("green"); putt(f, t, T1, BX, G5, G7, "0,5 m")
        elif t < T3: f = bg("greenR"); putt(f, t, T2, W - BX, -G7, G12, "0,7 m")
        else:
            f = bg("green"); hole(f, BX + G12, BY); ball(f, BX, BY - 6)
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
    f = bg("fin"); hole(f, BX + G5, BY + 12); ball(f, BX, BY + 6)
    if t < SUPER:
        text(f, "EL PUTT DE", W / 2, 300, 72); text(f, "MEDIO METRO", W / 2, 400, 72, YEL)
        if t >= DADA:
            box(f, 390, 630, 810, 780, WHITE, INK); d = ImageDraw.Draw(f)
            for k in range(6): d.rectangle((570, 780 + k * P, 570 + (6 - k) * P + P, 780 + k * P + P - 1), fill=INK); k < 5 and d.rectangle((570 + P, 772 + k * P, 570 + (6 - k) * P - 1, 780 + k * P - 1), fill=WHITE)
            text(f, "DADA.", 604, 672, 72, INK, out=WHITE)
    else:
        d = ImageDraw.Draw(f); a = t - SUPER
        for i, (x, y, v) in enumerate(CONF):
            y = round((y + v * a) / P) * P; x = round((x + 24 * math.sin(a * 4 + i)) / P) * P; d.rectangle((x, y, x + 15, y + 15), fill=(LIME, WHITE, YEL, RED)[i % 4])
        on = int(a * 6) % 4 != 3 or a > 1.2
        text(f, "¡NIVEL", W / 2, 330, 120, LIME if on else WHITE); text(f, "SUPERADO!", W / 2, 490, 104, LIME if on else WHITE)
    return f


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
        put(p - VUELO, tone(1500, VUELO, 500, vol=.1, duty=.25)); put(p, noise(.35, .5, .08)); put(p + .02, tone(420, .2, 110, vol=.35, dec=.09)); put(p + .35, seq([330, 247], .09, vol=.2, duty=.25))
    put(GREEN, noise(.9, .6, .3, 40)); [put(GREEN + .3 + k * .28, tone(185 if k % 2 else 262, .24, vol=.3)) for k in range(4)]
    put(PUTT, seq([131, (123, .5)], .16, vol=.3, dec=.3))
    for t0 in (T1, T2): put(t0 + .35, noise(.05, .6, .012, 6)); put(t0 + 1.0, fail)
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
        for k in range(round((b - a) * FPS)): frame(a + k / FPS).save(f"{TMP}/{name}/{k:04d}.png", compress_level=1)
        game.append({"frames": f"{TMP}/{name}/%04d.png", "start": a, "end": b})
    app = {"src": "reels/2026-12-23-propositos-2027/assets/app/partidas-abiertas-enero.png", "start": APP, "end": CARD, "screen": {"crop_y": [40, 40]},
           "band": True, "cap_y": 1450, "spot": {"rect": [32, 749, 748, 963], "from": APP + .9, "ramp": .25, "zoom": 1.0}}
    card = {"src": "brand/end-card/end-card.png", "start": CARD, "end": FIN, "z": [1, 1]}
    out = f"{R}/output/modo-un-jugador-{v}.mp4"; os.makedirs(f"{R}/output", exist_ok=True)
    json.dump({"out": f"{TMP}/video.mp4", "voiceover": f"{TMP}/mix.wav", "words": f"{A}/voiceover.words.json", "duration": END,
               "no_captions": [[CARD, END]], "shots": [game[0], app, card, game[1]]}, open(f"{R}/timeline.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, "tools/build_reel.py", f"{R}/timeline.json"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/video.mp4", "-i", f"{TMP}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", out], check=True); print(out)
