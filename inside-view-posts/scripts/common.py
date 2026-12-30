# Shared helpers: paths, brand colours, the post registry.
import datetime, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REGISTRY = os.path.join(ROOT, "registry.jsonl")
FONT = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
BRAND, TAGLINE = "INNERVIEW", "SEE WHAT'S INSIDE EVERYTHING"  # page name (user, 2026-12-14); change it here and everything follows
GOLD, WHITE, GREY = (245, 197, 24), (255, 255, 255), (160, 160, 160)

def registry():
    return [json.loads(l) for l in open(REGISTRY, encoding="utf-8") if l.strip()] if os.path.exists(REGISTRY) else []

def register(entry):
    with open(REGISTRY, "a", encoding="utf-8") as f:
        f.write(json.dumps({"date": datetime.date.today().isoformat(), **entry}, ensure_ascii=False) + "\n")

def slug(s, n=40):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:n].strip("-")
