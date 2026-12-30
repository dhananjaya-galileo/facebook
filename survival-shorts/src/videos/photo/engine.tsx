// Photo-episode engine (the reference channel's pattern): illustrated stills with slow camera moves (zoom/pan toward
// a focal point), hard cuts timed to the narration's words, plus subtle life on top of the stills: camera shake on
// impacts, light flicker, falling dust, glows (phones, lamps), a dark film grade with vignette and grain, and
// full-frame story cards. Everything is a pure function of the frame, so any frame renders on its own.
import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export type Cam = [number, number, number]; // [scale, focal x 0-1, focal y 0-1]
export type Beat = {
  t0: number; t1: number;          // seconds
  img?: string;                    // public/ path; omitted = black frame
  pending?: string;                // image not generated yet: draws a labelled placeholder
  from?: Cam; to?: Cam;            // camera move over the beat (eased)
  shake?: [number, number, number][];   // [start s, strength px at 1080p, length s]
  flicker?: [number, number][];         // [start s, length s] light dips
  dust?: number;                        // falling dust amount 0-1
  glow?: { x: number; y: number; r: number; color: string; pulse?: number }; // pulsing light (phone screen, lamp)
  fadeIn?: number;                      // seconds of crossfade from black/previous
};
export type Card = { t0: number; t1: number; kind: "day" | "rule" | "title" | "end" | "text"; title: string; sub?: string };
export type Clip = { src: string; at: number; volume?: number };
export type Episode = { dur: number; beats: Beat[]; cards: Card[]; audio: Clip[]; grade?: { bright: number; contrast: number; sat: number } };

const ease = (u: number) => 0.5 - 0.5 * Math.cos(Math.PI * Math.max(0, Math.min(1, u)));
const hash = (n: number) => { const v = Math.sin(n * 127.1) * 43758.5453; return v - Math.floor(v); };

/** shake offset in px (scaled to the output height): flips every frame, decays quadratically */
const shakeAt = (t: number, list: Beat["shake"], k: number): [number, number] => {
  let x = 0, y = 0;
  for (const [s0, a, len] of list ?? []) {
    const u = (t - s0) / len;
    if (u < 0 || u > 1) continue;
    const d = a * (1 - u) ** 2 * k, f = Math.round(t * 30);
    x += d * (hash(f * 3.1) * 2 - 1); y += d * (hash(f * 7.7) * 2 - 1);
  }
  return [x, y];
};

const Dust: React.FC<{ t: number; amount: number }> = ({ t, amount }) => {
  const n = Math.round(160 * amount);
  return (
    <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
      {Array.from({ length: n }, (_, i) => {
        const sp = 40 + 90 * hash(i * 5.3), x0 = hash(i * 1.7) * 1920, y = ((hash(i * 2.9) * 1300 + t * sp) % 1300) - 110;
        const x = x0 + Math.sin(t * 0.8 + i) * 14, r = 1 + 2.6 * hash(i * 9.1);
        return <circle key={i} cx={x} cy={y} r={r} fill="#d8ccb4" opacity={0.25 + 0.45 * hash(i * 4.4)} />;
      })}
    </svg>
  );
};

const Still: React.FC<{ b: Beat; t: number; h: number }> = ({ b, t, h }) => {
  const u = ease((t - b.t0) / (b.t1 - b.t0));
  const A = b.from ?? [1.04, 0.5, 0.5], B = b.to ?? [1.1, 0.5, 0.5];
  const s = A[0] + (B[0] - A[0]) * u, fx = A[1] + (B[1] - A[1]) * u, fy = A[2] + (B[2] - A[2]) * u;
  const [sx, sy] = shakeAt(t, b.shake, h / 1080);
  let dip = 0;
  for (const [s0, len] of b.flicker ?? []) { const k = Math.floor((t - s0) * 30); if (k >= 0 && k < len * 30) dip = Math.max(dip, k % 3 === 0 ? 0.7 : k % 3 === 1 ? 0.15 : 0.45); }
  const fade = b.fadeIn ? Math.min(1, (t - b.t0) / b.fadeIn) : 1;
  return (
    <AbsoluteFill style={{ opacity: fade }}>
      <AbsoluteFill style={{ transform: `translate(${sx}px, ${sy}px) scale(${s})`, transformOrigin: `${fx * 100}% ${fy * 100}%` }}>
        {b.img ? <Img src={staticFile(b.img)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          : b.pending ? (
            <AbsoluteFill style={{ background: "#1d2128", alignItems: "center", justifyContent: "center", color: "#8f97a3", fontFamily: "Helvetica, Arial", fontSize: 40, textAlign: "center", padding: 120 }}>
              {"[ image pending ]\n" + b.pending}
            </AbsoluteFill>
          ) : <AbsoluteFill style={{ background: "#000" }} />}
        {b.glow ? (
          <AbsoluteFill style={{ background: `radial-gradient(circle at ${b.glow.x * 100}% ${b.glow.y * 100}%, ${b.glow.color} 0%, transparent ${b.glow.r * 100}%)`,
            mixBlendMode: "screen", opacity: 0.55 + 0.45 * Math.sin(t * (b.glow.pulse ?? 6)) }} />
        ) : null}
      </AbsoluteFill>
      {b.dust ? <Dust t={t - b.t0} amount={b.dust} /> : null}
      {dip ? <AbsoluteFill style={{ background: "#000", opacity: dip }} /> : null}
    </AbsoluteFill>
  );
};

const CardView: React.FC<{ c: Card; t: number }> = ({ c, t }) => {
  const a = Math.min(1, (t - c.t0) / 0.12, (c.t1 - t) / 0.2);
  const font = "'Helvetica Neue', Arial, sans-serif";
  if (c.kind === "end") { // "TO BE CONTINUED..." : text fades in, the trailing dots appear one at a time
    const base = c.title.replace(/[.…]+$/, ""), u = t - c.t0, dots = Math.max(0, Math.min(3, Math.floor((u - 0.6) / 0.35) + 1));
    return (
      <AbsoluteFill style={{ background: "#000", alignItems: "center", justifyContent: "center", opacity: Math.min(1, (c.t1 - t) / 0.3) }}>
        <div style={{ fontFamily: font, fontWeight: 700, fontSize: 64, letterSpacing: 14, color: "#ece6da", opacity: Math.min(1, u / 0.6) }}>
          {base}{base !== c.title && <span style={{ display: "inline-block", width: 90, textAlign: "left" }}>{".".repeat(dots)}</span>}
        </div>
      </AbsoluteFill>
    );
  }
  if (c.kind === "text") // a phone message: small grey header (sender or status) over a dark bubble
    return (
      <AbsoluteFill style={{ background: "#07080b", opacity: a, alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 22 }}>
        {c.sub ? <div style={{ fontFamily: font, fontSize: 30, letterSpacing: 6, color: "#8d8a84" }}>{c.sub}</div> : null}
        <div style={{ fontFamily: font, fontWeight: 600, fontSize: 52, lineHeight: 1.3, color: "#f1ece2", background: "#23262d", borderRadius: 36,
          padding: "34px 48px", maxWidth: 1300, textAlign: "left" }}>{c.title}</div>
      </AbsoluteFill>
    );
  if (c.kind === "rule")
    return (
      <AbsoluteFill style={{ background: "#efe7d6", opacity: a, alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 24 }}>
        <div style={{ fontFamily: font, fontWeight: 800, fontSize: 76, letterSpacing: 4, color: "#1e1b22" }}>{c.title}</div>
        {c.sub ? <div style={{ fontFamily: font, fontSize: 40, color: "#5a525a" }}>{c.sub}</div> : null}
      </AbsoluteFill>
    );
  return (
    <AbsoluteFill style={{ background: c.kind === "title" ? "#000" : "#0c0d10", opacity: a, alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 18 }}>
      <div style={{ fontFamily: font, fontWeight: 800, fontSize: c.kind === "title" ? 64 : 140, letterSpacing: c.kind === "title" ? 14 : 6, color: "#f1ece2" }}>{c.title}</div>
      {c.sub ? <div style={{ fontFamily: font, fontSize: 36, letterSpacing: 6, color: "#8d8a84" }}>{c.sub}</div> : null}
    </AbsoluteFill>
  );
};

export const PhotoEpisode: React.FC<{ ep: Episode }> = ({ ep }) => {
  const f = useCurrentFrame(), { fps, height } = useVideoConfig(), t = f / fps;
  const b = ep.beats.find((x) => t >= x.t0 && t < x.t1);
  const c = ep.cards.find((x) => t >= x.t0 && t < x.t1);
  const g = ep.grade ?? { bright: 0.86, contrast: 1.07, sat: 0.9 };
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ filter: `brightness(${g.bright}) contrast(${g.contrast}) saturate(${g.sat})` }}>
        {b ? <Still b={b} t={t} h={height} /> : null}
      </AbsoluteFill>
      {/* vignette + film grain (grain pattern changes every 2 frames) */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 48%, transparent 52%, rgba(0,0,0,0.55) 100%)" }} />
      <AbsoluteFill style={{ opacity: 0.07, mixBlendMode: "overlay" }}>
        <svg width="100%" height="100%"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={Math.floor(f / 2) % 50} /></filter><rect width="100%" height="100%" filter="url(#g)" /></svg>
      </AbsoluteFill>
      {c ? <CardView c={c} t={t} /> : null}
      {ep.audio.map((a, i) => (
        <Sequence key={i} from={Math.round(a.at * fps)}>
          <Audio src={staticFile(a.src)} volume={a.volume ?? 1} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
