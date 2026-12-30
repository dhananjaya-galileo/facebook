# Render a 1080x1920 reel: one visual per beat (a still with a slow zoom, or a Flow video clip slowed to fit) with a crossfade, "THE UNFOLDED" brand at the top (plus assets/logo.png if present),
# word-timed captions (3 words at a time, the spoken word in gold), the voice track, and the standard 3 s ending (scripts/outro.py). Frames are drawn with Pillow
# and piped into ffmpeg (this ffmpeg has no libass, so no subtitle filter).
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
from common import FONT, GOLD, WHITE, ROOT
import outro, sound

W, H, FPS, FADE = 1080, 1920, 30, 0.35

def chunks(words, size=3):
    """Group words into caption chunks; break early after sentence punctuation."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if len(cur) == size or w["word"][-1] in ".?!,;:": out.append(cur); cur = []
    return out + [cur] if cur else out

def wrap(text, font, width):
    lines = [""]
    for w in text.split():
        if font.getlength((lines[-1] + " " + w).strip()) > width: lines.append("")
        lines[-1] = (lines[-1] + " " + w).strip()
    return lines

def fit(text, size=104):
    """The caption font, smaller only when long words (QUETZALCOATLUS) would run off the screen."""
    w = ImageFont.truetype(FONT, size).getlength(text)
    return ImageFont.truetype(FONT, min(size, int(size * (W - 80) / w)))

def prep(path):
    img = Image.open(path).convert("RGB")
    s = max(W / img.width, H / img.height) * 1.15  # headroom for the zoom
    return img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)

def frame_of(img, p, k):
    z = 1.15 - 0.12 * p if k % 2 else 1.03 + 0.12 * p  # alternate push-in / pull-out
    cw, ch = img.width / 1.15 * (1.15 / z), img.height / 1.15 * (1.15 / z)
    cw, ch = min(cw, img.width), min(ch, img.height)
    x, y = (img.width - cw) / 2, (img.height - ch) / 2
    return img.resize((W, H), Image.BILINEAR, box=(x, y, x + cw, y + ch))

class Still:
    def __init__(s, path, k, dur): s.img, s.k = prep(path), k
    def frame(s, p): return frame_of(s.img, p, s.k)
    def close(s): pass

class Clip:
    """Streams a video clip, cropped to 9:16 and slowed down (never sped up) to last the whole beat; holds the last frame if short."""
    def __init__(s, path, k, dur):
        cd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                  capture_output=True, text=True, check=True).stdout)
        vf = f"setpts={max(1, dur / cd):.4f}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
        s.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE)
        s.last = None
    def frame(s, p):
        b = s.proc.stdout.read(W * H * 3)
        if len(b) == W * H * 3: s.last = Image.frombytes("RGB", (W, H), b)
        if s.last is None: raise SystemExit("could not decode video clip")
        return s.last.copy()
    def close(s): s.proc.kill()

def brand_layer():
    """Top brand, drawn once: optional page logo (assets/logo.png) above the same "— THE UNFOLDED —" wordmark as the cards."""
    layer = Image.new("RGBA", (W, 330), (0, 0, 0, 0))
    d, y = ImageDraw.Draw(layer), 150
    logo = os.path.join(ROOT, "assets", "logo.png")
    if os.path.exists(logo):
        im = Image.open(logo).convert("RGBA"); im.thumbnail((150, 150))
        layer.paste(im, ((W - im.width) // 2, 90), im); y = 90 + im.height + 24
    f = ImageFont.truetype(FONT, 46)
    label = "T H E   U N F O L D E D"
    lw = d.textlength(label, font=f)
    d.text(((W - lw) / 2, y), label, font=f, fill=WHITE, stroke_width=3, stroke_fill=(0, 0, 0))
    for x0, x1 in ((W / 2 - lw / 2 - 110, W / 2 - lw / 2 - 26), (W / 2 + lw / 2 + 26, W / 2 + lw / 2 + 110)):
        d.line((x0, y + 21, x1, y + 21), fill=GOLD, width=3)
    return layer

def render(media, starts, words, audio, out, sfx=(), music=None):
    """media[k] (.png still, .mp4 clip, or a function(seconds) making a graphics.Shot) is shown from starts[k] (seconds); words = [{word, start, end}] from eleven_tts.py; sfx = [(seconds, effect)] from sound.py; music = background track (space reels)."""
    end = words[-1]["end"] + 0.9
    bounds = starts[1:] + [end]
    brand = brand_layer()
    groups = chunks(words)
    shade = Image.new("L", (1, H))
    for y in range(H): shade.putpixel((0, y), round(150 * max(0, (y / H - 0.55) / 0.45)))  # darken lower part for captions
    shade = shade.resize((W, H))
    black = Image.new("RGB", (W, H))
    if not os.path.exists(outro.SOUND): outro.make_sound()
    n_main = int(end * FPS)
    total = (n_main + int(outro.DUR * FPS)) / FPS
    fx = out + ".fx.wav"
    under = sound.mix(sfx, n_main / FPS)
    if music: under = np.clip(under + sound.music(sound.load(music), sound.load(audio), n_main / FPS), -1, 1)
    outro.save_wav(under, fx)
    delay = round(n_main / FPS * 1000)  # the sound logo starts with the outro
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", audio, "-i", outro.SOUND, "-i", fx,
                           "-filter_complex", f"[1:a]aformat=channel_layouts=stereo,apad[v];[2:a]adelay={delay}:all=1[o];"
                                              f"[v][o][3:a]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95:level=0[a]",
                           "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
                           "-t", f"{total:.3f}", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    src, cur, prev_last, last = None, -1, None, None
    for f in range(n_main):
        t = f / FPS
        k = max([i for i, s in enumerate(starts) if s <= t] or [0])
        if k != cur:
            if src: src.close()
            drawn = callable(media[k])
            prev_last = None if drawn and k and callable(media[k - 1]) else last  # steps of one drawn scene already follow on
            cur, dur = k, bounds[k] - starts[k]
            src = media[k](dur) if drawn else (Clip if media[k].endswith(".mp4") else Still)(media[k], k, dur)
        p = (t - starts[k]) / max(0.1, bounds[k] - starts[k])
        fr = last = src.frame(min(1, p))
        if prev_last is not None and t - starts[k] < FADE:  # crossfade from the previous beat's last frame
            fr = Image.blend(prev_last, fr, (t - starts[k]) / FADE)
        else: fr = fr.copy()
        fr.paste(black, (0, 0), shade)
        d = ImageDraw.Draw(fr)
        fr.paste(brand, (0, 0), brand)
        g = next((g for g in groups if words[g[0]]["start"] - 0.05 <= t <= words[g[-1]]["end"] + 0.25), None)
        if g:
            toks = [words[i]["word"].upper() for i in g]
            font = fit(" ".join(toks))
            space = d.textlength(" ", font=font)
            x = (W - d.textlength(" ".join(toks), font=font)) / 2
            for i, tok in zip(g, toks):
                on = words[i]["start"] - 0.05 <= t
                hot = on and i == max(j for j in g if words[j]["start"] - 0.05 <= t)
                d.text((x, 1300), tok, font=font, fill=GOLD if hot else WHITE, stroke_width=7, stroke_fill=(0, 0, 0))
                x += d.textlength(tok, font=font) + space
        ff.stdin.write(fr.tobytes())
    src.close()
    for fr in outro.frames(last): ff.stdin.write(fr.tobytes())  # the standard ending: wordmark unfolds + sound logo
    ff.stdin.close()
    failed = ff.wait()
    os.remove(fx)
    if failed: raise SystemExit("ffmpeg failed")

assert chunks([{"word": w} for w in "One two three four. Five".split()]) == [[0, 1, 2], [3], [4]]
assert fit("ONE TWO THREE").size == 104 and fit("QUETZALCOATLUS PROBABLY LEAPT").getlength("QUETZALCOATLUS PROBABLY LEAPT") <= W - 80
