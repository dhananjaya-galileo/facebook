// YouTube thumbnails (1280x720 design, rendered at 1.5x = 1920x1080 JPG).
// A "layered": the premium travel-thumbnail look: small letter-spaced line on top, a giant condensed title INSIDE the
//              scene (gradient-filled, lit like the scene) with the hero cut out and standing IN FRONT of the letters.
// B "mystery": the niche look: the hero over his shoulder facing the handprints, big time number + red question label.
// C "face":    the niche classic: big worried face, big time number + red danger label.
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { loadFont as loadMont } from "@remotion/google-fonts/Montserrat";

const { fontFamily: ANTON } = loadAnton("normal", { weights: ["400"], subsets: ["latin"] });
const { fontFamily: MONT } = loadMont("normal", { weights: ["700", "800", "900"], subsets: ["latin"] });

export type ThumbProps = { variant: "layered" | "layeredE2" | "layeredE3" | "layeredE4" | "layeredE5" | "mystery" | "face" };
const S = (f: string) => staticFile(`thumbs/${f}`);

/** shared scene grade: darker, cooler shadows, vignette; keeps the orange cap the brightest colour */
const Grade: React.FC<{ strength?: number }> = ({ strength = 1 }) => (
  <>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,6,12,0.55) 0%, rgba(4,6,12,0.0) 38%, rgba(4,6,12,0.0) 70%, rgba(4,6,12,0.55) 100%)", opacity: strength }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, transparent 45%, rgba(0,0,0,0.6) 100%)", opacity: strength }} />
  </>
);

/** the scene + an optional cut-out layer, both under one transform so they stay aligned */
const Scene: React.FC<{ img: string; cut?: string; scale: number; ox: number; oy: number; filter?: string; between?: React.ReactNode }> =
  ({ img, cut, scale, ox, oy, filter = "brightness(0.78) contrast(1.12) saturate(0.95)", between }) => {
    const t = { transform: `scale(${scale})`, transformOrigin: `${ox * 100}% ${oy * 100}%` } as const;
    return (
      <AbsoluteFill>
        <AbsoluteFill style={t}><Img src={S(img)} style={{ width: "100%", height: "100%", objectFit: "cover", filter }} /></AbsoluteFill>
        <Grade />
        {between}
        {cut ? (
          <AbsoluteFill style={t}>
            <Img src={S(cut)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "brightness(0.95) contrast(1.12) drop-shadow(0 0 18px rgba(0,0,0,0.75))" }} />
          </AbsoluteFill>
        ) : null}
      </AbsoluteFill>
    );
  };

/** niche-style big number: heavy white, thick black outline, hard shadow */
const BigNumber: React.FC<{ text: string; style?: React.CSSProperties }> = ({ text, style }) => (
  <div style={{ position: "absolute", fontFamily: ANTON, fontSize: 168, lineHeight: 0.9, color: "#ffffff", letterSpacing: 2,
    WebkitTextStroke: "12px #0a0a0c", paintOrder: "stroke fill", textShadow: "0 10px 0 rgba(0,0,0,0.55)", ...style }}>{text}</div>
);
const RedLabel: React.FC<{ text: string; style?: React.CSSProperties }> = ({ text, style }) => (
  <div style={{ position: "absolute", fontFamily: MONT, fontWeight: 900, fontSize: 46, color: "#fff", background: "#d6231d", padding: "6px 22px 8px",
    borderRadius: 8, border: "5px solid #0a0a0c", letterSpacing: 1, boxShadow: "0 8px 0 rgba(0,0,0,0.45)", transform: "rotate(-2deg)", ...style }}>{text}</div>
);

export const Thumbnail: React.FC<ThumbProps> = ({ variant }) => {
  if (variant === "layered") {
    // the giant title sits BETWEEN the scene and the cut-out hero (he stands in front of the letters)
    const title = (
      <AbsoluteFill style={{ alignItems: "center" }}>
        <div style={{ position: "absolute", top: 32, fontFamily: MONT, fontWeight: 800, fontSize: 34, letterSpacing: 14, color: "#f3ece0",
          textShadow: "0 2px 12px rgba(0,0,0,0.85)" }}>TRAPPED UNDERGROUND</div>
        <div style={{ position: "absolute", top: 58, fontFamily: ANTON, fontSize: 300, lineHeight: 1, letterSpacing: 6,
          background: "linear-gradient(180deg, #fff3d6 0%, #ffcf7a 45%, #e0812b 78%, #8a3a12 100%)", WebkitBackgroundClip: "text", backgroundClip: "text",
          color: "transparent", filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.7)) drop-shadow(0 0 30px rgba(255,170,70,0.35))" }}>70 HOURS</div>
        <div style={{ position: "absolute", bottom: 26, right: 34, fontFamily: MONT, fontWeight: 800, fontSize: 24, letterSpacing: 6, color: "rgba(243,236,224,0.85)",
          textShadow: "0 2px 8px rgba(0,0,0,0.9)" }}>THE WORLD BELOW · EP 1</div>
      </AbsoluteFill>
    );
    return <AbsoluteFill style={{ background: "#000" }}><Scene img="S018.png" cut="S018_cut.png" scale={1.42} ox={0.909} oy={0.62} between={title} />  {/* hero lands in the gap between "70" and "HOURS" */}</AbsoluteFill>;
  }
  if (variant === "layeredE2") {
    const big = { position: "absolute", top: 58, fontFamily: ANTON, fontSize: 330, lineHeight: 1, letterSpacing: 6,
      background: "linear-gradient(180deg, #fff3d6 0%, #ffcf7a 45%, #e0812b 78%, #8a3a12 100%)", WebkitBackgroundClip: "text", backgroundClip: "text",
      color: "transparent", filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.7)) drop-shadow(0 0 30px rgba(255,170,70,0.35))" } as const;
    const title = (
      <AbsoluteFill>
        <div style={{ position: "absolute", top: 26, width: "100%", textAlign: "center", fontFamily: MONT, fontWeight: 800, fontSize: 36, letterSpacing: 12, color: "#f3ece0",
          textShadow: "0 2px 12px rgba(0,0,0,0.85)" }}>THEY STOPPED DIGGING</div>
        <div style={{ ...big, right: 1280 - 620 }}>DAY</div>
        <div style={{ ...big, left: 925 }}>5</div>
        <div style={{ position: "absolute", bottom: 26, left: 34, fontFamily: MONT, fontWeight: 800, fontSize: 24, letterSpacing: 6, color: "rgba(243,236,224,0.85)",
          textShadow: "0 2px 8px rgba(0,0,0,0.9)" }}>THE WORLD BELOW · EP 2</div>
      </AbsoluteFill>
    );
    return <AbsoluteFill style={{ background: "#000" }}><Scene img="e2_S085.png" cut="e2_S085_cut.png" scale={1.3} ox={0.15} oy={0} between={title} /></AbsoluteFill>;
  }
  if (variant === "layeredE3") {
    const big = { position: "absolute", top: 92, fontFamily: ANTON, fontSize: 255, lineHeight: 1, letterSpacing: 6,
      background: "linear-gradient(180deg, #fff3d6 0%, #ffcf7a 45%, #e0812b 78%, #8a3a12 100%)", WebkitBackgroundClip: "text", backgroundClip: "text",
      color: "transparent", filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.7)) drop-shadow(0 0 30px rgba(255,170,70,0.35))" } as const;
    const title = (
      <AbsoluteFill>
        <div style={{ position: "absolute", top: 26, width: "100%", textAlign: "center", fontFamily: MONT, fontWeight: 800, fontSize: 36, letterSpacing: 12, color: "#f3ece0",
          textShadow: "0 2px 12px rgba(0,0,0,0.85)" }}>THE RUNG SNAPPED</div>
        <div style={{ ...big, right: 1280 - 575 }}>HOLD</div>
        <div style={{ ...big, left: 775 }}>ON</div>
        <div style={{ position: "absolute", bottom: 26, left: 34, fontFamily: MONT, fontWeight: 800, fontSize: 24, letterSpacing: 6, color: "rgba(243,236,224,0.85)",
          textShadow: "0 2px 8px rgba(0,0,0,0.9)" }}>THE WORLD BELOW · EP 3</div>
      </AbsoluteFill>
    );
    return <AbsoluteFill style={{ background: "#000" }}><Scene img="e3_S002.png" cut="e3_S002_cut.png" scale={1.15} ox={0.5} oy={0.35} between={title} /></AbsoluteFill>;
  }
  if (variant === "layeredE4") {
    const big = { position: "absolute", top: 112, fontFamily: ANTON, fontSize: 170, whiteSpace: "nowrap", lineHeight: 1, letterSpacing: 6,
      background: "linear-gradient(180deg, #fff3d6 0%, #ffcf7a 45%, #e0812b 78%, #8a3a12 100%)", WebkitBackgroundClip: "text", backgroundClip: "text",
      color: "transparent", filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.7)) drop-shadow(0 0 30px rgba(255,170,70,0.35))" } as const;
    const title = (
      <AbsoluteFill>
        <div style={{ position: "absolute", top: 26, width: "100%", textAlign: "center", fontFamily: MONT, fontWeight: 800, fontSize: 36, letterSpacing: 12, color: "#f3ece0",
          textShadow: "0 2px 12px rgba(0,0,0,0.85)" }}>250 PEOPLE TRAPPED</div>
        <div style={{ ...big, right: 1280 - 520 }}>FOOD</div>
        <div style={{ ...big, left: 765 }}>FOR 40</div>
        <div style={{ position: "absolute", bottom: 26, left: 34, fontFamily: MONT, fontWeight: 800, fontSize: 24, letterSpacing: 6, color: "rgba(243,236,224,0.85)",
          textShadow: "0 2px 8px rgba(0,0,0,0.9)" }}>THE WORLD BELOW · EP 4</div>
      </AbsoluteFill>
    );
    return <AbsoluteFill style={{ background: "#000" }}><Scene img="e4_S003.png" cut="e4_S003_cut.png" scale={1.5} ox={0.5} oy={0.5} between={title} /></AbsoluteFill>;
  }
  if (variant === "layeredE5") {
    const big = { position: "absolute", top: 104, fontFamily: ANTON, fontSize: 240, whiteSpace: "nowrap", lineHeight: 1, letterSpacing: 6,
      background: "linear-gradient(180deg, #fff3d6 0%, #ffcf7a 45%, #e0812b 78%, #8a3a12 100%)", WebkitBackgroundClip: "text", backgroundClip: "text",
      color: "transparent", filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.7)) drop-shadow(0 0 30px rgba(255,170,70,0.35))" } as const;
    const small = { position: "absolute", fontFamily: MONT, fontWeight: 800, fontSize: 36, letterSpacing: 8, whiteSpace: "nowrap", color: "#f3ece0",
      textShadow: "0 2px 12px rgba(0,0,0,0.85)" } as const;
    const title = (
      <AbsoluteFill>
        <div style={{ ...small, top: 62, right: 1280 - 440 }}>CONCRETE IS</div>
        <div style={{ ...small, top: 62, left: 835 }}>POURING IN</div>
        <div style={{ ...big, right: 1280 - 440 }}>NO</div>
        <div style={{ ...big, left: 835 }}>EXIT</div>
        <RedLabel text="FINALE" style={{ bottom: 104, left: 30, fontSize: 68 }} />
        <div style={{ ...small, bottom: 26, left: 34, fontSize: 22, letterSpacing: 5, lineHeight: 1.4 }}>THE WORLD BELOW<br />EPISODE 5</div>
      </AbsoluteFill>
    );
    return <AbsoluteFill style={{ background: "#000" }}><Scene img="e5_S058.png" cut="e5_S058_cut.png" scale={1.05} ox={0.5} oy={0.5} between={title} /></AbsoluteFill>;
  }
  if (variant === "mystery") {
    return (
      <AbsoluteFill style={{ background: "#000" }}>
        <Scene img="S004.png" scale={1.12} ox={0.62} oy={0.55} filter="brightness(0.86) contrast(1.15) saturate(1.0)" />
        <BigNumber text="70 HOURS" style={{ top: 22, right: 40 }} />
        <RedLabel text="WHO WAS HERE?" style={{ top: 210, right: 48 }} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Scene img="S019.png" scale={1.18} ox={0.62} oy={0.4} filter="brightness(0.84) contrast(1.15) saturate(1.0)" />
      <BigNumber text="70 HOURS" style={{ top: 26, left: 40, fontSize: 138, WebkitTextStroke: "10px #0a0a0c" }} />
      <RedLabel text="NO AIR LEFT" style={{ top: 182, left: 48 }} />
    </AbsoluteFill>
  );
};
