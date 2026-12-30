# Reel cover (thumbnail), 1080x1920, in the "layered" style: a small letter-spaced kicker, a giant title behind the subject,
# the subject cut out (Apple Vision, scripts/subject_mask.swift) and standing in front of the letters, a short line under it.
# Usage: python3 scripts/thumb.py posts/reels/<dir>     (reads script.json "thumbnail", writes thumbnail.jpg)
#   "thumbnail": {"kicker": "WHY EVERYONE IS TALKING ABOUT", "title": "EL NIÑO", "sub": "WHEN THE PACIFIC FLIPS",
#                 "image": "img/thumb.png"}
# Same structure on every cover: white title at TITLE_Y, small lines on light green bars, the scene darkened behind the text when bright.
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageStat
from common import ROOT, WHITE

W, H = 1080, 1920
ANTON = os.path.join(ROOT, "assets", "fonts", "Anton-Regular.ttf")
MONT = os.path.join(ROOT, "assets", "fonts", "Montserrat.ttf")
# added to every thumbnail prompt so Flow composes for the layered title
FRAMING = ("Vertical 9:16 cover. One clear hero subject, large and sharp, standing in the lower-middle of the frame with its top "
           "reaching about 33% down the frame; clean open sky or simple background across the top third where a giant title will go; "
           "cinematic light, rich colour, shallow depth of field.")

def mont(size, weight=800):
    f = ImageFont.truetype(MONT, size); f.set_variation_by_axes([weight]); return f

def cover(img):
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))

def cutout(bg):
    """The foreground subject with a transparent background, or None if Vision finds no subject."""
    with tempfile.TemporaryDirectory() as t:
        src, out = os.path.join(t, "in.png"), os.path.join(t, "out.png")
        bg.save(src)
        r = subprocess.run(["swift", os.path.join(ROOT, "scripts", "subject_mask.swift"), src, out], capture_output=True, text=True)
        if r.returncode or not os.path.exists(out): print("no subject cut-out:", (r.stdout + r.stderr).strip()[-120:]); return None
        return Image.open(out).convert("RGBA").resize(bg.size)

def spaced(d, xy, text, font, fill, gap, stroke=0, stroke_fill=None):
    """Letter-spaced line centred on xy[0]."""
    widths = [d.textlength(c, font=font) for c in text]
    x = xy[0] - (sum(widths) + gap * (len(text) - 1)) / 2
    for c, w in zip(text, widths):
        d.text((x, xy[1]), c, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill); x += w + gap

TITLE_Y = 0.19  # the title's top: the same place on every cover (the Moon cover is the reference)
INK = (255, 255, 255)  # small lines are white

def fit(text, font_for, start, max_w, step=2, floor=24):
    size = start
    while size > floor and font_for(size).getlength(text) > max_w: size -= step
    return font_for(size)

# The small lines: letter-spaced, soft shadow; the kicker white, the sub line in the page's gold (user's pick, 2026-12-01).
SMALL_STYLE = "gold"  # gold | clean | frosted | dark-edge
GOLD_SOFT = (246, 200, 80)

def line_width(text, f, gap):
    """Width of a letter-spaced small line."""
    return sum(f.getlength(c) for c in text) + gap * (len(text) - 1)

def marker(img, text, y, f, gap, second=False):
    """A small letter-spaced line, centred, styled by SMALL_STYLE. Returns its bottom."""
    d = ImageDraw.Draw(img)
    asc, desc = f.getmetrics()
    w = line_width(text, f, gap)
    ink = GOLD_SOFT if (SMALL_STYLE == "gold" and second) else INK
    if SMALL_STYLE == "frosted":  # a thin translucent dark band behind the line
        band = Image.new("RGBA", img.size)
        ImageDraw.Draw(band).rounded_rectangle(((W - w) / 2 - 26, y - 8, (W + w) / 2 + 26, y + asc + desc + 8), 8, fill=(0, 0, 0, 120))
        img.alpha_composite(band)
    stroke = 2 if SMALL_STYLE == "dark-edge" else 0
    sh = Image.new("RGBA", img.size); spaced(ImageDraw.Draw(sh), (W / 2, y + 3), text, f, (0, 0, 0, 200), gap, stroke + 3, (0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))  # soft shadow, the main thing that makes white read on bright scenes
    spaced(d, (W / 2, y), text, f, ink, gap, stroke, (0, 0, 0) if stroke else None)
    return y + asc + desc

def coverage(alpha, mask):
    return ImageStat.Stat(Image.composite(alpha, Image.new("L", (W, H)), mask)).sum[0] / max(ImageStat.Stat(mask).sum[0], 1)

def readable(alpha, letters, ty, th):
    """Like the references: every letter keeps at least 60% visible, and the top half of the word stays clear."""
    top_half = Image.new("L", (W, H)); ImageDraw.Draw(top_half).rectangle((0, 0, W, ty + th * 0.5), fill=255)
    top_letters = Image.composite(letters[0], Image.new("L", (W, H)), top_half) if letters else None
    for m in letters[1:]:
        if coverage(alpha, m) > 0.40: return False
    return coverage(alpha, top_letters) <= 0.06

def place(bg, subject, mask, ty, th, letters, target=0.18, max_zoom=1.7):
    """Zoom and shift the scene so the subject rises into the bottom of the title and hides about `target` of the letters,
    like the reference thumbnails (the person standing in front of KENYA). Returns the new (bg, subject)."""
    a = subject.getchannel("A")
    bb = a.point(lambda p: 255 if p > 128 else 0).getbbox()
    if not bb: return bg, subject
    st, cx = bb[1], (bb[0] + bb[2]) / 2
    best = None
    for k in range(0, 21):  # subject top from just under the title up to 30% into it
        T = ty + th * (1.0 - 0.035 * k)
        # zoom z and crop (x0, y0) so the subject top lands at T: y0 = st*z - T, with the crop inside the zoomed image
        z = max(1.0, T / st if st > T else 1.0, (H - T) / max(H - st, 1) if st > T else 1.0)
        if st < T: z = max(1.0, T / max(st, 1))  # move down: needs y0 >= 0
        if z > max_zoom: continue
        y0 = st * z - T
        if not (0 <= y0 <= H * z - H + 0.5): continue
        x0 = min(max(cx * z - W / 2, 0), W * z - W)
        moved = a.resize((round(W * z), round(H * z))).crop((round(x0), round(y0), round(x0) + W, round(y0) + H))
        c = coverage(moved, mask)
        if c > target * 1.4 or not readable(moved, letters, ty, th): break  # going higher only hides more
        best = (z, x0, y0, c)
    if not best: return bg, subject
    z, x0, y0, c = best
    box = (round(x0), round(y0), round(x0) + W, round(y0) + H)
    zoom = lambda im: im.resize((round(W * z), round(H * z)), Image.LANCZOS).crop(box)
    print(f"subject placed: zoom {z:.2f}, hides {c:.0%} of the title")
    return zoom(bg), zoom(subject)

def render(bg_path, kicker, title, sub, out):
    bg = cover(Image.open(bg_path).convert("RGB"))
    bg = ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.12)).enhance(1.08)
    subject = cutout(bg)

    # the big white title, as large as fits (capped so short words don't swallow the frame)
    tf = fit(title, lambda n: ImageFont.truetype(ANTON, n), 400, W - 90, step=6, floor=120)
    box = tf.getbbox(title); tw = box[2] - box[0]
    cap = tf.getbbox("H")  # place by capital height, so accents (Ñ, É) don't push one title lower than the others
    ty = int(H * TITLE_Y)
    th = cap[3] - cap[1]
    top = ty - (cap[1] - box[1])  # where accents reach, if any
    small = lambda text, start, gap: next(mont(n, 800) for n in range(start, 23, -2) if line_width(text, mont(n, 800), gap) <= W - 140 or n <= 25)
    kf = small(kicker.upper(), 42, 9) if kicker else None
    sf = small(sub.upper(), 48, 6) if sub else None
    mask = Image.new("L", (W, H)); ImageDraw.Draw(mask).text(((W - tw) / 2 - box[0], ty - cap[1]), title, font=tf, fill=255)

    # one mask per letter, for the readability check (letters[0] is the whole word)
    letters, x = [mask], (W - tw) / 2 - box[0]
    for i, ch in enumerate(title):
        if ch.strip():
            m = Image.new("L", (W, H)); ImageDraw.Draw(m).text((x + tf.getlength(title[:i]), ty - cap[1]), ch, font=tf, fill=255)
            letters.append(m)
    if subject: bg, subject = place(bg, subject, mask, ty, th, letters)
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-W * 0.35, -H * 0.2, W * 1.35, H * 1.2), fill=255)
    bg = Image.composite(bg, ImageEnhance.Brightness(bg).enhance(0.55), v.filter(ImageFilter.GaussianBlur(220)))

    # background check: white letters need a dark enough scene behind them, so darken the text band until it is
    band = (max(0, top - 140), min(H, ty + th + 160))
    mean = ImageStat.Stat(bg.crop((0, band[0], W, band[1])).convert("L")).mean[0]
    if mean > 85:
        k = 1 - 85 / mean  # how much to darken
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, band[0], W, band[1]), fill=round(255 * k))
        bg = Image.composite(Image.new("RGB", (W, H)), bg, m.filter(ImageFilter.GaussianBlur(90)))
    out_img = bg.convert("RGBA")

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); glow.putalpha(mask.filter(ImageFilter.GaussianBlur(22)).point(lambda p: p * 0.6))
    out_img.alpha_composite(glow)
    letters = Image.new("RGBA", (W, H), WHITE + (0,)); letters.putalpha(mask)
    out_img.alpha_composite(letters)
    # the subject stands in front of the letters, unless it would hide too much of the word to read
    if subject:
        if coverage(subject.getchannel("A"), mask) < 0.30: out_img.alpha_composite(subject)
        else: print("subject would hide the title; kept it behind the letters")

    # the two small lines, outlined in light green, above and below the title
    if kf: marker(out_img, kicker.upper(), top - kf.getmetrics()[0] - kf.getmetrics()[1] - 40, kf, 9)
    if sf: marker(out_img, sub.upper(), ty + th + 40, sf, 6, second=True)
    out_img.convert("RGB").save(out, quality=92)

def from_dir(d):
    s = json.load(open(os.path.join(d, "script.json")))
    t = s.get("thumbnail")
    if not t: return False
    render(os.path.join(d, t.get("image", "img/thumb.png")), t.get("kicker", ""), t["title"], t.get("sub", ""),
           os.path.join(d, "thumbnail.jpg"))
    return True

if __name__ == "__main__":
    for d in sys.argv[1:]:
        print(("saved " + os.path.join(d, "thumbnail.jpg")) if from_dir(d) else f"{d}: no \"thumbnail\" in script.json")
