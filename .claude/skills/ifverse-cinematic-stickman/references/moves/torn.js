/* Torn-paper wipe and torn split screen for a 2D canvas. drawOld/drawNew/drawLeft/drawRight(ctx) paint a full frame.
   Same inputs give the same pixels (no Math.random), so frame-by-frame rendering is safe. */
function tornEdge(x, H) {                       // jagged line top to bottom around x
  const pts = [], n = 40, amp = H * 0.008;
  for (let i = 0; i <= n; i++) {
    const j = Math.sin(i * 12.9898) * 43758.5453;
    pts.push([x + ((j - Math.floor(j)) * 2 - 1) * amp, (i / n) * H]);
  }
  return pts;
}
function tornPaint(ctx, x, W, H, drawLeft, drawRight) {
  const e = tornEdge(x, H);
  drawRight(ctx);
  ctx.save(); ctx.beginPath(); ctx.moveTo(-W, 0);
  for (const [px, py] of e) ctx.lineTo(px, py);
  ctx.lineTo(-W, H); ctx.closePath(); ctx.clip(); drawLeft(ctx); ctx.restore();
  ctx.save(); ctx.beginPath(); e.forEach(([px, py], i) => i ? ctx.lineTo(px, py) : ctx.moveTo(px, py));
  ctx.strokeStyle = '#0b0b10'; ctx.lineWidth = Math.max(2, W * 0.005); ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore();
}
/* t = seconds since the wipe began. The new picture comes in from the LEFT in 0.25 s. */
function tornWipe(ctx, t, W, H, drawOld, drawNew, dur = 0.25) {
  const p = Math.min(1, Math.max(0, t / dur)), pad = H * 0.02;
  if (p <= 0) return drawOld(ctx);
  if (p >= 1) return drawNew(ctx);
  tornPaint(ctx, -pad + p * (W + 2 * pad), W, H, drawNew, drawOld);
}
/* Split screen: gain on the left, cost on the right. Cut into it, hold about 1.2 s, cut out.
   Each side paints a FULL frame and is clipped at the middle, so compose its subject inside its own half. */
function tornSplit(ctx, W, H, drawLeft, drawRight) { tornPaint(ctx, W / 2, W, H, drawLeft, drawRight); }
