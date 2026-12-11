"""Assemble the VO: each take (normalised to -16 LUFS, untrimmed) placed so its first word starts at the given time.
Writes assets/voiceover.wav + assets/voiceover.words.json."""
import json, subprocess, os
R = os.path.dirname(os.path.abspath(__file__))
T = f"{R}/assets/vo-takes"
LINES = [("00-narr-hook", 0.2), ("01-narr-swing", 4.3), ("02-dani-buscador", 9.95), ("03-marta-excusas", 12.55),
         ("04-antonio-comentarista", 18.05), ("05-dani-contable", 23.25), ("06-antonio-dejo", 28.25), ("07-narr-cierre", 30.0)]
words, inp, flt = [], [], []
for i, (take, at) in enumerate(LINES):
    ws = json.load(open(f"{T}/{take}.words.json")); ws = ws["words"] if isinstance(ws, dict) else ws
    off = at - ws[0]["start"]
    norm = f"{T}/norm/{take}.full.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{T}/{take}.mp3", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "1", norm], check=True)
    inp += ["-i", norm]; flt.append(f"[{i}]adelay={int(round(off * 1000))}[a{i}]")
    words += [dict(w, start=w["start"] + off, end=w["end"] + off) for w in ws]
flt.append("".join(f"[a{i}]" for i in range(len(LINES))) + f"amix=inputs={len(LINES)}:normalize=0[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[o]", f"{R}/assets/voiceover.wav"], check=True)
json.dump(words, open(f"{R}/assets/voiceover.words.json", "w"), ensure_ascii=False, indent=0)
print("end of VO:", round(words[-1]["end"], 2))
