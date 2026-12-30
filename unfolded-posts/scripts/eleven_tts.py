# ElevenLabs TTS with word timings: writes <out>.mp3 and <out>.words.json ([{word, start, end}] in seconds).
# Usage: python3 scripts/eleven_tts.py <text.txt|-> <out_prefix> [--voice ID] [--model eleven_v3] [--stability 0.5] [--style 0.3]
# eleven_v3 understands inline emotion tags like [tense], [whispers], [sighs]; they are dropped from words.json.
# The key comes from ELEVENLABS_API_KEY (.env) and is sent in a header only, never printed.
import argparse, base64, json, os, sys
import requests

def load_env(path=os.path.join(os.path.dirname(__file__), "..", ".env")):
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k and v and not k.startswith("#"): os.environ.setdefault(k, v)

def words_from_alignment(al):
    """Character alignment -> word list. A word = a run of non-space characters."""
    out, cur, tag = [], None, False
    for ch, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch == "[": tag = True  # v3 emotion tags like [urgent, reading an alert] are not spoken: skip every char inside
        if tag:
            if ch == "]": tag = False
            if cur: out.append(cur); cur = None
            continue
        if ch.isspace():
            if cur: out.append(cur); cur = None
        elif cur is None: cur = {"word": ch, "start": s, "end": e}
        else: cur["word"] += ch; cur["end"] = e
    if cur: out.append(cur)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text"); ap.add_argument("out")
    ap.add_argument("--voice", default="NOpBlnGInO9m6vDvFkFC")  # Spuds Oxley - Grandpa
    ap.add_argument("--model", default="eleven_multilingual_v2")
    ap.add_argument("--stability", type=float, default=None); ap.add_argument("--style", type=float, default=None)
    a = ap.parse_args()
    load_env()
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key: sys.exit("ELEVENLABS_API_KEY missing (put it in .env)")
    text = sys.stdin.read() if a.text == "-" else open(a.text, encoding="utf-8").read()
    text = " ".join(text.split())
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{a.voice}/with-timestamps",
                      headers={"xi-api-key": key, "Content-Type": "application/json"},
                      json={"text": text, "model_id": a.model, "voice_settings": {k: v for k, v in {
                          "stability": a.stability if a.stability is not None else (0.5 if a.model == "eleven_v3" else 0.6),
                          "similarity_boost": 0.8, "style": a.style}.items() if v is not None}}, timeout=300)
    if r.status_code != 200: sys.exit(f"ElevenLabs error {r.status_code}: {r.text[:400]}")
    d = r.json()
    open(a.out + ".mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    words = words_from_alignment(d["alignment"])
    json.dump(words, open(a.out + ".words.json", "w"), indent=1)
    print(f"saved {a.out}.mp3, {len(words)} words, {words[-1]['end']:.2f} s")

if __name__ == "__main__":
    # self-check of the alignment parser
    assert words_from_alignment({"characters": list("Hi you"), "character_start_times_seconds": [0, .1, .2, .3, .4, .5],
                                 "character_end_times_seconds": [.1, .2, .3, .4, .5, .6]}) == [
        {"word": "Hi", "start": 0, "end": .2}, {"word": "you", "start": .3, "end": .6}]
    assert [w["word"] for w in words_from_alignment({"characters": list("[a b] Go"), "character_start_times_seconds": [0] * 8,
                                                     "character_end_times_seconds": [0] * 8})] == ["Go"]
    main()
