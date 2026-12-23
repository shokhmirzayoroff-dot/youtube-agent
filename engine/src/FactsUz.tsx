import React from "react";
import { AbsoluteFill, interpolate, spring } from "remotion";
import { MONTSERRAT } from "./fonts";
import { BigText, Captions, Illustrations, sceneAt, useTime } from "./common";
import { VideoProps } from "./types";

const fontFamily = MONTSERRAT;

// Each scene gets its own vivid two-colour background.
const PALETTE: [string, string][] = [
  ["#5b2bd8", "#1b0f4d"], ["#0f8fd6", "#0b2a5c"], ["#e8434f", "#5a0f2e"],
  ["#10a37f", "#06352f"], ["#f08a1c", "#6b1f0a"], ["#c42fb0", "#3b0c4a"],
];

const PALETTE_EN: [string, string][] = [
  ["#ff6b35", "#7a1f0c"], ["#0e9aa7", "#083b4a"], ["#7048e8", "#241057"],
  ["#d6336c", "#55102f"], ["#2b8a3e", "#0b3319"], ["#1c7ed6", "#0a2f5c"],
];

// The two channels share this layout; colours and the header differ.
const THEME = {
  uz: { palette: PALETTE, accent: "#FFE14D", header: "QIZIQARLI DUNYO" },
  en: { palette: PALETTE_EN, accent: "#5CF2D6", header: "DID YOU KNOW?" },
};

const Background: React.FC<{ idx: number; t: number; palette: [string, string][] }> = ({ idx, t, palette }) => {
  const [a, b] = palette[idx % palette.length];
  const x = 50 + Math.sin(t / 3) * 15;
  const y = 40 + Math.cos(t / 4) * 10;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(circle at ${x}% ${y}%, ${a} 0%, ${b} 75%)` }}>
      {/* rotating light rays */}
      <AbsoluteFill style={{
        background: `repeating-conic-gradient(from ${t * 8}deg at 50% 42%, rgba(255,255,255,.07) 0deg 10deg, transparent 10deg 20deg)`,
      }} />
      {/* floating dots */}
      {Array.from({ length: 18 }).map((_, i) => {
        const px = (i * 137) % 1080;
        const py = (1920 - ((t * (30 + (i % 5) * 12) + i * 211) % 2100)) ;
        return <div key={i} style={{ position: "absolute", left: px, top: py, width: 10 + (i % 4) * 8, height: 10 + (i % 4) * 8, borderRadius: "50%", background: "rgba(255,255,255,.18)" }} />;
      })}
    </AbsoluteFill>
  );
};

export const FactsUz: React.FC<VideoProps> = (props) => {
  const { t, frame, fps } = useTime();
  const theme = THEME[props.channel] ?? THEME.uz;
  const i = sceneAt(props.scenes, t);
  const scene = props.scenes[i];
  const progress = Math.min(1, t / props.duration);
  const isHook = i === 0;
  const hookP = spring({ frame, fps, config: { damping: 7, stiffness: 120 } });
  const flash = interpolate(frame - Math.round(scene.start * fps), [0, 5], [0.55, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const zoom = 1 + ((t - scene.start) / Math.max(0.1, scene.end - scene.start)) * 0.05;

  return (
    <AbsoluteFill style={{ fontFamily }}>
      <Background idx={i} t={t} palette={theme.palette} />
      <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
        {isHook ? (
          <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", top: -250 }}>
            <div style={{
              fontSize: 150, fontWeight: 900, color: theme.accent, WebkitTextStroke: "20px #1a1033",
              paintOrder: "stroke fill", transform: `scale(${hookP}) rotate(${Math.sin(frame / 3) * 2}deg)`,
              textAlign: "center", lineHeight: 1, padding: "0 30px", textShadow: "0 14px 0 rgba(0,0,0,.4)",
            }}>{props.hook}</div>
          </AbsoluteFill>
        ) : null}
        <Illustrations scene={scene} top={isHook ? 260 : scene.big ? 60 : -140} size={isHook ? 420 : 600} />
        {!isHook && scene.big ? (
          <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", top: 330 }}>
            <BigText scene={scene} font={fontFamily} color={theme.accent} stroke="#1a1033" />
          </AbsoluteFill>
        ) : null}
      </AbsoluteFill>

      {/* top bar: channel name + progress */}
      <AbsoluteFill style={{ alignItems: "center", top: 120 }}>
        <div style={{ background: "rgba(0,0,0,.35)", color: "white", fontSize: 40, fontWeight: 800, letterSpacing: 4, padding: "12px 36px", borderRadius: 50 }}>
          {theme.header}
        </div>
        <div style={{ marginTop: 24, width: 640, height: 12, borderRadius: 6, background: "rgba(255,255,255,.2)" }}>
          <div style={{ width: `${progress * 100}%`, height: "100%", borderRadius: 6, background: theme.accent }} />
        </div>
      </AbsoluteFill>

      {/* captions */}
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 380 }}>
        <Captions scene={scene} font={fontFamily} color="white" active={theme.accent} stroke="#120a26" size={96} upper />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "white", opacity: i === 0 ? 0 : flash }} />
    </AbsoluteFill>
  );
};
