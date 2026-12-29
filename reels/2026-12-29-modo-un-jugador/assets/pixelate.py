"""Pasa las imágenes a una sola rejilla de 108x192 celdas (10 px) y una paleta fija: mismo juego en todas las escenas."""
import sys
import numpy as np
from PIL import Image
from skimage.color import rgb2lab
I = "reels/2026-12-29-modo-un-jugador/assets/hook/"; G, CW, CH = 10, 108, 192
INK = (10, 14, 16)
CHAR = [INK, (255, 255, 255), (196, 206, 226), (255, 186, 130), (232, 140, 92), (104, 60, 28), (66, 36, 20), (255, 122, 0), (206, 84, 0),
        (28, 52, 122), (16, 30, 80), (140, 50, 190), (98, 28, 142), (255, 196, 20), (214, 140, 8), (60, 176, 250), (24, 122, 206), (140, 140, 146),
        (98, 98, 106), (250, 120, 176), (212, 74, 132), (214, 40, 40), (18, 140, 70), (222, 84, 22), (56, 62, 70)]


def pixelate(name, nbg=22, dark=.40):
    im = Image.open(I + name).convert("RGB"); s = max(1080 / im.width, 1920 / im.height)
    im = im.resize((round(im.width * s) + 1, round(im.height * s) + 1), Image.LANCZOS).crop((0, 0, 1080, 1920))
    top = im.quantize(nbg, method=Image.MEDIANCUT, dither=0); bg = np.array(top.getpalette()[:nbg * 3]).reshape(-1, 3)
    pal = np.array(CHAR + [tuple(c) for c in bg if c.sum() > 90]); lab = rgb2lab(pal[None] / 255.)[0]
    a = rgb2lab(np.array(im) / 255.).reshape(-1, 3); idx = np.concatenate([((c[:, None] - lab[None]) ** 2).sum(2).argmin(1) for c in np.array_split(a, 60)])
    b = idx.reshape(CH, G, CW, G).transpose(0, 2, 1, 3).reshape(CH * CW, -1); n = len(pal)
    cnt = np.apply_along_axis(np.bincount, 1, b, minlength=n); ink = cnt[:, 0] / (G * G); rest = cnt.copy(); rest[:, 0] = 0
    out = np.where(ink > dark, 0, rest.argmax(1)).reshape(CH, CW)
    return Image.fromarray(pal[out].astype("uint8"))


def simplify(a):
    """Imagen 5: caras y ropa planas, como las de un juego (sin motas, ojos y gafas redibujados celda a celda)."""
    SKIN, SHADE, BLUE = (255, 186, 130), (232, 140, 92), (60, 176, 250); a = np.array(a)
    eq = lambda c: (a == np.array(c)).all(2)
    def swap(x0, y0, x1, y1, olds, new):
        m = np.zeros(a.shape[:2], bool); m[y0:y1 + 1, x0:x1 + 1] = True
        for o in olds: a[m & eq(o)] = new
    ored, obr, teal = (222, 84, 22), (206, 84, 0), None
    swap(5, 90, 24, 103, [ored], SHADE); swap(6, 104, 26, 111, [ored, obr], (255, 122, 0)); swap(10, 112, 27, 118, [ored, obr], SHADE)
    swap(50, 94, 68, 104, [ored, obr], SHADE); swap(49, 86, 68, 94, [ored, obr, (214, 140, 8), (104, 60, 28)], (255, 196, 20))
    swap(68, 86, 86, 104, [ored, obr], SHADE); swap(68, 110, 88, 118, [ored, obr, (214, 140, 8)], SHADE); swap(38, 100, 50, 112, [ored, obr], SHADE)
    shirt = a[104:111, 70:88]; k = (shirt[..., 2] > 170) & (shirt[..., 0] < 100); shirt[k] = BLUE
    swap(88, 105, 104, 118, [(212, 74, 132)], (250, 120, 176)); swap(88, 96, 97, 104, [ored, obr], SHADE)
    for _ in range(2):  # celdas sueltas -> color del vecino mas repetido
        b = a.copy()
        for y in range(80, 153):
            for x in range(1, 107):
                n = [tuple(b[y + j, x + i]) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]; c = tuple(b[y, x])
                if c not in n and c != INK and c != (255, 255, 255):
                    n = [q for q in n if q != INK]
                    if n: a[y, x] = max(n, key=n.count)
    def rect(x0, y0, x1, y1, c): a[y0:y1 + 1, x0:x1 + 1] = c
    def eye(x, y): a[y, x - 1] = a[y - 1, x] = a[y, x + 1] = INK
    rect(13, 91, 20, 95, SKIN); rect(21, 92, 22, 95, SKIN); eye(16, 94); eye(21, 94)
    rect(53, 96, 60, 98, SKIN); eye(55, 98); eye(59, 98)
    rect(73, 90, 82, 97, SKIN)
    for x in (72, 78): rect(x, 92, x + 5, 96, INK); rect(x + 1, 93, x + 4, 95, (255, 255, 255)); a[94, x + 2:x + 4] = INK
    rect(91, 96, 98, 99, SKIN); eye(92, 98); eye(97, 98)
    return Image.fromarray(a)


if __name__ == "__main__":
    for n in ("01b-menu-retocada", "02-lago", "03-ultimo-nivel", "04-game-over", "05-cuatro"):
        im = pixelate(n + ".png"); im = simplify(im) if n[:2] == "05" else im
        im.save(I + "px/" + n[:2] + ".png")
