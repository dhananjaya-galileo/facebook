# Small sound effects for reels, synthesised here (no licences), each one timed to a spoken word.
# In script.json a beat may have "sfx": "explosion@explodes" (plays on that word) or "sfx": "whoosh" (plays as the beat starts).
import re, subprocess
import numpy as np

SR = 44100
def T(sec): return np.arange(int(sec * SR)) / SR
def band(t, centre, width, seed=1):  # noise around one pitch
    f = np.fft.rfftfreq(len(t), 1 / SR); f[0] = 1
    x = np.fft.irfft(np.fft.rfft(np.random.default_rng(seed).standard_normal(len(t))) * np.exp(-(np.log(f / centre) / width) ** 2), len(t))
    return x / x.std()
def at(x, *hits):  # hits = (seconds, volume, sound)
    for s, g, y in hits: i = int(s * SR); n = min(len(y), len(x) - i); x[i:i + n] += g * y[:n]
    return x
def drip(lo, hi, d=0.16):  # a water drop: a short tone that bends upward
    t = T(d); f = lo + (hi - lo) * (t / d) ** 1.5
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) * np.clip(t / 0.004, 0, 1)
def thump(d=1.0, f=45, decay=5):
    t = T(d); ph = 2 * np.pi * (f * t + 60 * (1 - np.exp(-14 * t)) / 14)
    return (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * np.exp(-decay * t)
def bell(f, d=1.2): t = T(d); return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-6 * t)) * np.exp(-4.5 * t)
def burst(d, *layers):  # layers = (pitch, volume, decay): high layers die first, like a real blast
    t = T(d); return sum(g * band(t, f, 0.8, i + 1) * np.exp(-k * t) for i, (f, g, k) in enumerate(layers)) * np.clip(t / 0.006, 0, 1)
def swell(d, f, peak): t = T(d); return band(t, f, 0.6) * np.where(t < peak, (t / peak) ** 2, np.clip((d - t) / (d - peak), 0, 1) ** 2)

rng = np.random.default_rng(4)
SFX = {
    "drop": lambda: at(np.zeros(int(0.7 * SR)), (0, 1, drip(520, 1300)), (0.17, 0.3, drip(700, 1600)), (0.34, 0.1, drip(700, 1600))),
    "bubbles": lambda: at(np.zeros(int(1.2 * SR)), *((s, g, drip(f, f * 2, 0.11)) for s, g, f in zip(np.sort(rng.uniform(0, 1, 11)), rng.uniform(0.4, 1, 11), rng.uniform(260, 800, 11)))),
    "explosion": lambda: at(burst(2.2, (3000, 0.5, 9), (700, 0.8, 4.5), (140, 1.2, 2)), (0, 2.5, thump(1.5, 42, 3))),
    "thunder": lambda: at(burst(2.8, (2500, 0.7, 14), (350, 0.5, 2.5), (110, 1.1, 1.3)), (0.5, 0.7, burst(2, (120, 1, 1.8)))),
    "impact": lambda: thump(),
    "whoosh": lambda: swell(0.7, 900, 0.35),
    "wave": lambda: swell(2.2, 700, 0.9),
    "wind": lambda: swell(2.0, 400, 1.0),
    "zap": lambda: band(T(0.45), 3200, 0.5) * np.sign(np.sin(2 * np.pi * 60 * T(0.45))).clip(0) * np.exp(-6 * T(0.45)),
    "sparkle": lambda: at(np.zeros(int(1.6 * SR)), *((i * 0.07, 0.8, bell(f)) for i, f in enumerate((1568, 2093, 2637, 3136)))),
    "ping": lambda: at(np.zeros(int(1.9 * SR)), (0, 1, bell(880)), (0.35, 0.35, bell(880)), (0.7, 0.12, bell(880))),
    "heartbeat": lambda: at(np.zeros(int(1.7 * SR)), *((s, g, thump(0.3, 50, 16)) for s, g in ((0, 1), (0.28, 0.7), (0.9, 1), (1.18, 0.7)))),
    "tick": lambda: at(np.zeros(int(1.6 * SR)), *((s, 1, band(T(0.04), 2600, 0.25) * np.exp(-150 * T(0.04))) for s in (0, 0.5, 1.0))),
}

def event(beat, words):
    """(seconds, effect) for a beat's "sfx", or None. words = the beat's own timed words."""
    if not beat.get("sfx"): return None
    name, _, word = beat["sfx"].partition("@")
    clean = lambda w: re.sub(r"[^\w]", "", w.lower())
    hit = [w["start"] for w in words if clean(w["word"]) == clean(word)] if word else [words[0]["start"]]
    if name not in SFX or not hit: raise SystemExit(f"bad sfx \"{beat['sfx']}\": use one of {', '.join(SFX)}, and a word spoken in that beat")
    return hit[0], name

def mix(events, end):
    out = np.zeros(int(end * SR))
    for s, name in events:
        x = SFX[name](); at(out, (s, 0.22 / abs(x).max(), x * np.clip((len(x) - np.arange(len(x))) / 2000, 0, 1)))  # small: well under the voice
    return np.stack([out, out], 1)

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2)

MUSIC_DB = -10  # how far the background music sits under the voice

def music(track, voice, end):
    """Background music for a space reel: skips a near-silent intro, sits MUSIC_DB under the voice, and fades out before the sound logo."""
    sec = np.sqrt((track[:len(track) // SR * SR].reshape(-1, SR * 2) ** 2).mean(1))
    x = track[int(np.argmax(sec > sec.mean() / 2)) * SR:]
    n = int(end * SR); x = np.tile(x, (n // len(x) + 1, 1))[:n]
    x = x * np.sqrt((voice ** 2).mean() / (x ** 2).mean()) * 10 ** (MUSIC_DB / 20)
    t = np.arange(n) / SR
    return x * np.clip(np.minimum(t / 0.3, (end - t) / 1.5), 0, 1)[:, None]

_m = music(np.concatenate([np.zeros((3 * SR, 2)), np.ones((5 * SR, 2))]), np.ones((SR, 2)), 12)
assert len(_m) == 12 * SR and abs(_m[SR, 0] - 10 ** (MUSIC_DB / 20)) < 0.01 and abs(_m[-1]).max() < 0.01  # intro skipped, level right, faded out
assert event({"sfx": "drop@Water"}, [{"word": "a", "start": 0}, {"word": "water,", "start": 1.5}]) == (1.5, "drop") and event({}, []) is None
