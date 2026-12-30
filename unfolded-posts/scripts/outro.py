# The standard reel ending (3 s): the last shot blurs and darkens, "THE UNFOLDED" unfolds from a tight cluster of letters
# into the full spaced wordmark, gold rules draw outward, and the page tagline fades in. A sound logo plays with it:
# a soft rising whoosh while the letters unfold, then a low hit and a bright chime as they land (assets/outro.wav,
# synthesised here, so it is ours: no licensing questions).
#   python3 scripts/outro.py     (re)writes assets/outro.wav
import math, os, wave
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from common import ROOT, FONT, GOLD, WHITE

W, H, FPS = 1080, 1920, 30
DUR, LAND = 1.2, 0.70  # outro length (3.0 normally; 1.2 for the trial to 3 Jan 2027, see TRIAL_2026-12-17.md); the moment the letters settle (the chime hits here)
SOUND = os.path.join(ROOT, "assets", "outro.wav")
TAGLINE = "DISCOVER SOMETHING EXTRAORDINARY"
MONT = os.path.join(ROOT, "assets", "fonts", "Montserrat.ttf")

def ease(x): return 1 - (1 - min(max(x, 0), 1)) ** 3  # ease-out cubic

def save_wav(st, path, sr=44100):
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype("<i2").tobytes())

def make_sound(sr=44100):
    t = np.arange(int(DUR * sr)) / sr
    rng = np.random.default_rng(7)  # fixed seed: the same sound every time
    # whoosh: noise through a lowpass whose cutoff rises toward LAND, swelling in, then gone
    noise, out, y = rng.standard_normal(len(t)), np.zeros(len(t)), 0.0
    for i in range(int((LAND + 0.25) * sr)):
        fc = 300 + 5000 * min(t[i] / LAND, 1) ** 2
        a = 1 - math.exp(-2 * math.pi * fc / sr)
        y += a * (noise[i] - y); out[i] = y
    whoosh = out * np.clip(t / LAND, 0, 1) ** 2.2 * np.exp(-np.clip(t - LAND, 0, None) * 18) * 0.55
    # the hit: a short low thump plus a three-note chime (E5, B5, E6) with gentle shimmer, from LAND on
    u = np.clip(t - LAND, 0, None); on = (t >= LAND).astype(float)
    thump = np.sin(2 * math.pi * (70 - 25 * np.clip(u / 0.25, 0, 1)) * u) * np.exp(-u * 9) * 0.6 * on
    chime = sum(g * np.sin(2 * math.pi * f * u + 0.3 * np.sin(2 * math.pi * 5 * u)) * np.exp(-u * d)
                for f, g, d in ((659.25, 0.30, 2.2), (987.77, 0.22, 2.6), (1318.51, 0.14, 3.2), (1975.5, 0.05, 4.0))) * on
    dry = whoosh + thump + chime
    # a little room: a few soft echoes, wider on the right channel
    left, right = dry.copy(), dry.copy()
    for ms, g in ((47, 0.28), (89, 0.2), (131, 0.13), (211, 0.08)):
        n = int(sr * ms / 1000)
        left[n:] += g * dry[:-n]; right[int(n * 1.13):] += g * dry[:-int(n * 1.13)]
    st = np.stack([left, right], 1)
    st *= np.clip((DUR - t) / 0.4, 0, 1)[:, None]  # fade the tail
    st *= 0.5 / np.abs(st).max()  # peak at about -6 dBFS, under the voice
    save_wav(st, SOUND, sr)

def frames(last):
    """Yield DUR*FPS outro frames, starting from the reel's last picture."""
    base = last.convert("RGB")
    blurred = ImageEnhance.Brightness(base.filter(ImageFilter.GaussianBlur(28))).enhance(0.35)
    word = ImageFont.truetype(FONT, 120)
    small = ImageFont.truetype(MONT, 30); small.set_variation_by_axes([700])
    letters = list("THE UNFOLDED")
    widths = [word.getlength(c) for c in letters]
    cy = H // 2 - 90
    end_gap = (860 - sum(widths)) / (len(letters) - 1)
    start_gap = -0.30 * word.size
    for f in range(int(DUR * FPS)):
        t = f / FPS
        img = Image.blend(base, blurred, ease(t / 0.45))
        d = ImageDraw.Draw(img, "RGBA")
        # letter spacing grows from overlapping to wide: the word "unfolds" to a fixed width of 860 px
        p = ease((t - 0.08) / (LAND - 0.08))
        gap = start_gap + (end_gap - start_gap) * p
        total = sum(widths) + gap * (len(letters) - 1)
        alpha = round(255 * ease((t - 0.05) / 0.3))
        x = (W - total) / 2
        for c, w in zip(letters, widths):
            d.text((x, cy), c, font=word, fill=WHITE + (alpha,)); x += w + gap
        # gold rules draw outward from the word once it has landed
        r = ease((t - LAND + 0.05) / 0.5)
        if r > 0:
            ly = cy + 172
            d.line((W / 2 - r * total / 2, ly, W / 2 + r * total / 2, ly), fill=GOLD + (255,), width=4)
        # the tagline fades in under the rule
        a2 = ease((t - 1.05) / 0.5)
        if a2 > 0:
            gap2 = 7
            tw = sum(small.getlength(c) for c in TAGLINE) + gap2 * (len(TAGLINE) - 1)
            x = (W - tw) / 2
            for c in TAGLINE:
                d.text((x, cy + 205), c, font=small, fill=GOLD + (round(255 * a2),)); x += small.getlength(c) + gap2
        yield img

if __name__ == "__main__":
    make_sound(); print("saved", SOUND)
