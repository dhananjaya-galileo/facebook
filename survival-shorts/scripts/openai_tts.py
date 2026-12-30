# OpenAI narration with word timings: TTS -> <out>.wav, then Whisper word timestamps -> <out>.words.json
# ([{word, start, end}] seconds, same format as eleven_tts.py, so the timeline/sound scripts read either).
# Usage: python3 scripts/openai_tts.py <text.txt|-> <out_prefix> [--voice ash] [--model gpt-4o-mini-tts] [--style "..."]
# The key comes from OPENAI_API_KEY (.env) and is sent in a header only, never printed.
import argparse, json, os, sys
import requests

STYLE = ("Narrate like a warm, gravelly old storyteller grandpa: calm, steady pace, low voice, a little dry humour, "
         "one even tone, no dramatic shouting.")

def load_env(path=os.path.join(os.path.dirname(__file__), "..", ".env")):
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k and v and not k.startswith("#"): os.environ.setdefault(k, v)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text"); ap.add_argument("out")
    ap.add_argument("--voice", default="ash"); ap.add_argument("--model", default="gpt-4o-mini-tts")
    ap.add_argument("--style", default=STYLE)
    a = ap.parse_args()
    load_env()
    key = os.environ.get("OPENAI_API_KEY")
    if not key: sys.exit("OPENAI_API_KEY missing (put it in .env)")
    H = {"Authorization": f"Bearer {key}"}
    text = sys.stdin.read() if a.text == "-" else open(a.text, encoding="utf-8").read()
    text = " ".join(text.split())
    r = requests.post("https://api.openai.com/v1/audio/speech", headers=H, timeout=300,
                      json={"model": a.model, "voice": a.voice, "input": text, "instructions": a.style, "response_format": "wav"})
    if r.status_code != 200: sys.exit(f"OpenAI TTS error {r.status_code}: {r.text[:400]}")
    open(a.out + ".wav", "wb").write(r.content)
    with open(a.out + ".wav", "rb") as f:
        t = requests.post("https://api.openai.com/v1/audio/transcriptions", headers=H, timeout=300,
                          files={"file": ("voice.wav", f, "audio/wav")},
                          data={"model": "whisper-1", "response_format": "verbose_json", "timestamp_granularities[]": "word", "prompt": text})
    if t.status_code != 200: sys.exit(f"OpenAI transcription error {t.status_code}: {t.text[:400]}")
    words = [{"word": w["word"], "start": w["start"], "end": w["end"]} for w in t.json().get("words", [])]
    json.dump(words, open(a.out + ".words.json", "w"), indent=1)
    print(f"saved {a.out}.wav, {len(words)} words, {words[-1]['end'] if words else 0:.2f} s")

if __name__ == "__main__":
    main()
