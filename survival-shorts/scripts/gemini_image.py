# Generate one image with Gemini (concept frames, character sheets, thumbnails, backdrop plates).
# Usage: python3 scripts/gemini_image.py <out.png> "<prompt>" [--ref a.png ...] [--model gemini-3-pro-image] [--aspect 16:9]
# The key comes from GEMINI_API_KEY (.env) and is sent in a header only, never printed.
import argparse, base64, mimetypes, os, sys
import requests

def load_env(path=os.path.join(os.path.dirname(__file__), "..", ".env")):
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k and v and not k.startswith("#"): os.environ.setdefault(k, v)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("prompt")
    ap.add_argument("--ref", nargs="*", default=[]); ap.add_argument("--model", default="gemini-3-pro-image")
    ap.add_argument("--aspect", default="16:9")
    a = ap.parse_args()
    load_env()
    key = os.environ.get("GEMINI_API_KEY")
    if not key: sys.exit("GEMINI_API_KEY missing (put it in .env)")
    parts = [{"text": a.prompt}]
    for r in a.ref:
        parts.append({"inline_data": {"mime_type": mimetypes.guess_type(r)[0] or "image/png", "data": base64.b64encode(open(r, "rb").read()).decode()}})
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE", "TEXT"], "imageConfig": {"aspectRatio": a.aspect}}}
    r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent",
                      headers={"x-goog-api-key": key, "Content-Type": "application/json"}, json=body, timeout=300)
    if r.status_code != 200: sys.exit(f"Gemini error {r.status_code}: {r.text[:400]}")
    for c in r.json().get("candidates", []):
        for p in c.get("content", {}).get("parts", []):
            d = p.get("inlineData") or p.get("inline_data")
            if d:
                os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
                open(a.out, "wb").write(base64.b64decode(d["data"]))
                print("saved", a.out); return
            if p.get("text"): print("model:", p["text"][:300])
    sys.exit("no image in response")

if __name__ == "__main__":
    main()
