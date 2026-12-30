# Synthesised sound bed for photo episodes: tunnel room-tone drone + low tension pad, rumbles (tremors) and
# phone emergency alerts at given times. Deterministic (fixed seed). 48 kHz stereo 16-bit WAV.
# Usage: python3 scripts/make_ambience.py out.wav '{"dur":27,"rumbles":[[2.9,2.2,1.0]],"alerts":[[4.1,1.6]],"pad":0.5}'
#   rumbles: [start s, length s, strength 0-1]; alerts: [start s, length s] (a chorus of offset phones)
import json, sys, wave
import numpy as np
from scipy.signal import lfilter

SR = 48000
rng = np.random.default_rng(7)

def lowpass(x, fc):
    # one-pole low-pass, run twice (12 dB/oct)
    a = np.exp(-2 * np.pi * fc / SR)
    for _ in range(2): x = lfilter([1 - a], [1, -a], x)
    return x

def env(n, att, rel):
    e = np.ones(n); a = int(att * SR); r = int(rel * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e

def main():
    out, cfg = sys.argv[1], json.loads(sys.argv[2])
    n = int(cfg["dur"] * SR); t = np.arange(n) / SR
    L = np.zeros(n); R = np.zeros(n)
    # room tone: brown-ish noise, very low, slightly offset between channels
    brown = np.cumsum(rng.standard_normal(n)); brown -= np.convolve(brown, np.ones(4800) / 4800, mode="same")
    brown /= np.max(np.abs(brown)) + 1e-9
    L += brown * 0.05; R += np.roll(brown, 2400) * 0.05
    # tunnel-fan hum: runs until hum_until (s), then winds down over 2.5 s (the "silence" beat)
    hu = cfg.get("hum_until", cfg["dur"]); hk = np.clip(1 - (t - hu) / 2.5, 0, 1)
    fdrop = 1 - 0.35 * np.clip((t - hu) / 2.5, 0, 1)  # pitch sags as the fans spin down
    hum = (0.018 * np.sin(2 * np.pi * 50 * fdrop * t) + 0.008 * np.sin(2 * np.pi * 100 * fdrop * t) + 0.006 * np.sin(2 * np.pi * 150 * t)) * hk
    L += hum; R += hum
    # diesel generator: chugging low thump train with exhaust noise
    for s0, s1 in cfg.get("engine", []):
        i0, i1 = int(s0 * SR), min(n, int(s1 * SR)); m = i1 - i0
        if m <= 0: continue
        tt = np.arange(m) / SR
        chug = (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 12.5 * tt))) * np.sin(2 * np.pi * 48 * tt)
        noise = lowpass(rng.standard_normal(m), 900) * 1.6
        e = (0.07 * chug + 0.05 * noise) * env(m, 0.4, 0.3)
        L[i0:i1] += e; R[i0:i1] += e * 0.8
    # water: trickle and slow drips (band-passed noise + random plinks)
    for s0, s1 in cfg.get("water", []):
        i0, i1 = int(s0 * SR), min(n, int(s1 * SR)); m = i1 - i0
        if m <= 0: continue
        w = lowpass(rng.standard_normal(m), 2500) - lowpass(rng.standard_normal(m), 300)
        w *= 0.05 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.3 * np.arange(m) / SR)) * env(m, 1.0, 1.0)
        L[i0:i1] += w; R[i0:i1] += np.roll(w, 900)
        for k in range(int((s1 - s0) / 1.7)):
            j = i0 + int((k * 1.7 + rng.random()) * SR); dl = int(0.12 * SR)
            if j + dl < n:
                tt = np.arange(dl) / SR; f = 900 + 700 * rng.random()
                d = 0.05 * np.sin(2 * np.pi * f * tt * (1 + 2 * tt)) * np.exp(-tt * 40)
                L[j:j + dl] += d; R[j:j + dl] += d * 0.6
    # radio static: band-limited hiss with crackles, as from a small speaker
    for s0, s1 in cfg.get("static", []):
        i0, i1 = int(s0 * SR), min(n, int(s1 * SR)); m = i1 - i0
        if m <= 0: continue
        hiss = lowpass(rng.standard_normal(m), 3500) - lowpass(rng.standard_normal(m), 600)
        crack = (rng.random(m) > 0.9993) * rng.standard_normal(m) * 6
        st_ = (hiss * 0.05 + lowpass(crack, 2500) * 0.08) * env(m, 0.05, 0.3)
        L[i0:i1] += st_; R[i0:i1] += st_
    # taps on a metal pipe: [time, strength, distance 0 near .. 1 far (muffled, reverberant)]
    for tp, k, far in cfg.get("taps", []):
        j = int(tp * SR); dl = int(0.9 * SR)
        if j + dl >= n: continue
        tt = np.arange(dl) / SR
        ring = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * (12 + 10 * far) * (1 + i * 0.6)) for i, f in enumerate((1180, 2370, 3650)))
        ring = lowpass(ring, 4000 - 3200 * far) * k * 0.12
        L[j:j + dl] += ring; R[j:j + dl] += ring
    # tension pad: low detuned fifths with a slow swell
    if cfg.get("pad", 0) > 0:
        sw = 0.5 - 0.5 * np.cos(2 * np.pi * t / 9.0)
        pad = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((55, 0), (55.4, 1), (82.4, 2), (110.3, 0.5))) / 4
        L += pad * cfg["pad"] * 0.06 * (0.4 + 0.6 * sw); R += pad * cfg["pad"] * 0.06 * (0.4 + 0.6 * np.roll(sw, SR))
    # rumbles: low-passed noise bursts with a fast attack and long tail
    for s0, ln, k in cfg.get("rumbles", []):
        i0, m = int(s0 * SR), int(ln * SR)
        if i0 >= n: continue
        m = min(m, n - i0)
        r = lowpass(rng.standard_normal(m), 70) * 9 * k * env(m, 0.04, ln * 0.7)
        r += 0.25 * k * np.sin(2 * np.pi * 31 * np.arange(m) / SR) * env(m, 0.05, ln * 0.8)
        L[i0:i0 + m] += r; R[i0:i0 + m] += r
    # phone alerts: two-tone 853/960 Hz chirps (emergency-alert-like), several phones slightly offset and panned
    for s0, ln in cfg.get("alerts", []):
        for j, (dt, pan, g) in enumerate([(0, 0.5, 0.06), (0.11, 0.2, 0.04), (0.23, 0.85, 0.04), (0.37, 0.35, 0.03), (0.5, 0.7, 0.03)]):
            i0 = int((s0 + dt) * SR); m = min(int(ln * SR), n - i0)
            if m <= 0: continue
            tt = np.arange(m) / SR
            gate = (np.floor(tt / 0.12) % 2 == 0).astype(float)
            sig = (np.sin(2 * np.pi * 853 * tt) + np.sin(2 * np.pi * 960 * tt)) * 0.5 * gate * env(m, 0.01, 0.15) * g
            L[i0:i0 + m] += sig * (1 - pan); R[i0:i0 + m] += sig * pan
    fade = env(n, 0.8, 1.5); L *= fade; R *= fade
    peak = max(np.max(np.abs(L)), np.max(np.abs(R)), 1e-9)
    if peak > 0.89: L *= 0.89 / peak; R *= 0.89 / peak
    data = (np.stack([L, R], 1) * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
    print("saved", out, f"{cfg['dur']} s, peak {peak:.2f}")

if __name__ == "__main__":
    main()
