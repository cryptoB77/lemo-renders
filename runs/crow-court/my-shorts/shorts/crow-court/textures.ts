// Crow court · PAINTED SURFACES drawn by code (deterministic): sandstone blocks, paving slabs, cloth, signs. Box projection: metres = side of one repeat.
import * as THREE from "three";
export const rnd = (s: number) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
export const cv = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return [c, c.getContext("2d")!] as const; };
export const tex = (c: HTMLCanvasElement, wrap = false) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (wrap) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
const css = (c: THREE.Color, a = 1) => { const k = c.clone().convertLinearToSRGB(); return `rgba(${Math.round(k.r * 255)},${Math.round(k.g * 255)},${Math.round(k.b * 255)},${a})`; };
/** projects the texture on the three axes by the dominant normal */
export const boxProject = (m: THREE.MeshStandardMaterial, metres: number, key: string) => { const U = { uScale: { value: 1 / metres } };
  m.onBeforeCompile = (sh) => { Object.assign(sh.uniforms, U); sh.vertexShader = "uniform float uScale;\n" + sh.vertexShader.replace("#include <uv_vertex>", `#include <uv_vertex>
    { vec3 an = abs(normal); vec2 q = an.x > an.y && an.x > an.z ? position.zy : (an.y > an.z ? position.xz : position.xy); vMapUv = q * uScale; }`); };
  m.customProgramCacheKey = () => key; return m; };
/** stone in courses (blocks) or big slabs: soft brush tones inside each stone, a light upper lip, a dark wobbly joint, here and there a crack */
export const stoneTex = (o: { base: string; rows: number; cols: number; joint?: string; seed?: number; vary?: number; px?: number; slab?: boolean }) => {
  const W = o.px ?? 1024, R = rnd((o.seed ?? 5) * 7919), [c, g] = cv(W, W), base = new THREE.Color(o.base), joint = o.joint ?? css(base.clone().multiplyScalar(0.36)), h = W / o.rows, v = o.vary ?? 0.1;
  g.fillStyle = joint; g.fillRect(0, 0, W, W);
  for (let r = 0; r < o.rows; r++) { const cuts: number[] = []; let x = (r % 2) * (W / o.cols / 2); const off = x; for (let i = 0; i < o.cols; i++) { cuts.push(x); x += W / o.cols; } for (let i = 1; i < cuts.length; i++) cuts[i] += (R() - 0.5) * (W / o.cols) * 0.35; cuts.push(off + W);
    for (let i = 0; i < o.cols; i++) { const x0 = cuts[i], x1 = cuts[i + 1], j = Math.max(2, W / 290), hs = { h: 0, s: 0, l: 0 }; base.getHSL(hs);
      const col = base.clone().setHSL(hs.h + (R() - 0.5) * 0.018, Math.min(1, hs.s * (0.92 + 0.2 * R())), hs.l * (1 + (R() - 0.5) * 2 * v)), s1 = R(), s2 = R(), s3 = R(), strokes = Array.from({ length: 9 }, () => [R(), R(), R(), R()]), crack = R() < 0.22, chip = R() < 0.3;
      for (const dx of [0, -W, W]) { if (x1 + dx < 0 || x0 + dx > W) continue; const X = x0 + dx + j, Y = r * h + j, w = x1 - x0 - 2 * j, H = h - 2 * j, q = Math.min(H * 0.13, w * 0.09);
        g.save(); g.beginPath(); g.moveTo(X + q, Y); g.lineTo(X + w - q * s1 * 1.3, Y + H * 0.02 * s2); g.quadraticCurveTo(X + w, Y, X + w, Y + q); g.lineTo(X + w - 2 * s3, Y + H - q); g.quadraticCurveTo(X + w, Y + H, X + w - q, Y + H); g.lineTo(X + q * s2, Y + H - 2 * s1); g.quadraticCurveTo(X, Y + H, X, Y + H - q); g.lineTo(X + 2 * s2, Y + q); g.quadraticCurveTo(X, Y, X + q, Y); g.closePath(); g.fillStyle = css(col); g.fill(); g.clip();
        for (const [a, b, e, f] of strokes) { g.strokeStyle = e > 0.5 ? css(col.clone().lerp(new THREE.Color("#fff1cf"), 0.5), 0.2) : css(col.clone().multiplyScalar(0.7), 0.17); g.lineWidth = H * (0.08 + 0.16 * f); g.lineCap = "round"; g.beginPath(); const sx = X + w * a * 0.8, sy = Y + H * b; g.moveTo(sx, sy); g.quadraticCurveTo(sx + w * 0.2, sy + H * 0.1 * (e - 0.5), sx + w * (0.25 + 0.4 * f), sy + H * 0.05); g.stroke(); }
        g.strokeStyle = css(col.clone().lerp(new THREE.Color("#fff6dc"), 0.65), 0.75); g.lineWidth = Math.max(2, H * 0.05); g.beginPath(); g.moveTo(X + q, Y + 2); g.lineTo(X + w - q, Y + 2); g.stroke();
        g.strokeStyle = css(col.clone().multiplyScalar(0.55), 0.45); g.lineWidth = Math.max(2, H * 0.06); g.beginPath(); g.moveTo(X + q, Y + H - 2); g.lineTo(X + w - q, Y + H - 2); g.lineTo(X + w - 2, Y + q); g.stroke();
        g.strokeStyle = css(col.clone().multiplyScalar(0.42), 0.7); g.lineWidth = Math.max(1.5, W / 480);
        if (crack) { g.beginPath(); g.moveTo(X + w * (0.2 + 0.5 * s1), Y); g.lineTo(X + w * (0.3 + 0.4 * s2), Y + H * 0.3); g.lineTo(X + w * (0.24 + 0.5 * s1), Y + H * (0.5 + 0.2 * s3)); g.stroke(); }
        if (chip) { g.beginPath(); g.moveTo(X + w * s2 * 0.8, Y + H * 0.7); g.lineTo(X + w * (s2 * 0.8 + 0.07), Y + H * 0.66); g.moveTo(X + w * s3 * 0.8, Y + H * 0.3); g.lineTo(X + w * (s3 * 0.8 + 0.05), Y + H * 0.33); g.stroke(); }
        g.restore(); } } }
  return tex(c, true); };
export const stoneMat = (o: Parameters<typeof stoneTex>[0] & { metres: number; rough?: number }) => boxProject(new THREE.MeshStandardMaterial({ map: stoneTex(o), roughness: o.rough ?? 0.92 }), o.metres, "ccstone");
/** the same stone on a round tower: the mesh UVs, repeated */
export const stoneRound = (o: Parameters<typeof stoneTex>[0], u: number, v: number) => { const t = stoneTex(o); t.repeat.set(u, v); return new THREE.MeshStandardMaterial({ map: t, roughness: 0.92 }); };
export const FONT = { sign: "CCSign" };
/** a word carved and gilded: dark inner edge, gold face, light upper lip */
export const signTex = (text: string, o: { w: number; h: number; size: number; bg?: string; ink?: string; edge?: string; font?: string; frame?: string; lines?: string[]; gap?: number }) => { const [c, g] = cv(o.w, o.h); if (o.bg) { g.fillStyle = o.bg; g.fillRect(0, 0, o.w, o.h); }
  if (o.frame) { g.strokeStyle = o.frame; g.lineWidth = o.h * 0.05; g.strokeRect(o.h * 0.07, o.h * 0.07, o.w - o.h * 0.14, o.h - o.h * 0.14); }
  g.font = `${o.size}px ${o.font ?? FONT.sign}`; g.textAlign = "center"; g.textBaseline = "middle"; const L = o.lines ?? [text];
  L.forEach((s, i) => { const y = o.h / 2 + (i - (L.length - 1) / 2) * (o.gap ?? o.size * 1.05) + o.size * 0.04, x = o.w / 2; if (o.edge) { g.fillStyle = o.edge; g.fillText(s, x + o.size * 0.05, y + o.size * 0.06); g.fillText(s, x + o.size * 0.025, y + o.size * 0.03); g.fillStyle = "#fff0b0"; g.fillText(s, x - o.size * 0.018, y - o.size * 0.022); } g.fillStyle = o.ink ?? "#E9B23A"; g.fillText(s, x, y); });
  const t = tex(c); return t; };
export const paintTex = (w: number, h: number, f: (g: CanvasRenderingContext2D, w: number, h: number) => void, wrap = false) => { const [c, g] = cv(w, h); f(g, w, h); return tex(c, wrap); };
