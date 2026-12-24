// Builds step2b: the city banner in the sun-and-rays layout (two blur strengths) and the four logo badges.
// usage: node brand2.mjs <folder with Sprites and Logo> <out folder> [final]   (final = step2c: clearer buildings, two splashes, the chosen logo)
import { readFileSync, readdirSync } from "fs"; import { shot } from "./render.mjs"; import * as S from "./scenery.mjs";
const [, , dir, out, mode] = process.argv, { INK, path, line, curve, lg, water, drop, burst, rays, rnd, poly } = S;
const load = c => Object.fromEntries(readdirSync(`${dir}/${c}`).filter(f => f.endsWith(".png")).map(f => [+f.match(/(\d+)\.png$/)[1], `data:image/png;base64,${readFileSync(`${dir}/${c}/${f}`).toString("base64")}`]));
const SP = load("Sprites"), LO = load("Logo"), HEAD = { 4: [891, 911, 1], 5: [891, 880, 280], 6: [852, 900, 280], 10: [926, 768, 324], 11: [900, 486, 396], 12: [900, 955, 1] };
const spr = (i, x, y, w, rot = 0) => { const [hx, hy, hw] = HEAD[i]; return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${w / hw}) translate(${-hx} ${-hy})"><image href="${SP[i]}" width="1800" height="1800"/></g>`; };
const T = (x, y, s, z, font, fill, sw = 0) => `<text x="${x}" y="${y}" text-anchor="middle" font-family="${font}" font-size="${z}" fill="${fill}" ${sw ? `stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round" paint-order="stroke"` : ""}>${s}</text>`;
const title = (x, y, s) => [["DOUBLE", 0, s, "#FFF6DF"], ["TAKE", s, s * 1.06, "#FF9A2E"]].map(([t, dy, z, c]) => Array.from({ length: 7 }, (_, k) => T(x + k * 1.6, y + dy + 14 - k * 2, t, z, "Dela", INK, z * 0.17)).join("") + T(x, y + dy, t, z, "Dela", c, z * 0.13)).join("");
const defs = (blur, near = blur * 0.45) => `<defs>${lg("wat", [[0, "#C9F1FF"], [0.45, "#5CC3F0"], [1, "#2B86D2"]])}${lg("sky", [[0, "#3FA6BF"], [0.55, "#A9DCD3"], [0.8, "#FBEFCB"]])}${lg("walk", [[0, "#EADCC0"], [1, "#D9C5A0"]])}${lg("road", [[0, "#9AA5AC"], [1, "#7C8790"]])}<radialGradient id="sun"><stop offset="0" stop-color="#FFF9DF"/><stop offset="0.72" stop-color="#FFEFB0"/><stop offset="1" stop-color="#FFE08A"/></radialGradient><filter id="far" x="-5%" y="-20%" width="110%" height="140%"><feGaussianBlur stdDeviation="${blur}"/></filter><filter id="near" x="-5%" y="-20%" width="110%" height="140%"><feGaussianBlur stdDeviation="${near}"/></filter><filter id="pale" color-interpolation-filters="sRGB"><feColorMatrix values="0.45 0 0 0 0.5  0 0.45 0 0 0.5  0 0 0.45 0 0.47  0 0 0 1 0"/></filter><filter id="stick" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur in="SourceAlpha" stdDeviation="14"/><feComponentTransfer result="a"><feFuncA type="linear" slope="30" intercept="-1.6"/></feComponentTransfer><feFlood flood-color="#FFF6DF"/><feComposite in2="a" operator="in" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>`;
const svg = (w, h, b, blur = 10, near) => `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${defs(blur, near)}${b}</svg>`;
const shadow = (x, y, rx, ry = 18) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="#4a293b" opacity="0.3"/>`;
const cloud = (x, y, k) => `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-150 30C-190 30 -190 -30 -140 -30C-140 -80 -60 -90 -40 -55C-10 -105 80 -90 80 -40C130 -60 170 -10 140 20C130 35 100 30 100 30Z" fill="#FFFDF4" opacity="0.8"/></g>`;

/** cartoon splash: a bubbly heap of foam (ink outline round the whole) and loose drops flying away from the middle */
function splash(cx, cy, puffs, drops) {
  const layer = (g, col, dx = 0, dy = 0) => puffs.map(([x, y, r]) => `<circle cx="${cx + x + dx}" cy="${cy + y + dy}" r="${Math.max(0, r + g)}" fill="${col}"/>`).join("");
  return layer(8, INK) + layer(0, "#4DB3EA") + layer(-9, "#8AD6F7", -5, -7) + layer(-26, "#D6F3FE", -9, -13) + drops.map(([a, l, r]) => drop(cx + Math.cos(a) * l, cy + Math.sin(a) * l, r, (a * 180) / Math.PI + 90)).join("");
}

/** pointed splash: foam at his back, uneven curved tongues of water shooting out of it, drops beyond the tips. tongues: angle, length, base width, bend */
function spikes(cx, cy, puffs, tongues, drops) {
  const f = (v) => v.toFixed(1), p = (a, l) => [cx + Math.cos(a) * l, cy + Math.sin(a) * l];
  // each tongue is one curved ribbon that narrows to a round tip
  const T1 = (g, col, k, w) => tongues.map(([a, l, b, c]) => { const N = 14, L = [], R = []; for (let t = 0; t <= N; t++) { const v = t / N, u = v * k, d = 60 + (l - 60) * u, A = a + c * u * u, q = p(A, d), h = (b * w * (1 - v) ** 1.25 + 9 * Math.min(1, w + 0.1)), n = [-Math.sin(A), Math.cos(A)]; L.push(`${f(q[0] - n[0] * h)} ${f(q[1] - n[1] * h)}`); R.unshift(`${f(q[0] + n[0] * h)} ${f(q[1] + n[1] * h)}`); } const e = p(a + c * k * k, 60 + (l - 60) * k); return `<path d="M${L.concat(R).join("L")}Z" fill="${col}" stroke="${col}" stroke-width="${2 * g}" stroke-linejoin="round"/><circle cx="${f(e[0])}" cy="${f(e[1])}" r="${9 * Math.min(1, w + 0.1) + g}" fill="${col}"/>`; }).join("");
  const C = (g, col, dx = 0, dy = 0) => puffs.map(([x, y, q]) => `<circle cx="${cx + x + dx}" cy="${cy + y + dy}" r="${Math.max(0, q + g)}" fill="${col}"/>`).join("");
  return T1(8, INK, 1, 1) + C(8, INK) + T1(0, "#4DB3EA", 1, 1) + C(0, "#4DB3EA") + T1(0, "#8AD6F7", 0.86, 0.66) + C(-9, "#8AD6F7", -5, -7) + T1(0, "#D6F3FE", 0.66, 0.34) + C(-26, "#D6F3FE", -9, -13) + drops.map(([a, l, q]) => drop(...p(a, l), q, (a * 180) / Math.PI + 90)).join("");
}

function city(kind = "round") {
  const cx = 1332, gy = 1092, fin = mode === "final"; let b = `<rect width="2560" height="1440" fill="url(#sky)"/>` + rays(cx, 720, 22, 2300, "#FFF6D0", 0.34) + `<g filter="url(#near)">${cloud(330, 250, 1.1) + cloud(2230, 220, 1.2) + cloud(860, 130, 0.7) + cloud(1810, 110, 0.65)}</g>` + `<circle cx="${cx}" cy="716" r="372" fill="url(#sun)" stroke="#FFFBEA" stroke-width="14"/>`;
  // far: a few low, pale, out-of-focus houses, no outlines
  const h = (x, w, top, c, win) => `<rect x="${x}" y="${top}" width="${w}" height="${gy - top + 40}" fill="${c}"/><rect x="${x + w * 0.78}" y="${top}" width="${w * 0.22}" height="${gy - top + 40}" fill="#8FA3A6" opacity="0.28"/>` + (fin ? `<rect x="${x - 8}" y="${top - 12}" width="${w + 16}" height="22" fill="#9E9A94" opacity="0.55"/>` : "") + win.map(([a, y]) => `<rect x="${x + a * w}" y="${y}" width="46" height="66" rx="8" fill="#FFF3CF" ${fin ? `stroke="#A89C8E" stroke-opacity="0.6" stroke-width="5"` : ""}/>${fin ? `<path d="M${x + a * w + 23} ${y}v66M${x + a * w} ${y + 33}h46" stroke="#A89C8E" stroke-opacity="0.5" stroke-width="4"/>` : ""}`).join("");
  b += `<g filter="url(#far)">` + h(-60, 300, 800, "#DDB9A4", [[0.32, 860], [0.58, 860]]) + h(250, 230, 900, "#E6D3A6", [[0.36, 955]]) + h(490, 270, 850, "#B4CDC4", [[0.24, 910], [0.56, 910]]) + h(770, 180, 950, "#DDBFAE", []) + h(1790, 190, 940, "#E6D3A6", []) + h(1990, 260, 855, "#B7C8D2", [[0.24, 915], [0.55, 915]]) + h(2260, 340, 795, "#DDB9A4", [[0.22, 860], [0.5, 860]]) + `</g>`;
  b += `<g filter="url(#near)"><rect x="-40" y="${gy}" width="2640" height="230" fill="url(#walk)"/><rect x="-40" y="${gy + 214}" width="2640" height="20" fill="#C4B08B"/><rect x="-40" y="${gy + 234}" width="2640" height="160" fill="url(#road)"/></g>`;
  // the jet and the splash behind Haru
  const H = 1668, nx = H + 62, ny = 888, ix = 2030, iy = 910;
  b += shadow(735, 1212, 92) + shadow(905, 1222, 96) + shadow(H, 1222, 92) + shadow(2080, 1262, 170, 22);
  if (kind === "pointed") b += spikes(ix + 20, iy - 70, [[-110, -60, 42], [-30, -118, 62], [66, -92, 74], [104, -22, 60], [20, -30, 100]], [[-1.5, 345, 40, -0.2], [-1.22, 268, 34, -0.1], [-0.98, 392, 52, -0.12], [-0.72, 286, 34, 0.08], [-0.5, 410, 54, 0.16], [-0.2, 356, 46, 0.14]], [[-1.9, 330, 13], [-1.44, 372, 16], [-1.25, 330, 12], [-0.86, 372, 20], [-0.68, 430, 13], [-0.5, 345, 12], [-0.2, 420, 18], [0.02, 418, 14]]);
  else b += splash(ix + 20, iy - 40, [[-150, -96, 44], [-96, -190, 40], [-20, -236, 52], [66, -214, 64], [142, -150, 70], [190, -62, 62], [196, 32, 56], [140, 96, 50], [40, -90, 120], [60, 0, 120]], [[-1.9, 345, 17], [-1.52, 330, 14], [-1.2, 368, 21], [-0.92, 318, 15], [-0.7, 372, 24], [-0.42, 322, 16], [-0.2, 366, 20], [0.08, 318, 15], [0.3, 352, 19]]);
  b += water(`M${nx} ${ny - 36}C${nx + 70} ${ny - 58} 1880 ${ny - 60} ${ix} ${iy - 74}V${iy + 74}C1880 ${ny + 76} ${nx + 70} ${ny + 58} ${nx} ${ny + 36}Z`, [`M${nx + 24} ${ny - 24}C${nx + 70} ${ny - 34} ${nx + 110} ${ny - 36} ${nx + 160} ${ny - 34}`, `M${nx + 50} ${ny + 4}H${nx + 130}`, `M${nx + 24} ${ny + 30}C${nx + 60} ${ny + 38} ${nx + 90} ${ny + 42} ${nx + 134} ${ny + 44}`]);
  b += [[22, 80, 112], [70, 106, 84]].map(([x, y, l]) => line(`M${nx + x} ${ny + y}h${l}`, "#FFFFFF", 15) + line(`M${nx + x} ${ny + y}h${l}`, INK, 6)).join("");
  b += spr(11, 1928, 690, 204, -25);
  b += drop(1822, 640, 14, -40) + drop(1790, 700, 10, -60);
  // hydrant
  const c = "#D8432F"; b += path(`M${H - 62} 1218V1186H${H + 62}V1218Z`, "#8E2A25", 8) + path(`M${H - 44} 1186V900Q${H - 44} 830 ${H} 826Q${H + 44} 830 ${H + 44} 900V1186Z`, c, 8) + path(`M${H + 14} 836Q${H + 44} 846 ${H + 44} 900V1186H${H + 14}Z`, "#8E2A25", 0, 'opacity="0.5"') + line(`M${H - 24} 890V1150`, "#FF9C7E", 10) + path(`M${H - 56} 918H${H + 56}V944H${H - 56}Z`, "#F1B84A", 7) + path(`M${H - 56} 1130H${H + 56}V1156H${H - 56}Z`, "#F1B84A", 7) + path(`M${H - 16} 828V806H${H + 16}V828Z`, "#F1B84A", 7) + path(`M${H + 34} ${ny - 40}H${H + 68}V${ny + 40}H${H + 34}Z`, "#F1B84A", 7) + `<circle cx="${H}" cy="1040" r="28" fill="#F1B84A" stroke="${INK}" stroke-width="7"/><circle cx="${H}" cy="1040" r="10" fill="${INK}"/>`;
  // the mallet Bek has let fly, with its path
  const arc = "M1092 912Q1260 938 1424 924"; b += line(arc, "#FFFFFF", 16, 'stroke-dasharray="34 30"') + line(arc, INK, 6, 'stroke-dasharray="34 30"');
  b += spr(12, 1537, 903, 0.235, -101);
  const hit = [1656, 846]; b += Array.from({ length: 5 }, (_, i) => { const a = -1.95 + i * 0.3, r1 = i % 2 ? 70 : 84, p = `M${hit[0] + 46 * Math.cos(a)} ${hit[1] + 46 * Math.sin(a)}L${hit[0] + r1 * Math.cos(a)} ${hit[1] + r1 * Math.sin(a)}`; return line(p, "#FFFFFF", 14) + line(p, INK, 6); }).join("");
  // Tamu (first look, then shock) and Bek
  const gx = 612, gw = 158; b += `<clipPath id="g"><path d="M${gx - gw * 1.3} 742V${742 - gw * 1.6}H${gx + gw * 1.3}V742H${gx + gw * 0.61}A${gw * 0.61} ${gw * 0.47} 0 0 1 ${gx - gw * 0.61} 742Z"/></clipPath><g clip-path="url(#g)" filter="url(#pale)">${spr(6, gx, 742, gw)}</g>`;
  b += [0, 1, 2].map(k => { const q = 150 + k * 17, A = -2.6 + k * 0.05, B = -1.75 - k * 0.09; return line(`M${668 + q * Math.cos(A)} ${726 + q * Math.sin(A)}A${q} ${q} 0 0 1 ${668 + q * Math.cos(B)} ${726 + q * Math.sin(B)}`, "#FFFDF2", 9 - k * 2); }).join("");
  b += spr(5, 742, 768, 178) + spr(10, 912, 752, 182);
  b += title(cx, 648, 92) + T(cx, 806, "Look again. It makes sense.", 41, "Lilita", INK) + T(cx, 855, "Science and human behaviour, in cartoons", 26, "Lilita", INK);
  return b;
}

// ------------------------------------------------------------------ logo badges: the whole head inside the circle, nothing cut
const BOX = JSON.parse(readFileSync(`${dir}/logo_circles.json`));   // smallest circle round each head picture: x, y, r
const head = (i, r) => { const [x, y, q] = BOX[i], k = r / q; return `<g transform="translate(400 400) scale(${k}) translate(${-x} ${-y})"><image href="${LO[i]}" width="1400" height="1400" filter="url(#stick)"/></g>`; };
const R = 342, base = (c) => `<rect width="800" height="800" fill="${c}"/>`, disc = (r, f, s = "none", w = 0) => `<circle cx="400" cy="400" r="${r}" fill="${f}" stroke="${s}" stroke-width="${w}"/>`;
const LOGOS = {
  "L0-shock": base("#149A98") + rays(400, 400, 14, 900, "#5FD0C2", 0.75, 0.1) + head(0, R),
  "L1-friendly-grin": base("#149A98") + rays(400, 400, 14, 900, "#5FD0C2", 0.75, 0.1) + head(1, R),
  "L2-flat-ring": base("#16A39F") + disc(368, "#7ADBCD", INK, 10) + head(2, 332),
  "L3-look-again": base("#0F8583") + disc(376, "#37BDB2") + disc(280, "#6FD8CB") + head(3, R),
};
if (mode === "final") await Promise.all([["round", "banner-W1-round"], ["pointed", "banner-W2-pointed"]].map(([k, n]) => shot(svg(2560, 1440, city(k), 2.6, 3.15), 2560, 1440, `${out}/${n}.png`)).concat(shot(svg(800, 800, base("#149A98") + rays(400, 400, 14, 900, "#5FD0C2", 0.75, 0.1) + head(3, R)), 800, 800, `${out}/logo-final.png`)));
else await Promise.all([[7, "soft"], [15, "softer"]].map(([k, n]) => shot(svg(2560, 1440, city(), k), 2560, 1440, `${out}/banner-city-${n}.png`)).concat(Object.entries(LOGOS).map(([n, b]) => shot(svg(800, 800, b), 800, 800, `${out}/logo/${n}.png`))));
