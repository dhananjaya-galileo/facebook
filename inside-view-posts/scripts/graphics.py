# Code-drawn scenes for the three comparison series. They follow the look of the user's reference reels, not our usual reels (user 2026-12-13;
# frames in inbox/reference-videos/reel2-4, reel2-5, reel2-7). script.json gets a "graphic", and each beat with "media": "graphic" shows one "step":
#   size ladder  ("start", 1, 2... "all"): {"measure": "length"|"height" (what "value" is in the picture; planets: height, or Saturn's rings shrink it),
#                 "float": true (planets: centred, not on the ground), "items": [{"name", "value", "show", "prompt"}]}
#   side by side ("start", 1, 2... "all"): {"title", "event" ("SOLAR STORM"), "payoff", "items": [{"name", "sub", "show", "prompt"}]}
#   head to head (1, 2... "all"): {"left": {"name", "prompt"}, "right": {...}, "rows": [{"label", "left", "right", "unit", "as": "number"|"ring"|"dots", "tag"}]}
# Optional in all three: "bg" (a Flow prompt for the background) and "note" ("not to scale", "simulated"...).
import math, os, random, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont
from common import FONT, ROOT, WHITE
from reel import wrap

W, H, TOP, BOTTOM = 1080, 1920, 265, 1250  # the wordmark is above TOP, the spoken captions are below BOTTOM
TEAL, CORAL, GREY, NAVY = (72, 214, 196), (255, 112, 96), (176, 184, 200), (9, 13, 28)
ORANGE, YELLOW, PALE = (255, 150, 70), (255, 214, 92), (206, 213, 228)
NEBULA = "Deep space seen through a telescope: black sky with faint blue-grey gas clouds, a few small glowing red and icy blue nebula knots near the edges, fine stars, dark empty centre."
KINDS = {"size ladder": (3, 8), "side by side": (3, 8), "head to head": (2, 3)}  # series -> how many steps it may have

def mont(size, weight): f = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "Montserrat.ttf"), size); f.set_variation_by_axes([weight]); return f

def cutout(bg):
    """The foreground subject with a transparent background, or None if Vision finds no subject."""
    with tempfile.TemporaryDirectory() as t:
        src, out = os.path.join(t, "in.png"), os.path.join(t, "out.png")
        bg.save(src)
        r = subprocess.run(["swift", os.path.join(ROOT, "scripts", "subject_mask.swift"), src, out], capture_output=True, text=True)
        if r.returncode or not os.path.exists(out): print("no subject cut-out:", (r.stdout + r.stderr).strip()[-120:]); return None
        return Image.open(out).convert("RGBA").resize(bg.size)

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def din(n): return ImageFont.truetype(FONT, n)
def steps(s): g = s["graphic"]; return g["rows"] if s["series"] == "head to head" else g["items"]
def pictures(s):
    g = s["graphic"]
    return [g["left"], g["right"]] if s["series"] == "head to head" else g["items"]

def check(s):
    """Why this script's graphic can't be drawn, or None."""
    used = [b.get("step") for b in s["beats"] if b["media"] == "graphic"]
    if s["series"] not in KINDS: return "\"media\": \"graphic\" is only for the series " + ", ".join(KINDS) if used else None
    try: rows, pics = steps(s), pictures(s)
    except KeyError as e: return f"\"graphic\" is missing {e}"
    lo, hi = KINDS[s["series"]]
    if not lo <= len(rows) <= hi: return f"a {s['series']} graphic has {lo} to {hi} steps, not {len(rows)}"
    want = (["start"] if s["series"] != "head to head" else []) + list(range(1, len(rows) + 1)) + ["all"]
    if [x for k, x in enumerate(used) if not k or used[k - 1] != x] != want: return f"the graphic beats must show \"step\" {want}, in this order"
    if "start" in want and s["beats"][0]["media"] != "graphic": return "the first beat is the drawn scene itself: \"media\": \"graphic\", \"step\": \"start\""
    if any(not p.get("name") for p in pics): return "every picture needs a \"name\""
    if s["series"] == "size ladder":
        v = [i.get("value", 0) for i in rows]
        if v != sorted(v) or v[0] <= 0: return "size ladder values must be real sizes in one unit, smallest first"
        if s["graphic"].get("measure") not in ("length", "height"): return "\"measure\" must be length or height"

def jobs(s, d):
    """Free Flow images the graphic needs: (path, prompt)."""
    if s["series"] not in KINDS: return []
    g, cut = s["graphic"], " The whole subject in frame with nothing cropped, straight side view, alone on a plain light grey studio background."
    out = [(os.path.join(d, "img", f"g{i + 1}.png"), p.get("prompt", p["name"]) + cut) for i, p in enumerate(pictures(s))]
    bg = g.get("bg") or (NEBULA if s["series"] == "size ladder" else None)
    return out + ([(os.path.join(d, "img", "gbg.png"), bg)] if bg else [])

def place(canvas, im, x, y, w, h):
    """Draw im scaled to w x h at (x, y), reading only the part that is on screen (the next object can be thousands of pixels wide)."""
    x0, y0, x1, y1 = max(0, math.floor(x)), max(0, math.floor(y)), min(W, math.ceil(x + w)), min(H, math.ceil(y + h))
    if x1 <= x0 or y1 <= y0 or w < 1 or h < 1: return
    sx, sy = im.width / w, im.height / h
    box = (max(0, (x0 - x) * sx), max(0, (y0 - y) * sy), min(im.width, (x1 - x) * sx), min(im.height, (y1 - y) * sy))
    part = im.resize((x1 - x0, y1 - y0), Image.BILINEAR, box=box)
    canvas.paste(part, (x0, y0), part if part.mode == "RGBA" else None)

def crop(im, w, h):
    k = max(w / im.width, h / im.height); im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def number(v, p):
    """The value counting up, with the decimals the script gives it: number(4.5, 1) == '4.5'."""
    dec = len(str(v).split(".")[1]) if isinstance(v, float) and v != int(v) else 0
    return f"{v * p:,.{dec}f}"

def fit(text, make, sizes, width):
    """The largest of the sizes at which text fits the width."""
    return next((make(z) for z in sizes if make(z).getlength(text) <= width), make(sizes[-1]))

class Scene:
    def __init__(s, script, d):
        s.kind, s.g, s.rows, s.clock = script["series"], script["graphic"], steps(script), 0.0
        ims = [Image.open(p).convert("RGB") for p, _ in jobs(script, d)]
        n = len(pictures(script)); s.pics = []
        for im, it in zip(ims, pictures(script)):
            c = cutout(im)
            if c is None: sys.exit(f"{d}: could not cut out \"{it['name']}\"; remake its picture on a plainer background")
            s.pics.append(c.crop(c.getchannel("A").point(lambda a: 255 * (a > 128)).getbbox()))
        if len(ims) > n: s.bg = ImageEnhance.Brightness(crop(ims[n], W + 120, H)).enhance(0.75)  # wider than the frame: it drifts slowly
        else:
            s.bg = Image.new("RGB", (W + 120, H), NAVY if s.kind == "head to head" else (5, 7, 14)); q = ImageDraw.Draw(s.bg)
            if s.kind == "head to head":
                for k in range(0, H, 90): q.line((0, k, W + 120, k), fill=(19, 26, 48)); q.line((k, 0, k, H), fill=(19, 26, 48))
        rnd = random.Random(3)
        s.dust = [(rnd.random(), rnd.random(), rnd.uniform(0.6, 1.5), rnd.uniform(10, 46), rnd.random()) for _ in range(90)]
        if s.kind == "size ladder":
            s.size, s.x, x = [], [], 0.0  # real sizes, laid out left to right in one unit
            for im, it in zip(s.pics, s.rows):
                r = im.width / im.height
                w, h = (it["value"], it["value"] / r) if s.g["measure"] == "length" else (it["value"] * r, it["value"])
                if s.size: x += 0.12 * s.size[-1][0] + s.size[-1][0] / 2 + w / 2
                s.size.append((w, h)); s.x.append(x)

    def note(s, d, y):
        if s.g.get("note"): d.text((W / 2, y), s.g["note"], font=mont(30, 600), fill=GREY, anchor="ma", stroke_width=2, stroke_fill=(0, 0, 0))

    def frame(s, prev, step, t, dur):
        """t seconds into a beat that goes from step prev (0 = nothing yet) to step."""
        x = round(60 - 60 * math.cos(s.clock * 0.07)) if s.kind == "size ladder" else 0
        im = s.bg.crop((x, 0, x + W, H)); s.clock += 1 / 30
        {"size ladder": s.ladder, "side by side": s.strips, "head to head": s.panel}[s.kind](im, ImageDraw.Draw(im), prev, step, t, dur)
        return im

    def view(s, step):
        """Camera for a step: (pixels per unit, centre x in units)."""
        if step in ("start", "all"):
            a, b = s.x[0] - s.size[0][0] / 2, s.x[-1] + s.size[-1][0] / 2
            return min(1000 / (b - a), 760 / max(h for _, h in s.size)), (a + b) / 2
        w, h = s.size[step - 1]
        return min(640 / w, 660 / h), s.x[step - 1]

    def ladder(s, im, d, prev, step, t, dur):
        """Reference: planet sizes. One camera move over a space backdrop, thin white capitals above each object, the next one peeking in."""
        (k0, x0), (k1, x1) = s.view(prev or step), s.view(step)
        if not prev: k0 = k1 * 1.12  # the opening wide view drifts back a little
        p = ease(t / (dur if not prev else min(2.2, dur * 0.7))); k = k0 * (k1 / k0) ** p
        q = p if abs(k1 / k0 - 1) < 0.02 else (1 / k - 1 / k0) / (1 / k1 - 1 / k0)  # keeps the zoom and the sideways move together
        cx = x0 + (x1 - x0) * q
        for pic, (w, h), x in zip(s.pics, s.size, s.x):
            place(im, pic, W / 2 + (x - cx) * k - w * k / 2, 780 - h * k / 2 if s.g.get("float") else 1180 - h * k, w * k, h * k)
        s.note(d, 1215)
        if step in ("start", "all"): return
        a = ease((t - min(1.2, dur * 0.35)) / 0.5); h = s.size[step - 1][1] * k1; it = s.rows[step - 1]
        if a <= 0.02: return
        y = max(TOP + 15, (780 - h / 2 if s.g.get("float") else 1180 - h) - 150)
        lab = Image.new("RGBA", (W, 150)); q = ImageDraw.Draw(lab)
        q.text((W / 2, 6), it["name"].upper(), font=mont(50, 400), fill=WHITE, anchor="ma", stroke_width=1, stroke_fill=(0, 0, 0))
        show = it["show"].upper() if ":" not in it["show"] else it["show"].split(":")[0].upper() + ":" + it["show"].split(":", 1)[1]
        q.text((W / 2, 70), show, font=fit(show, lambda z: mont(z, 700), range(52, 29, -2), 980), fill=WHITE, anchor="ma", stroke_width=1, stroke_fill=(0, 0, 0))
        lab.putalpha(lab.getchannel("A").point(lambda v: round(v * a))); im.paste(lab, (0, round(y)), lab)

    def strips(s, im, d, prev, step, t, dur):
        """Reference: a solar storm hits 8 planets. Full-width strips with drifting dust; a hot wave sweeps each one in turn and leaves its result tag."""
        n, top = len(s.rows), TOP + 250; rh = (BOTTOM + 20 - top) / n
        hit = {"start": 0, "all": n}.get(step, step)
        f = fit(s.g["title"], lambda z: mont(z, 800), (56, 50, 44), 1800)
        for i, l in enumerate(wrap(s.g["title"], f, 1000)[:2]): d.text((W / 2, TOP - 5 + i * f.size * 1.16), l, font=f, fill=WHITE, anchor="ma")
        s.note(d, TOP + 132)
        status, c = (s.g.get("payoff", ""), YELLOW) if step == "all" else (s.g.get("event", "") + "  \u2192", ORANGE) if hit else ("", WHITE)
        if status.strip("\u2192 "): d.text((W / 2, TOP + 186), status.upper(), font=fit(status.upper(), lambda z: mont(z, 800), range(42, 25, -2), 1000), fill=c, anchor="ma")
        for i, (r, pic) in enumerate(zip(s.rows, s.pics)):
            y0, y1 = round(top + i * rh), round(top + (i + 1) * rh) - 4
            live = step not in ("start", "all") and i == hit - 1
            front = W * ease(t / min(1.1, dur * 0.45)) if live else W if i < hit else 0  # everything left of the front has been hit
            row = Image.new("RGB", (W, y1 - y0), (9, 13, 24)); q = ImageDraw.Draw(row)
            if front: row.paste((74, 40, 22), (0, 0, round(front), y1 - y0))
            for a, b, speed, size, g in s.dust:
                x = (a * W + s.clock * 150 * speed * (2.2 if i < hit else 1)) % (W + 60) - 30; y = ((b + i * 0.37) % 1) * (y1 - y0)
                v = 0.35 + 0.65 * g
                q.line((x, y, x + size * (1.6 if 0 < front > x else 0.7), y), fill=tuple(round(m * v) for m in ((255, 158, 92) if 0 < front > x else (92, 112, 150))), width=2)
            if live and front < W:
                glow = Image.new("RGB", (70, y1 - y0)); z = ImageDraw.Draw(glow)
                for k in range(70): z.line((k, 0, k, y1 - y0), fill=tuple(round(m * (k / 70) ** 2) for m in (255, 214, 150)))
                x = round(front) - 70; row.paste(ImageChops.add(row.crop((x, 0, x + 70, y1 - y0)), glow), (x, 0))
            h = (y1 - y0) - 14; w = h * pic.width / pic.height
            if w > 300: w, h = 300, 300 * pic.height / pic.width
            place(row, pic, 470 - w / 2, (y1 - y0 - h) / 2, w, h)
            im.paste(row, (0, y0)); d.line((0, y1 + 1, W, y1 + 1), fill=(38, 46, 66), width=2)
            nm = r["name"].upper(); nf = fit(nm, lambda z: mont(z, 800), range(38, 21, -2), 300)
            d.text((26, y0 + 12), nm, font=nf, fill=WHITE, stroke_width=3, stroke_fill=(0, 0, 0))
            if r.get("sub"): d.text((26, y0 + 18 + nf.size * 1.1), r["sub"].upper(), font=fit(r["sub"].upper(), lambda z: mont(z, 700), range(26, 17, -2), 320), fill=YELLOW, stroke_width=2, stroke_fill=(0, 0, 0))
            if i < hit and front > W * 0.8:
                tf = mont(32, 700); ls = wrap(r["show"], tf, 370)[:2 if rh > 112 else 1] if tf.getlength(r["show"]) > 370 and rh > 112 else [r["show"]]
                tf = fit(max(ls, key=tf.getlength), lambda z: mont(z, 700), range(32, 21, -2), 390)
                bw, bh = max(tf.getlength(l) for l in ls) + 32, len(ls) * 40 + 16; x, y = W - 22 - bw, y1 - bh - 10
                d.rounded_rectangle((x, y, x + bw, y + bh), 10, fill=(8, 11, 20), outline=PALE, width=2)
                for m, l in enumerate(ls): d.text((x + 16, y + 8 + m * 40), l, font=tf, fill=WHITE)

    def panel(s, im, d, prev, step, t, dur):
        """Reference: the two-group sleep study. Navy grid, two outlined cards, a full figure in each, results counting up as they are spoken."""
        top, bottom = TOP - 5, BOTTOM + 10; hit = len(s.rows) if step == "all" else step
        tall = all(p.width / p.height < 0.62 for p in s.pics)  # standing figures go down the outer side, anything wider on top
        s.note(d, bottom + 6)
        for side, (key, c, x) in enumerate((("left", TEAL, 26), ("right", CORAL, 548))):
            x1 = x + 506; nm = s.g[key]["name"].upper(); pic = s.pics[side]
            d.rounded_rectangle((x, top, x1, bottom), 26, fill=(13, 19, 38), outline=PALE, width=4)
            d.ellipse((x1 - 42, top + 24, x1 - 24, top + 42), fill=c)
            d.text((x + 26, top + 18), nm, font=fit(nm, din, range(84, 41, -2), 400), fill=WHITE)
            d.rounded_rectangle((x + 26, top + 116, x1 - 26, top + 125), 4, fill=c)
            if tall:
                h = bottom - top - 175; w = min(190, h * pic.width / pic.height); h = w * pic.height / pic.width
                place(im, pic, x + 22 if side == 0 else x1 - 22 - w, top + 150 + (bottom - top - 175 - h) / 2, w, h)
                cx, y, rh = (x + 350 if side == 0 else x1 - 350), top + 150, (bottom - top - 165) / len(s.rows)
            else:
                h, w = 270, 270 * pic.width / pic.height
                if w > 440: w, h = 440, 440 * pic.height / pic.width
                place(im, pic, (x + x1) / 2 - w / 2, top + 145 + (270 - h) / 2, w, h)
                cx, y, rh = (x + x1) / 2, top + 430, (bottom - top - 440) / len(s.rows)
            for i, r in enumerate(s.rows[:hit]):
                live = step != "all" and i == hit - 1; p = ease(t / min(1.6, dur * 0.6)) if live else 1.0
                yy = y + i * rh; v = r[key]; kind = r.get("as", "number")
                txt = number(v, p) + (r["unit"] if r.get("unit") == "%" else "")
                d.text((cx, yy + 4), r["label"].upper(), font=fit(r["label"].upper(), din, range(38, 23, -2), 290), fill=GREY, anchor="ma")
                if kind == "ring":
                    rr = min(rh - 70, 190) / 2; cy = yy + 52 + rr
                    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(44, 54, 84), width=14)
                    d.arc((cx - rr, cy - rr, cx + rr, cy + rr), -90, -90 + 360 * min(v, 100) / 100 * p, fill=c, width=14)
                    d.text((cx, cy + 5), txt, font=fit(txt, din, range(84, 35, -2), rr * 1.5), fill=WHITE, anchor="mm")
                elif kind == "dots":
                    per = min(7, v); per = max(per, 1)
                    for m in range(round(v * p)):
                        bx = cx - per * 19 + (m % per) * 38; by = yy + 62 + m // per * 40
                        d.rounded_rectangle((bx + 4, by, bx + 34, by + 30), 6, fill=c)
                else:
                    unit = r.get("unit", "") if r.get("unit") != "%" else ""
                    d.text((cx, yy + 42), txt, font=fit(txt, din, range(104, 47, -2), 290), fill=WHITE, anchor="ma")
                    if unit: d.text((cx, yy + 148), unit.upper(), font=din(34), fill=GREY, anchor="ma")
                if r.get("tag") and side == 1 and p == 1:
                    tf = din(46); tw = tf.getlength(r["tag"]) + 28
                    d.rounded_rectangle((x1 - 14 - tw, yy + 2, x1 - 14, yy + 60), 10, fill=CORAL); d.text((x1 - 14 - tw / 2, yy + 31), r["tag"], font=tf, fill=NAVY, anchor="mm")

class Shot:
    """One beat of a scene, with the same frame()/close() as reel.Still and reel.Clip."""
    def __init__(s, scene, prev, step, dur): s.a, s.dur = (scene, prev, step), dur
    def frame(s, p): return s.a[0].frame(s.a[1], s.a[2], p * s.dur, s.dur)
    def close(s): pass

_s = {"series": "size ladder", "graphic": {"measure": "length", "items": [{"name": n, "value": v} for n, v in (("a", 1), ("b", 2), ("c", 3))]},
      "beats": [{"media": "graphic", "step": k} for k in ("start", 1, 2, 3, "all")]}
assert check(_s) is None and check({**_s, "beats": _s["beats"][:3]}) and check({**_s, "series": "the unexplained"})
assert check({**_s, "graphic": {"measure": "length", "items": _s["graphic"]["items"][::-1]}}) and number(4.5, 1) == "4.5" and number(1200, 1) == "1,200"
