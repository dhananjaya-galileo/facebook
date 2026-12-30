# Use a real, reusable image instead of a Flow one: download it, grade it to the page look, save it, and record the credit.
# Usage: python3 scripts/fetch_image.py <image_url> <posts/<type>/<dir>/img/hero.png | img/bN.png> --credit "NASA/JPL-Caltech" --license "Public domain"
# Only hosts that publish reusable images, and only licenses that allow edits and commercial use, are accepted.
# Editing does NOT make a copyrighted photo free to use; the license is what matters. build.py prints the credit in the caption.
import argparse, io, json, os, re, sys
import requests
from PIL import Image, ImageEnhance

ALLOWED_HOSTS = ("nasa.gov", "noaa.gov", "usgs.gov", "nih.gov", "cdc.gov", "nps.gov", "esa.int", "eso.org", "stsci.edu",
                 "noirlab.edu", "wikimedia.org")
LICENSE_OK = re.compile(r"^(public domain|cc0|cc by(-sa)? [0-9.]+( igo)?)$", re.I)  # no NC (commercial use) or ND (no edits)

def grade(img):
    """The house look: a touch brighter, more contrast and colour, crisper."""
    img = ImageEnhance.Brightness(img).enhance(1.04)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    img = ImageEnhance.Color(img).enhance(1.18)
    return ImageEnhance.Sharpness(img).enhance(1.15)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("out")
    ap.add_argument("--credit", required=True); ap.add_argument("--license", required=True)
    a = ap.parse_args()
    host = a.url.split("/")[2].lower()
    if not any(host == h or host.endswith("." + h) for h in ALLOWED_HOSTS): sys.exit(f"{host} is not an allowed image source")
    if not LICENSE_OK.match(a.license.strip()): sys.exit(f"license '{a.license}' not allowed (use Public domain, CC0, CC BY x.x, CC BY-SA x.x)")
    r = requests.get(a.url, headers={"User-Agent": "TheUnfoldedPosts/1.0 (image fetch)"}, timeout=60)
    r.raise_for_status()
    img = Image.open(io.BytesIO(r.content)).convert("RGB")
    if min(img.size) < 900: sys.exit(f"image too small ({img.width}x{img.height}); find a larger version")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    grade(img).save(a.out)
    d = os.path.dirname(os.path.dirname(os.path.abspath(a.out)))  # posts/<type>/<dir>
    meta = next(p for p in (os.path.join(d, "post.json"), os.path.join(d, "script.json")) if os.path.exists(p))
    m = json.load(open(meta))
    m["image_credits"] = [c for c in m.get("image_credits", []) if c["url"] != a.url] + [{"credit": a.credit, "license": a.license, "url": a.url}]
    json.dump(m, open(meta, "w"), indent=1, ensure_ascii=False)
    print(f"saved {a.out} ({img.width}x{img.height}), credit recorded in {os.path.basename(meta)}")

assert LICENSE_OK.match("CC BY-SA 3.0 IGO") and LICENSE_OK.match("Public domain") and not LICENSE_OK.match("CC BY-NC 4.0")

if __name__ == "__main__":
    main()
