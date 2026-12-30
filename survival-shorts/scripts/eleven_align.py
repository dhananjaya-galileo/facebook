# Word timings for voice files made on the ElevenLabs website (they come without timestamps).
# Usage: python3 scripts/eleven_align.py <series>/<ep>
# Reads <ep>/voice_manual/Lxx.mp3 + the line text in plan.py, calls ElevenLabs forced alignment,
# writes <ep>/voice/Lxx.mp3 and Lxx.words.json ([{word, start, end}] in seconds), the same files eleven_tts.py makes.
# The key comes from ELEVENLABS_API_KEY (.env) and is sent in a header only, never printed.
import json, os, re, runpy, shutil, sys, time
import requests
sys.path.insert(0, os.path.dirname(__file__))
from eleven_tts import load_env

def main():
    load_env()
    key = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("ELEVENLABS_API_KEY missing (put it in .env)")
    d = os.path.join(os.path.dirname(__file__), "..", "episodes", sys.argv[1])
    src, dst = os.path.join(d, "voice_manual"), os.path.join(d, "voice")
    os.makedirs(dst, exist_ok=True)
    for lid, _, text in runpy.run_path(os.path.join(d, "plan.py"))["LINES"]:
        out = os.path.join(dst, lid + ".words.json")
        if os.path.exists(out): continue
        spoken = " ".join(re.sub(r"\[[^\]]*\]", " ", text).split())  # v3 tags are not spoken
        with open(os.path.join(src, lid + ".mp3"), "rb") as f:
            r = requests.post("https://api.elevenlabs.io/v1/forced-alignment", headers={"xi-api-key": key},
                              files={"file": (lid + ".mp3", f, "audio/mpeg")}, data={"text": spoken}, timeout=300)
        if r.status_code != 200: sys.exit(f"{lid}: ElevenLabs error {r.status_code}: {r.text[:300]}")
        words = [{"word": w["text"], "start": w["start"], "end": w["end"]} for w in r.json()["words"] if w["text"].strip()]
        shutil.copy2(os.path.join(src, lid + ".mp3"), os.path.join(dst, lid + ".mp3"))
        json.dump(words, open(out, "w"), indent=1)
        print(f"{lid}: {len(words)} words, {words[-1]['end']:.2f} s")
        time.sleep(0.5)

if __name__ == "__main__":
    main()
