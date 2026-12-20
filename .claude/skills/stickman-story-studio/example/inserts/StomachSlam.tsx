// "The Man With a Window in His Stomach": 200+ EXPERIMENTS insert (Gesmak). Built from the Shotcraft score-slam card
// (slam-entrance-moves, B), re-skinned to the film: chalk slate on the trading-post plank wall, chalk white, Alexis red,
// Beaumont gold, engine ink #241726, DejaVu Sans Bold (the film's board font). 9:16, 52 frames = film frames 798-849.
// Voice: "Over"(0) "two"(11) "hundred"(22) "experiments"(32). Slam lands on "two", count ends by "hundred", tag on "experiments".
// Pure function of the frame (no Math.random / Date).
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { EASE, bezier, mix, ramp } from './_fixtures/Polish';
import { alpha, springAt } from './_fixtures/Look';

export const STOMACH_SLAM_DURATION = 52;
const IMPACT = 11, COUNT0 = 11, COUNT_N = 16, PLUS = 28, TAG = 31;
const SLATE = '#2E3538', SLATE_D = '#20262A', CHALK = '#F4F1E8', RED = '#D2402F', GOLD = '#E8C45A', INK = '#241726', WOOD = '#8A5A3A', WOOD_D = '#6E4529';
const F = '"DejaVu Sans", Arial, sans-serif';
const CW = 900, CH = 620, CX = 540, CY = 720;
const EASE_IN_QUAD = bezier(0.55, 0.085, 0.68, 0.53);
const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const SPARKS = Array.from({ length: 16 }, (_, i) => ({ ang: (i / 16) * Math.PI * 2 + (rnd(i + 61) - 0.5) * 0.4, dist: 330 + rnd(i + 71) * 260, len: 40 + rnd(i + 81) * 50 }));
const DUST = Array.from({ length: 22 }, (_, i) => ({ ang: rnd(i + 5) * Math.PI * 2, dist: 200 + rnd(i + 9) * 380, r: 6 + rnd(i + 13) * 14 }));

export const StomachSlam: React.FC = () => {
  const frame = useCurrentFrame();
  // card: hovers in front of the lens, ease-in drop, spring settle
  const drop = ramp(frame, 3, IMPACT - 3, EASE_IN_QUAD);
  const settle = springAt(frame, IMPACT, { damping: 14, stiffness: 260 });
  const scale = frame < IMPACT ? mix(1.6, 0.965, drop) : mix(0.965, 1, settle);
  const rot = frame < IMPACT ? mix(-5, 0, drop) : 0;
  const dy = frame < IMPACT ? mix(-50, 0, drop) : 0;
  const height01 = Math.min(1, Math.max(0, (scale - 1) / 0.6));
  let shakeX = 0, shakeY = 0;
  if (frame >= IMPACT && frame < IMPACT + 5) { const t = frame - IMPACT; const amp = 18 * Math.exp(-t * 0.85); shakeX = amp * 0.4 * (rnd(frame * 7 + 1) * 2 - 1); shakeY = amp * (t === 0 ? 1 : rnd(frame * 13 + 2) * 2 - 1); }
  const flash = frame >= IMPACT && frame < IMPACT + 2 ? [0.16, 0.06][frame - IMPACT] : 0;
  const ringT = ramp(frame, IMPACT, 16, EASE.snappy), ringLin = ramp(frame, IMPACT, 16, EASE.linear), ringOn = frame >= IMPACT && frame < IMPACT + 16;
  const ringD = mix(160, 1500, ringT), ringOp = ringLin < 0.6 ? mix(1, 0.65, ringLin / 0.6) : mix(0.65, 0, (ringLin - 0.6) / 0.4), ringW = mix(9, 1.5, ringT);
  const spT = ramp(frame, IMPACT, 10, bezier(0.1, 0.9, 0.2, 1)), spLin = ramp(frame, IMPACT, 10, EASE.linear), spOn = frame >= IMPACT && frame < IMPACT + 10;
  const dT = ramp(frame, IMPACT, 26, EASE.out), dLin = ramp(frame, IMPACT, 26, EASE.linear), dOn = frame >= IMPACT && frame < IMPACT + 26;
  // count-up 0 -> 200, then the "+" pops, then the EXPERIMENTS tag
  const cnt = Math.round(200 * ramp(frame, COUNT0, COUNT_N, EASE.out));
  const tick = frame >= COUNT0 && frame <= COUNT0 + COUNT_N ? 1 + 0.05 * Math.abs(Math.sin(frame * 1.9)) : 1;
  const plus = frame < PLUS ? 0 : springAt(frame, PLUS, { damping: 11, stiffness: 320 });
  const tag = ramp(frame, TAG, 8, EASE.snappy);
  const underline = ramp(frame, TAG + 3, 10, EASE.snappy);
  const tallies = Math.min(40, Math.max(0, Math.floor((frame - IMPACT) * 1.6)));
  const title = ramp(frame, 0, 8, EASE.snappy);
  const push = 1 + 0.05 * (frame / 52);
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: WOOD }}>
      <div style={{ position: 'absolute', inset: -40, transform: `translate(${shakeX.toFixed(2)}px, ${shakeY.toFixed(2)}px) scale(${push.toFixed(4)})` }}>
        {/* plank wall */}
        {Array.from({ length: 13 }).map((_, i) => (
          <div key={'pl' + i} style={{ position: 'absolute', left: 0, right: 0, top: i * 160, height: 156, background: i % 2 ? WOOD : '#94643F', borderBottom: `6px solid ${WOOD_D}` }} />
        ))}
        <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse 70% 55% at 50% 40%, rgba(255,220,160,0.18), rgba(30,15,20,0.45))' }} />
        {/* title, inside the 8-62% text band */}
        <div style={{ position: 'absolute', left: 0, width: 1160, top: 230, textAlign: 'center', font: `bold 60px ${F}`, color: CHALK, WebkitTextStroke: `10px ${INK}`, paintOrder: 'stroke fill', opacity: title, transform: `translateY(${mix(-30, 0, title).toFixed(1)}px)` }}>ON ONE MAN'S STOMACH</div>
        {ringOn && (<>
          <div style={{ position: 'absolute', left: CX + 40 - ringD / 2, top: CY - ringD / 2, width: ringD, height: ringD, borderRadius: '50%', opacity: ringOp, boxShadow: `0 0 ${(30 + ringT * 40).toFixed(0)}px ${(6 + ringT * 8).toFixed(0)}px ${alpha(GOLD, 0.45)}` }} />
          <div style={{ position: 'absolute', left: CX + 40 - ringD / 2, top: CY - ringD / 2, width: ringD, height: ringD, borderRadius: '50%', opacity: ringOp, border: `${ringW.toFixed(2)}px solid ${alpha(CHALK, 0.95)}`, boxSizing: 'border-box' }} />
        </>)}
        {spOn && SPARKS.map((s, i) => { const r = 200 + s.dist * spT; const len = s.len * (1 - spLin) + 6;
          return <div key={'s' + i} style={{ position: 'absolute', left: CX + 40 + Math.cos(s.ang) * r - len / 2, top: CY + Math.sin(s.ang) * r * 0.85 - 2, width: len, height: 5, borderRadius: 3, background: CHALK, transform: `rotate(${((s.ang * 180) / Math.PI).toFixed(1)}deg)`, opacity: 1 - spLin, boxShadow: `0 0 10px ${alpha(GOLD, 0.9)}` }} />; })}
        {/* slate card */}
        <div style={{ position: 'absolute', left: CX + 40 - CW / 2, top: CY - CH / 2, width: CW, height: CH, borderRadius: 26, background: SLATE, border: `14px solid ${INK}`, boxSizing: 'border-box',
          boxShadow: `0 ${(8 + height01 * 20).toFixed(0)}px ${(20 + height01 * 40).toFixed(0)}px ${alpha('#000', 0.5)}, inset 0 0 60px ${alpha('#000', 0.35)}`,
          transform: `translateY(${(dy + 6 * Math.sin(frame / 9)).toFixed(2)}px) rotate(${rot.toFixed(3)}deg) scale(${scale.toFixed(4)})`, filter: height01 > 0.05 ? `blur(${(height01 * 9).toFixed(2)}px)` : undefined }}>
          <div style={{ position: 'absolute', inset: 18, borderRadius: 12, border: `4px solid ${alpha(CHALK, 0.12)}` }} />
          <div style={{ position: 'absolute', left: 0, right: 0, top: 40, display: 'flex', justifyContent: 'center', alignItems: 'baseline', paddingRight: 120, font: `bold 250px/1 ${F}`, color: CHALK, letterSpacing: '-0.03em', transform: `scale(${tick.toFixed(4)})` }}>
            <span style={{ position: 'relative' }}>{cnt}
              <span style={{ position: 'absolute', left: '100%', top: 0, color: GOLD, display: 'inline-block', transform: `scale(${plus.toFixed(4)})`, marginLeft: 4 }}>+</span></span>
          </div>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 305, display: 'flex', justifyContent: 'center' }}>
            <div style={{ width: 520, height: 10, borderRadius: 5, background: RED, transformOrigin: '0 50%', transform: `scaleX(${underline.toFixed(4)})` }} />
          </div>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 340, display: 'flex', justifyContent: 'center', height: 110, overflow: 'hidden' }}>
            <div style={{ height: 96, padding: '0 38px', borderRadius: 48, background: RED, color: CHALK, display: 'flex', alignItems: 'center', font: `bold 64px ${F}`, border: `6px solid ${INK}`, transform: `translateY(${mix(110, 0, tag).toFixed(2)}px)` }}>EXPERIMENTS</div>
          </div>
          {/* chalk tally marks drawing on */}
          {Array.from({ length: tallies }).map((_, i) => { const g = Math.floor(i / 5), k = i % 5; const gx = 80 + g * 92;
            return k < 4
              ? <div key={'t' + i} style={{ position: 'absolute', left: gx + k * 15, top: 486, width: 7, height: 64, borderRadius: 4, background: alpha(CHALK, 0.85), transform: `rotate(${(rnd(i) * 6 - 3).toFixed(1)}deg)` }} />
              : <div key={'t' + i} style={{ position: 'absolute', left: gx - 12, top: 514, width: 80, height: 7, borderRadius: 4, background: alpha(CHALK, 0.85), transform: 'rotate(-28deg)' }} />; })}
        </div>
        {/* chalk dust from the slam, then a slow drift so the hold never freezes */}
        {DUST.map((d, i) => { const r = d.r * (dOn ? 1 - 0.5 * dLin : 0.5); const t = dOn ? dT : 1;
          const x = CX + 40 + Math.cos(d.ang) * (260 + d.dist * t) + 10 * Math.sin((frame + i * 11) / 7);
          const y = CY + Math.sin(d.ang) * (180 + d.dist * 0.6 * t) - frame * (0.6 + rnd(i) * 0.8);
          return <div key={'d' + i} style={{ position: 'absolute', left: x, top: y, width: r, height: r, borderRadius: r, background: CHALK, opacity: frame < IMPACT ? 0 : dOn ? 0.75 * (1 - 0.6 * dLin) : 0.3 }} />; })}
      </div>
      {flash > 0 && <div style={{ position: 'absolute', inset: 0, background: '#ffffff', opacity: flash, mixBlendMode: 'screen' }} />}
    </AbsoluteFill>
  );
};
