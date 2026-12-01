#!/usr/bin/env python3
"""Generate a Spanish voiceover with ElevenLabs + word-level timestamps.

Usage:
  python3 tools/tts.py "[euphoric] ¡Ha entrado! [disbelief] No te lo puedes creer..." out/voiceover   [--voice ID] [--model ID]

Use ElevenLabs v3 audio tags in square brackets to direct the tone (they are not spoken
and are removed from the caption timings).

Writes:
  out/voiceover.mp3          the audio
  out/voiceover.words.json   [{"word": "Ha", "start": 0.0, "end": 0.21}, ...]  (drives the captions)

The API key is injected by the cloud environment's network proxy (network secret
for api.elevenlabs.io), so nothing secret is read or stored here.
Defaults come from brand/voice.md.
"""
import argparse, base64, json, sys, urllib.request

VOICE_ID = "D7dkYvH17OKLgp4SLulf"  # Martin Osborne - Polished and Energetic (es)
MODEL_ID = "eleven_v3"  # supports audio tags: [euphoric] [nervous] [laughs] [whispers] [sighs] [sarcastic]...
SETTINGS = {"stability": 0.0, "similarity_boost": 0.8, "use_speaker_boost": True}  # v3 stability: 0.0 Creative (most expressive), 0.5 Natural, 1.0 Robust


def words_from_alignment(al):
    chars, starts, ends = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, s = [], "", None
    for c, a, b in zip(chars, starts, ends):
        if c.isspace():
            if cur:
                words.append({"word": cur, "start": round(s, 3), "end": round(e, 3)})
            cur, s = "", None
            continue
        if s is None:
            s = a
        cur, e = cur + c, b
    if cur:
        words.append({"word": cur, "start": round(s, 3), "end": round(e, 3)})
    return words


def strip_tags(words):
    """Drop audio tags like [euphoric] (possibly split over several 'words') so captions show only spoken words."""
    out, inside = [], False
    for w in words:
        t = w["word"]
        if t.startswith("["):
            inside = True
        if not inside:
            out.append(w)
        if t.endswith("]"):
            inside = False
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("text")
    p.add_argument("out_prefix")
    p.add_argument("--voice", default=VOICE_ID)
    p.add_argument("--model", default=MODEL_ID)
    a = p.parse_args()
    body = json.dumps({"text": a.text, "model_id": a.model, "voice_settings": SETTINGS}).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{a.voice}/with-timestamps?output_format=mp3_44100_128",
        data=body,
        headers={"Content-Type": "application/json", "xi-api-key": "proxy-injected"},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs error {e.code}: {e.read().decode()[:500]}")
    open(a.out_prefix + ".mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    words = strip_tags(words_from_alignment(d["alignment"]))
    json.dump(words, open(a.out_prefix + ".words.json", "w"), ensure_ascii=False, indent=1)
    print(f"{a.out_prefix}.mp3  ({words[-1]['end']:.1f}s, {len(words)} words)")


if __name__ == "__main__":
    main()
