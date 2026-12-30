# Reel cover (user, 2026-12-15): script.json "thumbnail": {"image": "img/bN.png"} -> thumbnail.jpg, 1080x1920:
# the strongest inside picture full frame, with no text and no logo (user, 2026-12-15).
# Usage: python3 scripts/thumb.py posts/reels/<dir> [...]
import json, os, sys
from PIL import Image, ImageOps
from reel import W, H

def make(d):
    t = json.load(open(os.path.join(d, "script.json")))["thumbnail"]
    img = ImageOps.fit(Image.open(os.path.join(d, t["image"])).convert("RGB"), (W, H), Image.LANCZOS)
    out = os.path.join(d, "thumbnail.jpg"); img.save(out, quality=92); return out

if __name__ == "__main__":
    for d in sys.argv[1:]: print(make(d))
