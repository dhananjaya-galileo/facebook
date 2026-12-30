# Render a 1080x1920 reel in the look of the user's reference reels: one visual per beat (a still with a slow push, or a Flow clip slowed to fit)
# with hard cuts, our small see-through logo top right, cream subtitles a phrase at a time with the spoken word in green, pointer labels, the voice, and the 3 s ending (scripts/outro.py).
# Frames are drawn with Pillow and piped into ffmpeg (this ffmpeg has no libass, so no subtitle filter).
import subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from common import FONT
import brand, outro

W, H, FPS = 1080, 1920, 30
CREAM, GREEN = (255, 246, 222), (84, 236, 122)

ROUND = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"

def phrases(words, size=7):
    """Group words into subtitles like the reference reels: a phrase at a time, up to 7 words, breaking at punctuation; no lonely last word."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        stop = w["word"][-1] in ".?!"
        if stop or len(cur) == size or (len(cur) >= 3 and w["word"][-1] in ",;:"):
            if stop and len(cur) < 3 and out and words[out[-1][-1]]["word"][-1] not in ".?!":  # share with the phrase before
                both = out.pop() + cur; half = len(both) // 2 + 1; out += [both[:half], both[half:]]
            else: out.append(cur)
            cur = []
    return out + [cur] if cur else out

def wrap(text, font, width):
    lines = [""]
    for w in text.split():
        if font.getlength((lines[-1] + " " + w).strip()) > width: lines.append("")
        lines[-1] = (lines[-1] + " " + w).strip()
    return lines

def prep(path):
    img = Image.open(path).convert("RGB")
    s = max(W / img.width, H / img.height) * 1.15  # headroom for the zoom
    return img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)

def view(img, p, k):
    """The part of the picture on screen: (x, y, width, height)."""
    z = 1.15 - 0.12 * p if k % 2 else 1.03 + 0.12 * p  # alternate push-in / pull-out
    cw, ch = img.width / 1.15 * (1.15 / z), img.height / 1.15 * (1.15 / z)
    cw, ch = min(cw, img.width), min(ch, img.height)
    return (img.width - cw) / 2, (img.height - ch) / 2, cw, ch

def frame_of(img, p, k):
    x, y, w, h = view(img, p, k)
    return img.resize((W, H), Image.BILINEAR, box=(x, y, x + w, y + h))

class Still:
    def __init__(s, path, k, dur): s.img, s.k = prep(path), k
    def frame(s, p): return frame_of(s.img, p, s.k)
    def spot(s, u, v, p):  # where a point of the picture (0-1, 0-1) is on screen while it zooms
        x, y, w, h = view(s.img, p, s.k)
        return (u * s.img.width - x) / w * W, (v * s.img.height - y) / h * H
    def close(s): pass

class Clip:
    """Streams a video clip, cropped to 9:16 and slowed down (never sped up, unless it runs through several beats and must reach its end) to last the whole time; holds the last frame if short."""
    def __init__(s, path, k, dur, fit=False):
        cd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                  capture_output=True, text=True, check=True).stdout)
        vf = f"setpts={dur / cd if fit else max(1, dur / cd):.4f}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
        s.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE)
        s.last = None
    def frame(s, p):
        b = s.proc.stdout.read(W * H * 3)
        if len(b) == W * H * 3: s.last = Image.frombytes("RGB", (W, H), b)
        if s.last is None: raise SystemExit("could not decode video clip")
        return s.last.copy()
    def spot(s, u, v, p): return u * W, v * H
    def close(s): s.proc.kill()

def badge():
    """Top right, drawn once: the small see-through IV logo, with white letters and a soft shadow so it shows on any picture."""
    z, n = brand.Z, 170; im = Image.new("RGBA", (n * z, n * z), (255, 255, 255, 0))
    for only in ("I", brand.NAVY, brand.TEAL, brand.CORAL):
        m = Image.new("RGB", im.size, "white"); brand.logo(ImageDraw.Draw(m), n, 72, only)
        im.paste(brand.WHITE if only in ("I", brand.NAVY) else only, (0, 0), m.convert("L").point(lambda v: 0 if v > 250 else 255))
    im = im.resize((n, n), Image.LANCZOS); out = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    out.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda a: round(a * 0.6))); out.alpha_composite(im)
    out.putalpha(out.getchannel("A").point(lambda a: round(a * 0.7))); return out

LABEL = (255, 224, 120)

def draw_label(fr, text, x, y, t):
    """Pointer label from the reference reels: pale yellow capitals typed letter by letter, a dashed line, and a small target ring on the spot (x, y); t = seconds since it started."""
    d, size = ImageDraw.Draw(fr), 104
    while ImageFont.truetype(FONT, size).getlength(text) > W - 160: size -= 4
    f = ImageFont.truetype(FONT, size); tw = f.getlength(text)
    above = y > 715
    ty = max(300, y - 330) if above else min(1130, y + 230)  # between the page name and the captions
    tx = min(max(x - tw / 2, 80), W - 80 - tw)
    a, b = (min(max(x, tx + 30), tx + tw - 30), ty + size + 6 if above else ty - 14), (x, y - 30 if above else y + 30)
    n = round(min(1, t / 0.35) * 14)  # the line grows from the spot to the word
    for i in range(n):
        p, q = [tuple(b[j] + (a[j] - b[j]) * z for j in (0, 1)) for z in (i / 14, (i + 0.55) / 14)]
        d.line((p, q), fill=(0, 0, 0), width=9); d.line((p, q), fill=LABEL, width=5)
    for r, c, w in ((27, (0, 0, 0), 9), (25, LABEL, 5)): d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w)
    d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=LABEL)
    d.text((tx, ty), text[:max(0, int((t - 0.25) / 0.04))], font=f, fill=LABEL, stroke_width=6, stroke_fill=(0, 0, 0))

def render(media, starts, words, audio, out, labels=()):
    """media[k] (.png still, .mp4 clip, or a function(seconds) making a graphics.Shot) is shown from starts[k] (seconds), the same .mp4 in a row runs on without a cut; words = [{word, start, end}] from eleven_tts.py; labels[k] = None or (seconds, text, (x, y) on the picture, 0-1)."""
    end = words[-1]["end"] + 0.9
    bounds = starts[1:] + [end]
    font, mark = ImageFont.truetype(ROUND, 64), badge()
    groups = phrases(words)
    shade = Image.new("L", (1, H))
    for y in range(H): shade.putpixel((0, y), round(80 * max(0, (y / H - 0.55) / 0.45)))  # darken lower part for captions
    shade = shade.resize((W, H))
    black = Image.new("RGB", (W, H))
    n_main = int(end * FPS)
    total = (n_main + int(outro.DUR * FPS)) / FPS
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", audio, "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-16:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,apad",  # the voice only, always equally loud
                           "-c:a", "aac", "-b:a", "192k",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
                           "-t", f"{total:.3f}", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    src, cur, last = None, -1, None
    for f in range(n_main):
        t = f / FPS
        k = max([i for i, s in enumerate(starts) if s <= t] or [0])
        if k != cur and src and media[k] == media[cur]: cur = k  # the same clip runs on
        elif k != cur:
            if src: src.close()
            cur, n = k, next((i for i in range(k, len(media)) if media[i] != media[k]), len(media)) - 1  # n = the last beat this clip runs through
            dur = bounds[n] - starts[k]
            if callable(media[k]): src = media[k](dur)
            elif media[k].endswith(".mp4"): src = Clip(media[k], k, dur, n > k)
            else: src = Still(media[k], k, dur)
        p = (t - starts[k]) / max(0.1, bounds[k] - starts[k])
        last = src.frame(min(1, p)); fr = last.copy()
        fr.paste(black, (0, 0), shade)
        d = ImageDraw.Draw(fr)
        fr.paste(mark, (W - 190, 130), mark)
        if labels and labels[k] and t >= labels[k][0]: draw_label(fr, labels[k][1], *src.spot(*labels[k][2], min(1, p)), t - labels[k][0])
        g = next((g for g in reversed(groups) if words[g[0]]["start"] - 0.05 <= t), None)  # the newest phrase; it stays until the next one
        if g and t > words[g[-1]]["end"] + 0.6: g = None
        if g:
            text = " ".join(words[i]["word"] for i in g); lines = wrap(text, font, 860)
            if len(lines) == 2: lines = next(l for l in (wrap(text, font, w) for w in range(420, 880, 20)) if len(l) == 2)  # two lines of about the same length
            said, n = sum(words[i]["start"] - 0.05 <= t for i in g) - 1, 0  # the word being spoken
            for i, l in enumerate(lines):
                x = (W - font.getlength(l)) / 2
                for w in l.split():
                    d.text((x, 1390 + (i - (len(lines) - 1) / 2) * 80), w, font=font, fill=GREEN if n == said else CREAM, stroke_width=6, stroke_fill=(20, 16, 14), anchor="lm"); x += font.getlength(w + " "); n += 1
        ff.stdin.write(fr.tobytes())
    src.close()
    for fr in outro.frames(last): ff.stdin.write(fr.tobytes())  # the standard ending
    ff.stdin.close()
    failed = ff.wait()
    if failed: raise SystemExit("ffmpeg failed")

_p = lambda s: [len(g) for g in phrases([{"word": w} for w in s.split()])]
assert _p("One two three, four five. Six") == [3, 2, 1] and _p("a b c d e f g h.") == [5, 3]
