"""Assemble the dialogue VO: each take (loudness-normalised, untrimmed) placed so its first word starts at the given time.
Writes assets/voiceover.wav + assets/voiceover.words.json + subs.json (film-style subtitle lines)."""
import json, subprocess, os
R = os.path.dirname(os.path.abspath(__file__))
T = f"{R}/assets/vo-takes"
# (take, first-word time in the reel, gain dB, subtitle groups (word-index ranges) or None = one line)
LINES = [
    ("01-dani-aqui", 0.35, 0, None),
    ("02-marta-tres", 2.85, 0, None),
    ("03-dani-aquiesta", 10.25, 0, None),
    ("04-marta-suerte", 17.45, 0, None),
    ("05-dani-mucha", 19.95, 0, None),
    ("06-marta-puntos", 21.85, 0, None),
    ("07-dani-borrado", 26.05, 0, None),
    ("08-narrador", 29.1, 0, [(0, 6), (6, 12), (12, 14), (14, 16), (16, 20)]),
]
words, subs, inp, flt = [], [], [], []
for i, (take, at, gain, groups) in enumerate(LINES):
    ws = json.load(open(f"{T}/{take}.words.json"))
    ws = ws["words"] if isinstance(ws, dict) else ws
    off = at - ws[0]["start"]
    norm = f"{T}/norm/{take}.full.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{T}/{take}.mp3", "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11,volume={gain}dB",
                    "-ar", "48000", "-ac", "1", norm], check=True)
    inp += ["-i", norm]; flt.append(f"[{i}]adelay={int(round(off * 1000))}[a{i}]")
    shifted = [dict(w, start=w["start"] + off, end=w["end"] + off) for w in ws]
    words += shifted
    for a, b in (groups or [(0, len(ws))]):
        g = shifted[a:b]
        subs.append([round(g[0]["start"] - 0.05, 2), round(g[-1]["end"] + 0.35, 2), " ".join(w["word"] for w in g)])
# a subtitle never overlaps the next one
for k in range(len(subs) - 1):
    subs[k][1] = min(subs[k][1], subs[k + 1][0])
flt.append("".join(f"[a{i}]" for i in range(len(LINES))) + f"amix=inputs={len(LINES)}:normalize=0[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[o]", f"{R}/assets/voiceover.wav"], check=True)
json.dump(words, open(f"{R}/assets/voiceover.words.json", "w"), ensure_ascii=False, indent=0)
json.dump(subs, open(f"{R}/assets/subs.json", "w"), ensure_ascii=False, indent=1)
for s in subs: print(s)
print("end of VO:", round(words[-1]["end"], 2))
