import React from "react";
import {
  AbsoluteFill,
  Easing,
  OffthreadVideo,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";
import { CameraMotionBlur } from "@remotion/motion-blur";

export const TRANSITION_OVERLAP = 12; // 12-frame seamless overlap -> ZERO black gaps!

export type TransitionMode = "none" | "whip-right" | "whip-left" | "crash-zoom" | "whip-spin";

export interface SeamlessMotionShotProps {
  /** Path inside Remotion's public/ folder */
  src: string;
  /** Visible core duration in frames BEFORE the +12f outgoing overlap */
  coreDuration: number;
  inMode?: TransitionMode;
  outMode?: TransitionMode;
  scaleFrom?: number;
  scaleTo?: number;
  /** Local frame index to trigger crisp camera ground-shake */
  shakeAt?: number;
  shakePower?: number;
  impactBounce?: boolean;
}

/**
 * Zero-Black-Gap Seamless Motion Shot for Remotion 4.x.
 * Extend the parent <Sequence durationInFrames={coreDuration + TRANSITION_OVERLAP}>
 * whenever outMode !== "none" so outgoing & incoming clips move in lockstep.
 * CameraMotionBlur (150 deg) is applied STRICTLY on transition overlaps — never blurring hero impacts.
 */
export const SeamlessMotionShot: React.FC<SeamlessMotionShotProps> = ({
  src,
  coreDuration,
  inMode = "none",
  outMode = "none",
  scaleFrom = 1.03,
  scaleTo = 1.11,
  shakeAt = -1,
  shakePower = 0,
  impactBounce = false,
}) => {
  const f = useCurrentFrame();
  const hasOverlapOut = outMode !== "none";
  const totalDur = hasOverlapOut ? coreDuration + TRANSITION_OVERLAP : coreDuration;

  let tx = 0;
  let rot = 0;
  let transScale = 1.0;
  let alpha = 1.0;

  // Incoming transition (0..TRANSITION_OVERLAP)
  if (inMode !== "none" && f < TRANSITION_OVERLAP) {
    const p = interpolate(f, [0, TRANSITION_OVERLAP], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    });
    if (inMode === "whip-right") {
      tx += interpolate(p, [0, 1], [1080, 0]);
      transScale *= interpolate(f, [0, TRANSITION_OVERLAP * 0.5, TRANSITION_OVERLAP], [1.18, 1.12, 1.0]);
    } else if (inMode === "whip-left") {
      tx += interpolate(p, [0, 1], [-1080, 0]);
      transScale *= interpolate(f, [0, TRANSITION_OVERLAP * 0.5, TRANSITION_OVERLAP], [1.18, 1.12, 1.0]);
    } else if (inMode === "crash-zoom") {
      transScale *= interpolate(p, [0, 1], [2.25, 1.0]);
      alpha = interpolate(f, [0, 5], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    } else if (inMode === "whip-spin") {
      rot += interpolate(p, [0, 1], [48, 0]);
      transScale *= interpolate(p, [0, 1], [1.65, 1.0]);
      alpha = interpolate(f, [0, 4], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    }
  }

  // Outgoing transition (coreDuration..coreDuration+TRANSITION_OVERLAP)
  if (hasOverlapOut && f >= coreDuration) {
    const p = interpolate(f, [coreDuration, coreDuration + TRANSITION_OVERLAP], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    });
    if (outMode === "whip-right") {
      tx += interpolate(p, [0, 1], [0, -1080]);
      transScale *= interpolate(p, [0, 0.5, 1], [1.0, 1.18, 1.16]);
    } else if (outMode === "whip-left") {
      tx += interpolate(p, [0, 1], [0, 1080]);
      transScale *= interpolate(p, [0, 0.5, 1], [1.0, 1.18, 1.16]);
    } else if (outMode === "crash-zoom") {
      transScale *= interpolate(p, [0, 1], [1.0, 2.85]);
    } else if (outMode === "whip-spin") {
      rot += interpolate(p, [0, 1], [0, -48]);
      transScale *= interpolate(p, [0, 1], [1.0, 1.65]);
    }
  }

  // Crisp 12-frame impact ground-shake (no motion blur smear)
  let shakeX = 0;
  let shakeY = 0;
  let shakeRot = 0;
  if (shakeAt >= 0 && shakePower > 0 && f >= shakeAt && f < shakeAt + 12) {
    const dt = f - shakeAt;
    const decay = Math.exp(-dt * 0.30);
    shakeX = Math.sin(dt * 3.9) * shakePower * decay;
    shakeY = Math.cos(dt * 5.1) * shakePower * 1.2 * decay;
    shakeRot = Math.sin(dt * 3.1) * (shakePower * 0.05) * decay;
  }

  const bounce = impactBounce
    ? interpolate(f, [0, 4, 14], [1.18, 1.02, 1.0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })
    : 1.0;

  const baseScale = interpolate(f, [0, totalDur], [scaleFrom, scaleTo], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const totalScale = baseScale * transScale * bounce;

  const content = (
    <AbsoluteFill style={{ overflow: "hidden", opacity: alpha }}>
      <div
        style={{
          width: "100%",
          height: "100%",
          transform: `translate3d(${tx + shakeX}px, ${shakeY}px, 0) scale(${totalScale}) rotate(${rot + shakeRot}deg)`,
          transformOrigin: "50% 50%",
        }}
      >
        <OffthreadVideo src={staticFile(src)} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </div>
    </AbsoluteFill>
  );

  const inBlurWindow =
    (inMode !== "none" && f < TRANSITION_OVERLAP) ||
    (hasOverlapOut && f >= coreDuration);

  return inBlurWindow ? (
    <CameraMotionBlur shutterAngle={150} samples={6}>
      {content}
    </CameraMotionBlur>
  ) : (
    content
  );
};

/** 4-Frame RGB Chromatic Aberration Glitch Punch on Beat Drops / Impacts */
export const RGBSplitImpact: React.FC<{ duration?: number }> = ({ duration = 5 }) => {
  const f = useCurrentFrame();
  if (f < 0 || f >= duration) return null;
  const shift = interpolate(f, [0, duration], [24, 0], { extrapolateRight: "clamp" });
  const alpha = interpolate(f, [0, duration], [0.42, 0], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 85, opacity: alpha, mixBlendMode: "screen" }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          border: "14px solid rgba(255, 25, 45, 0.9)",
          transform: `translateX(${shift}px)`,
          boxShadow: "inset 0 0 80px rgba(255, 20, 40, 0.65)",
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          border: "14px solid rgba(0, 235, 255, 0.85)",
          transform: `translateX(${-shift}px)`,
          boxShadow: "inset 0 0 80px rgba(0, 220, 255, 0.50)",
        }}
      />
    </AbsoluteFill>
  );
};

/** Subtle 35mm Film Grain + Soft Vignette Gluing AI Video + 3D Renders into One Cinema Lens */
export const CinemaLensGlue: React.FC = () => {
  const f = useCurrentFrame();
  const seed = (f % 17) + 1;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 95 }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: "radial-gradient(ellipse at 50% 48%, transparent 56%, rgba(0,0,0,0.46) 100%)",
        }}
      />
      <svg width="1080" height="1920" style={{ position: "absolute", inset: 0, opacity: 0.038, mixBlendMode: "overlay" }}>
        <filter id={`vs-grain-${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves={2} seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="1080" height="1920" filter={`url(#vs-grain-${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};
