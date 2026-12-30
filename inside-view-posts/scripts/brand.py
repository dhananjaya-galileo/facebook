# Draws the page's profile picture and cover photo (assets/page/) on white. The logo is "IV" for InnerView: a solid I, and a V opened up to
# show the layers inside it. All drawn here, so it is ours.   python3 scripts/brand.py
import os
from PIL import Image, ImageDraw, ImageFont
from common import ROOT, TAGLINE

OUT, MONT = os.path.join(ROOT, "assets", "page"), os.path.join(ROOT, "assets", "fonts", "Montserrat.ttf")
NAVY, TEAL, CORAL, GREY, WHITE = (13, 27, 42), (18, 178, 160), (255, 107, 74), (92, 106, 122), (255, 255, 255)
Z = 4  # drawn 4x larger, then reduced: smooth edges

def mont(size, weight): f = ImageFont.truetype(MONT, round(size * Z)); f.set_variation_by_axes([weight]); return f

def vee(d, x, y, h, arm=0.235, sl=1.98, w=1.16, only=None):
    """The layered V, h tall, its top left corner at (x, y); only = draw just this colour's layer. Returns its width."""
    W = h * w / 2; cx = x + W
    def band(o1, o2, c):  # from o1 to o2 inwards from the outer edge, cut flat at the baseline
        if only and c != only: return
        o1, o2 = o1 * h, o2 * h; tip = (W - o1) * sl; foot = min(tip, h); half = W - o1 - foot / sl
        d.polygon([(px * Z, py * Z) for px, py in ((cx - W + o1, y), (cx - W + o2, y), (cx, y + (W - o2) * sl), (cx + W - o2, y), (cx + W - o1, y),
                                                   (cx + half, y + foot), (cx - half, y + foot))], fill=c)
    gap = 0.038
    band(0, arm, NAVY); band(arm + gap, arm + gap + 0.1, TEAL); band(arm + 2 * gap + 0.1, w / 2, CORAL)
    return 2 * W

def wordmark(d, x, base, size):
    """INNERVIEW with the layered V, starting at x on the baseline. Returns where it ends."""
    f = mont(size, 800); cap = -f.getbbox("I", anchor="ls")[1] / Z
    for part in ("INNER", "V", "IEW"):
        if part == "V": x += 2 + vee(d, x - 2, base - cap, cap, arm=0.25)
        else: d.text((x * Z, base * Z), part, font=f, fill=NAVY, anchor="ls"); x += f.getlength(part) / Z
    return x

def tagline(d, x, base, size=27, gap=4.2, text=TAGLINE):
    f = mont(size, 600)
    for c in text: d.text((x * Z, base * Z), c, font=f, fill=GREY, anchor="ls"); x += f.getlength(c) / Z + gap
    return x - gap

def logo(d, size, h, only=None):
    """IV in the middle of a size x size square; only = one layer (NAVY is the V; "I" is the I)."""
    bar, gap = h * 0.244, h * 0.068; x, y = (size - bar - gap - h * 1.16) / 2, (size - h) / 2
    if only in (None, "I"): d.rectangle((x * Z, y * Z, (x + bar) * Z - 1, (y + h) * Z - 1), fill=NAVY)
    if only != "I": vee(d, x + bar + gap, y, h, only=only)
    return x + bar + gap + h * 0.58, y + h * 0.1  # the heart of the V, where everything comes from

def profile():
    im = Image.new("RGB", (1080 * Z, 1080 * Z), WHITE); logo(ImageDraw.Draw(im), 1080, 500)  # inside Facebook's round crop
    im.resize((1080, 1080), Image.LANCZOS).save(os.path.join(OUT, "profile.png"))

def cover():
    """1640 x 924: phones show all of it, computers only the middle 607 px of the height, so the words stay in there."""
    W, H = 1640, 924; im = Image.new("RGB", (W * Z, H * Z), WHITE); d = ImageDraw.Draw(im)
    vee(d, 965, -70, 1100)  # the giant V, running off the top, right and bottom
    wordmark(d, 120, H / 2 + 22, 128); tagline(d, 128, H / 2 + 100)  # the line starts under the left edge of the I
    im.resize((W, H), Image.LANCZOS).save(os.path.join(OUT, "cover.png"))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); profile(); cover(); print("saved", OUT)
