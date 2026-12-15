import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile } from "remotion";
import { FREDOKA } from "./fonts";
import { BigText, Captions, Illustrations, sceneAt, useTime } from "./common";
import { VideoProps } from "./types";

const fontFamily = FREDOKA;

const SKIES: [string, string][] = [
  ["#7cc8ff", "#d8f1ff"], ["#8fd3ff", "#fff4d6"], ["#9fb8ff", "#ffe3f1"], ["#7fe0d0", "#effff9"],
];

const Cloud: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <div style={{ position: "absolute", left: x, top: y, transform: `scale(${s})`, transformOrigin: "left top" }}>
    {[[0, 40, 120], [70, 0, 160], [170, 30, 130], [60, 60, 200]].map(([l, tp, w], k) => (
      <div key={k} style={{ position: "absolute", left: l, top: tp, width: w, height: w * 0.75, borderRadius: "50%", background: "white" }} />
    ))}
  </div>
);

export const WonderBuddies: React.FC<VideoProps> = (props) => {
  const { t, frame, fps } = useTime();
  const i = sceneAt(props.scenes, t);
  const scene = props.scenes[i];
  const [top, bottom] = SKIES[i % SKIES.length];
  const isHook = i === 0;
  const talking = scene.words.some((w) => t >= w.t && t < w.t + w.d);
  const bob = Math.sin(frame / 6) * (talking ? 10 : 4);
  const mascotIn = spring({ frame, fps, config: { damping: 11 } });
  const bubble = spring({ frame: frame - 8, fps, config: { damping: 9, stiffness: 150 } });
  const sceneF = Math.round(scene.start * fps);
  const wipe = interpolate(frame - sceneF, [0, 8], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ fontFamily, background: `linear-gradient(180deg, ${top} 0%, ${bottom} 100%)` }}>
      {/* sun + clouds */}
      <div style={{ position: "absolute", right: 90, top: 260, width: 180, height: 180, borderRadius: "50%", background: "#FFD84D", boxShadow: "0 0 80px 30px rgba(255,216,77,.5)" }} />
      <Cloud x={((t * 25) % 1500) - 400} y={330} s={1} />
      <Cloud x={((t * 15 + 700) % 1600) - 450} y={620} s={0.7} />
      <Cloud x={((t * 35 + 300) % 1700) - 500} y={1050} s={0.55} />
      {/* grass hill */}
      <div style={{ position: "absolute", left: -200, right: -200, bottom: -900, height: 1300, borderRadius: "50%", background: "linear-gradient(#8bd86a, #4fae4a)" }} />

      {/* title */}
      <AbsoluteFill style={{ alignItems: "center", top: 120 }}>
        <div style={{ background: "white", color: "#ff7a2f", fontSize: 50, fontWeight: 700, padding: "10px 40px", borderRadius: 50, boxShadow: "0 8px 0 #ffb98f" }}>
          Wonder Buddies
        </div>
      </AbsoluteFill>

      {isHook ? (
        <AbsoluteFill style={{ alignItems: "center", top: 330 }}>
          <div style={{
            background: "white", borderRadius: 60, padding: "40px 50px", maxWidth: 900, textAlign: "center",
            fontSize: 92, fontWeight: 700, color: "#3a2a6b", lineHeight: 1.1, transform: `scale(${bubble})`,
            boxShadow: "0 16px 0 rgba(58,42,107,.15)",
          }}>{props.hook}</div>
        </AbsoluteFill>
      ) : null}

      <Illustrations scene={scene} top={isHook ? 200 : scene.big ? 200 : -160} size={isHook ? 400 : scene.big ? 480 : 580} />
      {!isHook && scene.big ? (
        <AbsoluteFill style={{ alignItems: "center", top: 520 }}>
          <BigText scene={scene} font={fontFamily} color="#ff7a2f" stroke="white" size={170} />
        </AbsoluteFill>
      ) : null}

      {/* mascot */}
      <div style={{ position: "absolute", left: 30, bottom: 60, transform: `translateY(${bob + (1 - mascotIn) * 600}px)` }}>
        <Img src={staticFile(props.mascot ?? "mascot.png")} style={{ width: 360, height: 360, objectFit: "contain", borderRadius: props.mascot === "mascot.png" ? "50%" : 0, border: props.mascot === "mascot.png" ? "10px solid white" : undefined }} />
      </div>

      {/* captions */}
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 480 }}>
        <Captions scene={scene} font={fontFamily} color="#3a2a6b" active="#ff7a2f" box="rgba(255,255,255,.92)" size={82} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "white", opacity: i === 0 ? 0 : wipe * 0.6 }} />
    </AbsoluteFill>
  );
};
