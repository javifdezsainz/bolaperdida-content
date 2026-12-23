#!/usr/bin/env python3
"""Hace «hablar» a una marioneta alternando boca abierta y boca cerrada según el volumen de la voz.

  python3 tools/puppet_talk.py CERRADA.jpg ABIERTA.jpg VOZ.mp3 SALIDA.mp4 --box x0,y0,x1,y1
      [--start s --end s] [--talk s0,s1] [--zoom 1.0,1.06] [--center 0.4,0.45]

Las dos imágenes deben tener el mismo encuadre. Solo se toma de ABIERTA la zona --box (borde difuminado),
así el fondo no tiembla. --talk limita el habla a un tramo (p. ej. cuando antes habla el narrador).
"""
import argparse, subprocess
import numpy as np

W, H, FPS, SR = 1080, 1920, 30, 16000


def flaps(audio, fps=FPS, start=0, end=None, talk=None):
    """Por fotograma: True = boca abierta. Sigue las sílabas de la voz; mínimo 2 fotogramas por estado."""
    trim = ["-ss", str(start)] + (["-to", str(end)] if end else [])
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *trim, "-i", audio, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).astype(float)
    n = int(np.ceil(len(x) / SR * fps)); hop = SR // fps
    lv = np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)) if len(x[i*hop:(i+1)*hop]) else 0 for i in range(n)])
    t = start + np.arange(n) / fps
    if talk: lv[(t < talk[0]) | (t > talk[1])] = 0
    ref = np.percentile(lv[lv > 150], 90) if (lv > 150).any() else 1
    loc = np.array([lv[max(0, i-4):i+5].mean() for i in range(n)])
    want = (lv > .16 * ref) & (lv > .85 * loc)
    st = np.zeros(n, bool); held = 9
    for i in range(n):
        prev = st[i-1] if i else False
        if want[i] != prev and held >= 2: st[i] = want[i]; held = 1
        else: st[i] = prev; held += 1
    return st


def main():
    import cv2
    p = argparse.ArgumentParser()
    for a in ("closed", "opened", "audio", "out"): p.add_argument(a)
    f2 = lambda s: [float(v) for v in s.split(",")]
    p.add_argument("--box", type=f2, required=True); p.add_argument("--feather", type=int, default=24)
    p.add_argument("--start", type=float, default=0); p.add_argument("--end", type=float)
    p.add_argument("--talk", type=f2); p.add_argument("--zoom", type=f2, default=[1.0, 1.06]); p.add_argument("--center", type=f2, default=[.4, .45])
    a = p.parse_args()

    trim = ["-ss", str(a.start)] + (["-to", str(a.end)] if a.end else [])
    amt = flaps(a.audio, start=a.start, end=a.end, talk=a.talk); n = len(amt)
    C, O = cv2.imread(a.closed).astype(np.float32), cv2.imread(a.opened).astype(np.float32)
    O = cv2.resize(O, (C.shape[1], C.shape[0]))
    m = np.zeros(C.shape[:2], np.float32); x0, y0, x1, y1 = map(int, a.box); f = a.feather
    m[y0+f:y1-f, (0 if x0 <= 0 else x0+f):x1-f] = 1
    m = cv2.GaussianBlur(m, (0, 0), f / 2.2)[..., None]
    opened = C * (1 - m) + O * m
    h, w = C.shape[:2]; s = max(W / w, H / h)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *trim, "-i", a.audio,
        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", a.out], stdin=subprocess.PIPE)
    for i in range(n):
        k = i / max(1, n - 1); z = s * (a.zoom[0] + (a.zoom[1] - a.zoom[0]) * k)
        cx = np.clip(a.center[0] * w, W/2/z, w - W/2/z); cy = np.clip(a.center[1] * h, H/2/z, h - H/2/z)
        fr = cv2.warpAffine(opened if amt[i] else C, np.float32([[z, 0, W/2 - cx*z], [0, z, H/2 - cy*z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    print(f"{a.out}: {n/FPS:.2f}s ·", "".join("O" if v else "." for v in amt))


if __name__ == "__main__":
    main()
