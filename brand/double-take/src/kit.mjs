// Double Take · drawing kit: every shape is original, drawn as SVG by code. Feet at y=0, up is negative.
export const INK = "#2E1B26", PALE = ["#FFEED8", "#DDBFD0", "#E9BFA6"];
export let SKIN = PALE[0], SKIN_SH = PALE[1], LID = PALE[2];
export const setSkin = (t = PALE) => { [SKIN, SKIN_SH, LID] = t; };
let uid = 0; const id = () => "i" + (++uid);
const f = n => Math.round(n * 10) / 10;
/** shade a hex colour towards a cool purple shadow (k>0) or light (k<0) */
export function mix(a, b, k) { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)); const A = h(a), B = h(b); return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, "0")).join(""); }
export const sh = (c, k = 0.38) => mix(c, "#3A1A55", k), hi = (c, k = 0.3) => mix(c, "#FFF3C8", k);
/** a painted part: shadow colour, a soft lit copy moved up-left, inner details (clipped), ink outline */
export function part(d, fill, { sw = 9, dx = -13, dy = -10, blur = 7, inner = "", shade, light = true, tf = "" } = {}) {
  const c = id();
  return `<g ${tf ? `transform="${tf}"` : ""}><clipPath id="${c}"><path d="${d}"/></clipPath><path d="${d}" fill="${shade ?? sh(fill)}"/><g clip-path="url(#${c})"><path d="${d}" transform="translate(${dx} ${dy})" fill="${fill}" filter="url(#b${blur})"/>${light ? `<path d="${d}" transform="translate(${dx * 4.2} ${dy * 4.6})" fill="${hi(fill)}" opacity=".26" filter="url(#b30)"/>` : ""}${inner}</g><path d="${d}" fill="none" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/></g>`;
}
export const line = (d, w = 5, c = INK, o = 1) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`;
export const ell = (x, y, rx, ry = rx) => `M${f(x - rx)} ${f(y)}A${f(rx)} ${f(ry)} 0 1 1 ${f(x + rx)} ${f(y)}A${f(rx)} ${f(ry)} 0 1 1 ${f(x - rx)} ${f(y)}Z`;
export const g = (tf, s) => `<g transform="${tf}">${s}</g>`;
/** a tube along a path; from/to in 0..1 of its length */
export function tube(d, w, col, { from = 0, to = 1, o = 4.5, cap = "butt", flat = false } = {}) {
  const dash = (a, b) => `pathLength="1" stroke-dasharray="0 ${f3(a)} ${f3(b - a)} 3"`, f3 = n => n.toFixed(3);
  const st = `fill="none" stroke-linecap="${cap}" stroke-linejoin="round"`, e = 0.022;
  return `<path d="${d}" ${st} stroke="${INK}" stroke-width="${w + o * 2}" ${dash(Math.max(0, from - e), Math.min(1, to + e))}/><path d="${d}" ${st} stroke="${flat ? sh(col, .12) : sh(col, .3)}" stroke-width="${w}" ${dash(from, to)}/><path d="${d}" ${st} stroke="${col}" stroke-width="${w * (flat ? .62 : .78)}" transform="translate(${flat ? 0 : -w * .06} ${flat ? 0 : -w * .06})" ${dash(from, to)}/>`;
}
/** hand: wrist at 0,0, fingers up (-y). type open | fist | point | grip | flat */
export function hand(x, y, rot, type = "fist", s = 1, flip = 1, skin = SKIN) {
  const F = { open: [[-30, -56], [-10, -72], [13, -70], [38, -36]], fist: [[25, -24]], point: [[-4, -80], [27, -26]], grip: [[24, -34]], pinch: [[-8, -56], [12, -52], [-27, -38]], flat: [[-13, -64], [2, -68], [17, -62], [32, -24]], thumb: [[2, -74]] }[type];
  const o = type === "open" || type === "flat" ? [0, -20] : [0, -18], r = type === "open" ? 21 : type === "flat" ? 20 : 25;
  const fw = type === "flat" ? 15 : 16;
  const L = (w, c) => F.map(p => `<path d="M${o[0] + p[0] * .15} ${o[1]}L${p[0]} ${p[1]}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`).join("");
  const knuckles = type === "fist" || type === "grip" || type === "point" || type === "thumb" ? line("M-14 -30q4 8 0 14M-3 -33q4 8 0 15M8 -32q4 8 0 14", 3.6) : line("M-6 -26q6 6 12 1", 3);
  return `<g transform="translate(${f(x)} ${f(y)}) rotate(${f(rot)}) scale(${s * flip} ${s})">${L(fw + 9, INK)}<circle cx="${o[0]}" cy="${o[1]}" r="${r + 4.5}" fill="${INK}"/>${L(fw, skin)}<circle cx="${o[0]}" cy="${o[1]}" r="${r}" fill="${skin}"/><path d="M-19 -9a21 21 0 0 0 38 0a25 25 0 0 1 -38 0Z" fill="${SKIN_SH}"/>${knuckles}</g>`;
}
/** arm: shoulder -> elbow -> wrist. opts sleeve colour/length, cuff */
export function arm([sx, sy], [ex, ey], [wx, wy], { w = 27, sleeve, sw = 44, sl = 0.5, cuff, hand: h = "fist", hs = 1, flip = 1, rot, stripes, under = "" }) {
  // curve passes through the elbow
  const cx = 2 * ex - (sx + wx) / 2, cy = 2 * ey - (sy + wy) / 2, d = `M${f(sx)} ${f(sy)}Q${f(cx)} ${f(cy)} ${f(wx)} ${f(wy)}`;
  const ang = rot ?? Math.atan2(wy - cy, wx - cx) * 180 / Math.PI + 90;
  let s = tube(d, w, SKIN);
  s = hand(wx, wy, ang, h, hs, flip) .replace(/^/, "") && s + hand(wx, wy, ang, h, hs, flip);
  if (sleeve) { s += tube(d, sw, sleeve, { to: sl });
    if (stripes) for (let a = 0.05; a < sl - 0.05; a += 0.13) s += `<path d="${d}" fill="none" stroke="${stripes}" stroke-width="${sw}" pathLength="1" stroke-dasharray="0 ${a} .065 3"/>`;
    if (cuff) s += tube(d, sw + 5, cuff, { from: sl - 0.07, to: sl, flat: true }); }
  return s;
}
/** big eye. lid 0 open .. 1 closed, la lid tilt, px/py look -1..1, pr pupil size */
export function eye(x, y, rx, ry, { lid = 0, low = 0, la = 0, px = 0, py = 0, pr = .55, iris = "#7A4A22", lidCol = LID, shut, veins } = {}) {
  if (shut) { const d = { happy: `M${x - rx} ${y + 8}Q${x} ${y - ry * .9} ${x + rx} ${y + 8}`, tight: `M${x - rx * shut2(shut)} ${y - ry * .45}L${x + rx * .7 * shut2(shut)} ${y}L${x - rx * shut2(shut)} ${y + ry * .45}` }[shut === "happy" ? "happy" : "tight"]; return line(d, 11); }
  const c = id(), R = Math.min(rx, ry) * pr, X = x + px * (rx - R * .8), Y = y + py * (ry - R * .8), top = y - ry + lid * 2 * ry, bot = y + ry - low * 2 * ry;
  return `<clipPath id="${c}"><path d="${ell(x, y, rx, ry)}"/></clipPath><path d="${ell(x, y, rx, ry)}" fill="#fff"/><g clip-path="url(#${c})"><path d="${ell(x, y + ry * .22, rx * 1.05, ry * 1.02)}" fill="none" stroke="#B9A9D6" stroke-width="${ry * .4}" opacity=".5" filter="url(#b7)"/>
  ${veins ? line(`M${x - rx} ${y - 10}l${rx * .4} 6l${rx * .15} -8M${x + rx} ${y + 12}l${-rx * .4} -4l-6 9M${x - rx * .7} ${y + ry * .7}l${rx * .3} ${-ry * .25}`, 3, "#E2574C") : ""}
  <circle cx="${f(X)}" cy="${f(Y)}" r="${f(R)}" fill="${iris}" stroke="${INK}" stroke-width="${f(R * .16)}"/><circle cx="${f(X)}" cy="${f(Y)}" r="${f(R * .62)}" fill="#1C0F18"/><circle cx="${f(X - R * .32)}" cy="${f(Y - R * .36)}" r="${f(R * .3)}" fill="#fff"/><circle cx="${f(X + R * .36)}" cy="${f(Y + R * .34)}" r="${f(R * .13)}" fill="#fff"/>
  ${lid ? `<g transform="rotate(${la} ${x} ${top})"><rect x="${x - rx * 2}" y="${top - ry * 3}" width="${rx * 4}" height="${ry * 3}" fill="${lidCol}"/><rect x="${x - rx * 2}" y="${top - 14}" width="${rx * 4}" height="14" fill="${sh(lidCol, .18)}"/>${line(`M${x - rx * 2} ${top}H${x + rx * 2}`, 9)}</g>` : ""}
  ${low ? `<rect x="${x - rx * 2}" y="${bot}" width="${rx * 4}" height="${ry * 3}" fill="${lidCol}"/>${line(`M${x - rx * 2} ${bot}H${x + rx * 2}`, 6)}` : ""}</g><path d="${ell(x, y, rx, ry)}" fill="none" stroke="${INK}" stroke-width="7.5"/>`;
}
const shut2 = s => s === "tightR" ? -1 : 1;
export function brow(x, y, w, t, ang, col, bend = 12) {
  return `<path transform="translate(${f(x)} ${f(y)}) rotate(${ang})" d="M${-w} ${t * .3}Q${-w * .2} ${-bend - t} ${w} ${-t * .15}Q${w * 1.06} ${t * .5} ${w * .8} ${t * .6}Q${-w * .1} ${-bend + t * .7} ${-w * .85} ${t * .95}Q${-w * 1.1} ${t * .9} ${-w} ${t * .3}Z" fill="${col}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>`;
}
const MD = "#5C1424", TNG = "#EE6A72", TTH = "#FFFDF4";
const mouthIn = (d, inner, sw = 7) => { const c = id(); return `<clipPath id="${c}"><path d="${d}"/></clipPath><path d="${d}" fill="${MD}"/><g clip-path="url(#${c})">${inner}</g><path d="${d}" fill="none" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/>`; };
/** 12 mouth shapes, centred on 0,0, about 100 wide */
export const MOUTHS = {
  smile: () => line("M-44 -8Q0 34 44 -8M-50 -13q6 1 10 8M50 -13q-6 1 -10 8", 8),
  bored: () => line("M-34 3Q0 -4 32 4M36 -3q4 6 -1 13", 8),
  smirk: () => mouthIn("M-36 8Q8 18 46 -22Q50 4 24 20Q-4 32 -36 8Z", `<path d="M-40 -4Q8 24 52 -26L52 -6Q10 28 -40 14Z" fill="${TTH}"/>`) + line("M46 -30q10 5 9 15", 6),
  grin: () => mouthIn("M-56 -16Q0 -4 56 -16Q52 38 0 40Q-52 38 -56 -16Z", `<path d="M-60 -24H60V14Q0 24 -60 14Z" fill="${TTH}"/><path d="M-30 46Q0 16 30 46Z" fill="${TNG}"/>` + line("M-28 -16V17M0 -14V20M28 -16V17", 3.5, "#C9B9C9") + line("M-60 15Q0 25 60 15", 4)),
  laugh: () => mouthIn("M-60 -22Q0 -8 60 -22Q62 58 0 64Q-62 58 -60 -22Z", `<path d="M-64 -34H64V-6Q0 8 -64 -6Z" fill="${TTH}"/><path d="${ell(4, 62, 40, 32)}" fill="${TNG}"/>` + line("M4 40v14", 4, "#C94656")),
  oh: () => mouthIn(ell(0, 4, 19, 24), `<path d="${ell(0, 26, 17, 13)}" fill="${TNG}"/>`),
  gasp: () => mouthIn("M-38 6Q-36 -34 0 -34Q36 -34 38 6Q38 46 0 46Q-38 46 -38 6Z", `<path d="M-26 -40H26V-16Q0 -10 -26 -16Z" fill="${TTH}"/><path d="${ell(0, 48, 32, 22)}" fill="${TNG}"/>`),
  scream: () => mouthIn("M-52 -40Q0 -62 52 -40Q66 40 58 86Q50 128 0 130Q-50 128 -58 86Q-66 40 -52 -40Z", `<path d="M-58 -66H58V-24Q0 -34 -58 -24Z" fill="${TTH}"/>${line("M-24 -52V-29M2 -56V-31M28 -52V-29", 3.5, "#C9B9C9")}<path d="M-11 -30Q0 14 11 -30Z" fill="${TNG}" stroke="${INK}" stroke-width="4"/><path d="${ell(0, 122, 48, 56)}" fill="${TNG}"/>${line("M0 80Q3 98 0 122", 5, "#C94656")}<path d="M-46 140V116Q0 126 46 116V140Z" fill="${TTH}"/>`, 8),
  wavy: () => line("M-46 6Q-34 -14 -22 4T2 4T26 4T46 0", 8),
  frown: () => line("M-42 18Q0 -24 42 18M-20 30q20 -7 40 0", 8),
  grit: () => mouthIn("M-54 -20Q0 -28 54 -20Q62 0 54 22Q0 30 -54 22Q-62 0 -54 -20Z", `<rect x="-70" y="-40" width="140" height="80" fill="${TTH}"/>` + line("M-70 1H70", 5) + line("M-34 -30V30M-12 -30V30M12 -30V30M34 -30V30", 4)),
  blep: () => line("M-42 -6Q0 18 42 -6", 8) + `<path d="M2 6Q4 42 22 42Q42 40 36 0Q18 10 2 6Z" fill="${TNG}" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>` + line("M20 10L22 26", 4, "#C94656"),
};
// ---- reactions
export const drop = (x, y, s = 1, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="M0 -30Q22 2 18 14A18 18 0 0 1 -18 14Q-22 2 0 -30Z" fill="#6FC8F5" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><path d="M-8 6Q-9 18 2 21" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g>`;
export const star = (x, y, s = 1, c = "#FFD94A") => `<path transform="translate(${x} ${y}) scale(${s})" d="M0 -34Q5 -6 34 0Q5 6 0 34Q-5 6 -34 0Q-5 -6 0 -34Z" fill="${c}" stroke="${INK}" stroke-width="${6 / Math.max(.6, s)}" stroke-linejoin="round"/>`;
export const steam = (x, y, dir = 1, s = 1) => `<g transform="translate(${x} ${y}) scale(${s * dir} ${s})"><path d="M0 8L22 -4Q26 -30 52 -24Q68 -52 96 -34Q124 -36 118 -6Q134 18 106 28Q92 46 68 32Q42 42 34 20L2 16Z" fill="#FBF7FF" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><path d="M50 14Q64 22 78 14M80 -14Q92 -18 100 -6" stroke="#B9A9D6" stroke-width="6" fill="none" stroke-linecap="round"/></g>`;
/** spiky impact shape behind a shocked character */
export function burst(x, y, r1, r2, n, col, seed = 1, sy = 1) { let d = "", R = seed; const rnd = () => (R = (R * 16807) % 2147483647) / 2147483647; for (let i = 0; i < n * 2; i++) { const a = i / (n * 2) * Math.PI * 2 - Math.PI / 2 + (rnd() - .5) * .05, r = i % 2 ? r2 * (.94 + rnd() * .1) : r1 * (.86 + rnd() * .24); d += (i ? "L" : "M") + f(x + Math.cos(a) * r) + " " + f(y + Math.sin(a) * r * sy); } return `<path d="${d}Z" fill="${col}"/>`; }
export const defs = [3, 7, 16, 30].map(b => `<filter id="b${b}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="${b === 3 ? 3 : b * .75}"/></filter>`).join("");
/** head skin with flush: colour rises from the chin (or forehead) */
export function flushInner(col, k, y0, y1) { const i = id(); return `<linearGradient id="${i}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="${y0}" y2="${y1}"><stop offset="0" stop-color="${col}" stop-opacity="${k}"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient><rect x="-600" y="-1200" width="1200" height="2000" fill="url(#${i})"/>`; }
export const cheeks = (x, y, r, k = .5, d = 1) => [-1, 1].map(s => `<ellipse cx="${x + s * d}" cy="${y}" rx="${r}" ry="${r * .62}" fill="#F2766B" opacity="${k}" filter="url(#b7)"/>`).join("");
