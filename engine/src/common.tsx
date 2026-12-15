import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Scene, Word } from "./types";

export const useTime = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return { frame, fps, t: frame / fps };
};

export const sceneAt = (scenes: Scene[], t: number) => {
  let i = scenes.findIndex((s) => t >= s.start && t < s.end);
  if (i < 0) i = t < scenes[0].start ? 0 : scenes.length - 1;
  return i;
};

// Split words of a scene into short caption chunks (max ~3 words / 16 chars).
export const chunkWords = (words: Word[]) => {
  const chunks: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    const len = cur.reduce((a, x) => a + x.text.length + 1, 0) + w.text.length;
    if (cur.length && (cur.length >= 3 || len > 16)) {
      chunks.push(cur);
      cur = [];
    }
    cur.push(w);
    if (/[.!?,:;]$/.test(w.text) && cur.length >= 2) {
      chunks.push(cur);
      cur = [];
    }
  }
  if (cur.length) chunks.push(cur);
  return chunks;
};

export const Captions: React.FC<{
  scene: Scene;
  font: string;
  color: string;
  active: string;
  stroke?: string;
  box?: string;
  size?: number;
  upper?: boolean;
}> = ({ scene, font, color, active, stroke, box, size = 92, upper }) => {
  const { t, fps, frame } = useTime();
  const chunks = chunkWords(scene.words);
  let ci = chunks.findIndex((c) => t < c[c.length - 1].t + c[c.length - 1].d + 0.05);
  if (ci < 0) ci = chunks.length - 1;
  const chunk = chunks[ci];
  if (!chunk || t < chunk[0].t - 0.15) return null;
  const startF = Math.round((chunk[0].t - 0.12) * fps);
  const pop = spring({ frame: frame - startF, fps, config: { damping: 12, stiffness: 220 } });
  return (
    <div style={{
      display: "flex", flexWrap: "wrap", justifyContent: "center",
      transform: `scale(${0.85 + 0.15 * pop})`, opacity: pop,
      padding: box ? "18px 34px" : 0, background: box, borderRadius: 40, maxWidth: 940,
    }}>
      {chunk.map((w, i) => {
        const on = t >= w.t - 0.03;
        const now = on && t < w.t + w.d + 0.05;
        return (
          <span key={i} style={{
            fontFamily: font, fontSize: size, fontWeight: 800, lineHeight: 1.15,
            color: now ? active : color, textTransform: upper ? "uppercase" : "none",
            WebkitTextStroke: stroke ? `14px ${stroke}` : undefined, paintOrder: "stroke fill",
            transform: `translateY(${now ? -6 : 0}px)`, display: "inline-block", margin: "0 0.26em",
            textShadow: stroke ? "0 8px 0 rgba(0,0,0,.35)" : undefined,
          }}>{w.text}</span>
        );
      })}
    </div>
  );
};

// Illustrations for a scene: pop in one after another, then float gently.
export const Illustrations: React.FC<{ scene: Scene; size?: number; top?: number }> = ({ scene, size = 560, top = 0 }) => {
  const { frame, fps } = useTime();
  const n = scene.show.length;
  if (!n) return null;
  const sceneF = Math.round(scene.start * fps);
  const dur = (scene.end - scene.start) * fps;
  const s = n === 1 ? size : n === 2 ? size * 0.78 : size * 0.6;
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", top }}>
      <div style={{ display: "flex", gap: 30, alignItems: "center", justifyContent: "center", flexWrap: "wrap", width: 1000 }}>
        {scene.show.map((f, i) => {
          const delay = i * Math.min(12, dur / (n + 1));
          const p = spring({ frame: frame - sceneF - delay, fps, config: { damping: 9, stiffness: 140 } });
          const fl = Math.sin((frame + i * 20) / 18) * 14;
          const rot = Math.sin((frame + i * 33) / 25) * 5;
          const out = interpolate(frame, [sceneF + dur - 6, sceneF + dur], [1, 0.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return (
            <Img key={f + i} src={staticFile(`cache/emoji/${f}`)} style={{
              width: s, height: s, objectFit: "contain",
              transform: `translateY(${fl + (1 - p) * 200}px) scale(${p * (0.6 + 0.4 * out)}) rotate(${rot}deg)`,
              filter: "drop-shadow(0 30px 30px rgba(0,0,0,.35))",
            }} />
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const BigText: React.FC<{ scene: Scene; font: string; color: string; stroke: string; size?: number }> = ({ scene, font, color, stroke, size = 170 }) => {
  const { frame, fps } = useTime();
  if (!scene.big) return null;
  const sceneF = Math.round(scene.start * fps);
  const p = spring({ frame: frame - sceneF - 6, fps, config: { damping: 8, stiffness: 160 } });
  return (
    <div style={{
      fontFamily: font, fontSize: size, fontWeight: 900, color, textAlign: "center",
      WebkitTextStroke: `18px ${stroke}`, paintOrder: "stroke fill", lineHeight: 1,
      transform: `scale(${p}) rotate(${(1 - p) * -12}deg)`, padding: "0 40px",
    }}>{scene.big}</div>
  );
};
