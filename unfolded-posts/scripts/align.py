# Word timings for a voice made outside the API (e.g. on the ElevenLabs website), so the reel captions follow the audio.
# Finds the pauses with ffmpeg, pins each sentence/comma break to the nearest pause, and spreads the words inside each part
# by length over the time actually spoken. Good to a fraction of a second, which is what 3-word captions need.
# Usage: python3 scripts/align.py <voice.mp3> <script.json> <out.words.json>
import json, re, subprocess, sys

def silences(mp3, db=-35, dur=0.12):
    err = subprocess.run(["ffmpeg", "-v", "info", "-i", mp3, "-af", f"silencedetect=noise={db}dB:d={dur}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3],
                                  capture_output=True, text=True).stdout)
    return list(zip(starts, ends + [length] * (len(starts) - len(ends)))), length

def syllables(w):
    """Rough spoken length of a word: vowel groups, plus a beat for the pause after punctuation."""
    core = re.sub(r"[^a-z]", "", w.lower())
    n = max(1, len(re.findall(r"[aeiouy]+", core)) - (core.endswith("e") and not core.endswith("le") and len(core) > 3))
    return n + 0.35 + (0.6 if re.search(r"[.,;:!?]$", w) else 0)

def spread(words, t0, t1, gaps):
    """Place words over [t0, t1] by length, skipping the pauses inside it."""
    gaps = [(max(a, t0), min(b, t1)) for a, b in gaps if b > t0 and a < t1]
    speech, t = [], t0
    for a, b in gaps:
        if a > t: speech.append((t, a))
        t = max(t, b)
    if t < t1: speech.append((t, t1))
    total = sum(b - a for a, b in speech) or 1e-6
    def at(x):  # x = seconds of speech since t0 -> clock time
        for a, b in speech:
            if x <= b - a: return a + x
            x -= b - a
        return t1
    weights = [syllables(w) for w in words]
    out, acc = [], 0
    for w, k in zip(words, weights):
        s, acc = acc, acc + k
        out.append({"word": w, "start": round(at(total * s / sum(weights)), 3), "end": round(at(total * acc / sum(weights)) - 0.02, 3)})
    return out

def pin_breaks(words, breaks, inner, wi, t, b_end, t_end, window):
    """Walk the breaks in order; re-predict from the last pinned pause each time, pin each break to a nearby pause."""
    anchors, used = [], -1
    for c in (c for c in breaks if wi < c < b_end):
        guess = spread(words[wi:b_end], t, t_end, inner)
        ct = guess[c - wi]["start"]
        cands = [(abs((s + e) / 2 - ct), j) for j, (s, e) in enumerate(inner)
                 if j > used and s > t and e < t_end and abs((s + e) / 2 - ct) < window]
        if cands:
            _, j = min(cands); used = j; anchors.append((c, inner[j])); wi, t = c, inner[j][1]
    return anchors

def align(mp3, words):
    sil, length = silences(mp3)
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0  # leading silence
    tail = sil[-1][0] if sil and sil[-1][1] >= length - 0.05 else length  # trailing silence
    inner = [(a, b) for a, b in sil if a > lead + 0.05 and b < tail - 0.05]
    ends = [i + 1 for i, w in enumerate(words[:-1]) if re.search(r"[.!?]$", w)]
    commas = [i + 1 for i, w in enumerate(words[:-1]) if re.search(r"[,;:]$", w)]
    # A: every break in order, each pinned near where it is predicted
    a = pin_breaks(words, sorted(ends + commas), inner, 0, lead, len(words), tail, 1.5)
    # B: sentence ends take the longest pauses (TTS pauses ~1 s at a full stop, ~0.3 s at a comma), then commas inside each sentence
    longest = sorted(sorted(inner, key=lambda g: g[0] - g[1])[:len(ends)])
    b = list(zip(ends, longest)) if len(longest) == len(ends) else []
    for (wi, t), b_end, t_end in zip([(0, lead)] + [(x, g[1]) for x, g in b], [x for x, _ in b] + [len(words)], [g[0] for _, g in b] + [tail]):
        b += pin_breaks(words, commas, inner, wi, t, b_end, t_end, 1.0)
    anchors = sorted(b if len(b) >= len(a) else a)  # keep the method that pins more breaks to real pauses
    out, wi, t = [], 0, lead
    for x, (s, e) in anchors + [(len(words), (tail, tail))]:
        out += spread(words[wi:x], t, s, inner); wi, t = x, e
    return out, len(anchors), len(ends) + len(commas)

if __name__ == "__main__":
    mp3, script, dst = sys.argv[1:4]
    words = " ".join(b["text"] for b in json.load(open(script))["beats"]).split()
    out, a, b = align(mp3, words)
    json.dump(out, open(dst, "w"), indent=1)
    print(f"{len(out)} words, {a}/{b} sentence and comma breaks pinned to pauses, last word ends {out[-1]['end']:.2f} s")
