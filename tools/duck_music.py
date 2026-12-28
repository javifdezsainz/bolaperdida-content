#!/usr/bin/env python3
"""Re-duck the owner's CapCut music export under the voiceover, and check VO-over-music.

Usage:
  python3 tools/duck_music.py check <capcut.mov> <vo-only.mp4>
  python3 tools/duck_music.py fix   <capcut.mov> <vo-only.mp4> <out.mov> [--hook-end 4.2] [--hook-db -5] [--music-db 0]
  python3 tools/duck_music.py swap  <capcut> <old-vo.mp4> <out.mp4> --new <new-vo.mp4> [same options]
  (swap = fix, but puts the music under a corrected VO: picture and voice come from --new, only the music from CapCut.
   Both VO renders must have the same timing and length as the CapCut edit.)
  (--music-db: overall music gain before ducking, for exports where the music bed itself is too loud)

How: the VO-only render is aligned to the CapCut mix (cross-correlation) and subtracted, which leaves the music.
The music is then side-chain compressed by the voice (threshold 0.05, ratio 3, attack 15 ms, release 350 ms),
optionally lowered a few dB more during the hook, and remixed with the original VO. Video is copied untouched.
Check = speech band (300–3400 Hz), 100 ms windows where the voice is within 15 dB of its peak; target ≥ 10 dB.
"""
import subprocess, sys, tempfile, os, wave
import numpy as np
from scipy.signal import correlate, butter, sosfilt

SR = 48000


def wav(src, path, ch):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", str(ch), "-ar", str(SR), path], check=True)


def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    return a.reshape(-1, w.getnchannels())


def wr(p, a):
    f = wave.open(p, "wb"); f.setnchannels(a.shape[1]); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); f.close()


def split(mix, vo):
    m, v = rd(mix), rd(vo)[:, 0]
    mm = m.mean(1)
    c = correlate(mm[:SR * 10], v[:SR * 10], mode="full", method="fft"); lag = int(np.argmax(c) - (SR * 10 - 1))
    if lag > 0: m = m[lag:]
    elif lag < 0: v = v[-lag:]
    n = min(len(m), len(v)); m, v = m[:n], v[:n]
    g = float(np.dot(m.mean(1), v) / np.dot(v, v))
    return m - g * v[:, None], g * v, lag


def report(music, vo, label):
    sos = butter(4, [300, 3400], btype="band", fs=SR, output="sos")
    vb, mb = sosfilt(sos, vo), sosfilt(sos, music.mean(1) if music.ndim > 1 else music)
    win = SR // 10; k = len(vb) // win
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    ev = np.array([db(vb[i * win:(i + 1) * win]) for i in range(k)]); em = np.array([db(mb[i * win:(i + 1) * win]) for i in range(k)])
    sp = ev > ev.max() - 15; d = (ev - em)[sp]
    print(f"{label}: VO over music median {np.median(d):.1f} dB, p10 {np.percentile(d, 10):.1f}, windows < 10 dB: {(d < 10).sum()}/{len(d)}")
    t = np.where(sp)[0] * 0.1
    bad = t[(ev - em)[sp] < 10]
    if len(bad): print("  under 10 dB at (s):", " ".join(f"{x:.1f}" for x in bad[:40]))


def main():
    mode, mix_src, vo_src = sys.argv[1:4]
    args = sys.argv[4:]
    tmp = tempfile.mkdtemp()
    mix, vo = os.path.join(tmp, "mix.wav"), os.path.join(tmp, "vo.wav")
    wav(mix_src, mix, 2); wav(vo_src, vo, 1)
    music, v, lag = split(mix, vo)
    print(f"alignment lag {lag / SR:.3f} s")
    report(music, v, "CapCut mix")
    if mode not in ("fix", "swap"):
        return
    if mode == "swap":
        new_src = args[args.index("--new") + 1]
        m0, v0 = rd(mix), rd(vo)[:, 0]
        if abs(lag) > 48:
            sys.exit("swap needs the CapCut edit in sync with the VO render")
        g = float(np.dot(v, v) / max(np.dot(v0[:len(v)], v), 1e-9))
        old = np.zeros(len(m0)); k = min(len(m0), len(v0)); old[:k] = v0[:k]
        music = m0 - g * old[:, None]  # keeps the music tail after the old VO ends
        nv = os.path.join(tmp, "new.wav"); wav(new_src, nv, 1); nv = rd(nv)[:, 0]
        v = np.zeros(len(m0)); k = min(len(m0), len(nv)); v[:k] = g * nv[:k]
    out = args[0]
    hook_end = float(args[args.index("--hook-end") + 1]) if "--hook-end" in args else 4.2
    hook_db = float(args[args.index("--hook-db") + 1]) if "--hook-db" in args else -5.0
    mp, vp, dp = (os.path.join(tmp, x) for x in ("mus.wav", "vost.wav", "duck.wav"))
    music_db = float(args[args.index("--music-db") + 1]) if "--music-db" in args else 0.0
    music = music * 10 ** (music_db / 20)
    hg = 10 ** (hook_db / 20)
    wr(mp, music); wr(vp, np.stack([v, v], 1))
    vol = f"if(lt(t,{hook_end}),{hg:.3f},if(lt(t,{hook_end + 0.3}),{hg:.3f}+(t-{hook_end})/0.3*{1 - hg:.3f},1))"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp, "-i", vp, "-filter_complex",
                    f"[0:a]volume='{vol}':eval=frame[m];[1:a]asplit[sc][vo];"
                    "[m][sc]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=350:knee=4[d];[d][vo]amix=inputs=2:normalize=0[o]",
                    "-map", "[o]", dp], check=True)
    d = rd(dp); report(d - np.stack([v, v], 1)[:len(d)], v[:len(d)], "Re-ducked")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", new_src if mode == "swap" else mix_src, "-i", dp, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", *([] if mode == "swap" else ["-tag:v", "hvc1"]), "-af", "volume=0.5dB,alimiter=limit=0.89", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR),
                    "-shortest", "-movflags", "+faststart", out], check=True)
    print(out)


if __name__ == "__main__":
    main()
