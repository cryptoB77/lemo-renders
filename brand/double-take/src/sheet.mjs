// One still: old design beside the new one, the double take (glance -> shock), 12 mouths and the reaction kit.
import { readFileSync } from "fs"; import { defs, burst, MOUTHS, INK } from "./kit.mjs"; import * as C from "./cast.mjs"; import { POSES, REACT } from "./poses.mjs"; import { shot } from "./render.mjs";
const OLD = "data:image/png;base64," + readFileSync(new URL("../refs/old_cast.png", import.meta.url)).toString("base64");
const W = 3200, RH = 1860, TOP = 230, H = TOP + RH * 3 + 20;
const T = (x, y, s, size, o = "") => `<text x="${x}" y="${y}" font-family="Lilita" font-size="${size}" fill="${INK}" ${o}>${s}</text>`, mid = 'text-anchor="middle"';
const rows = [
  { c: "tamu", n: "TAMU", bg: "#BFEDE4", ac: "#FFA92E", sc: 1.27, ss: 1.08, old: [70, 430, 350, 720], hsc: .74, hy: 40, m: .56,
    d: "knotted headwrap + bead + tails  /  teal tunic, wave trim, gold cuffs  /  sash, rope strap, gourd  /  patched work shorts, painted jug" },
  { c: "haru", n: "BOSS HARU", bg: "#CFE0FF", ac: "#FF7A4D", sc: .9, ss: .76, old: [1000, 60, 440, 1100], hsc: .68, hy: 14, m: .52,
    d: "handlebar mustache + brows  /  jewelled gold collar, earrings  /  open blue robe, gold buttons + cuffs  /  gem belt, pouch, plan scroll" },
  { c: "bek", n: "BEK", bg: "#DDF2C4", ac: "#FFC21F", sc: .82, ss: .66, old: [555, 350, 330, 810], hsc: .66, hy: 38, m: .5,
    d: "flame hair, big ears, freckles  /  open vest, lapels, buttons, pocket  /  dotted scarf, rope belt, mallet  /  patched rolled trousers, reed" },
];
// each mouth on the character's own face, with eyes that go with it
const EYES = { smile: { eye: { pr: .62 } }, bored: { eye: { lid: .52, px: .8, py: .25, pr: .58 }, brow: { y: 10 } }, smirk: { eyeL: { lid: .45 }, eyeR: { lid: .2 }, brow: { angL: 6, angR: -12, yR: -10 } }, grin: { brow: { ang: -4, y: -6 }, eye: { pr: .62 } }, laugh: { eye: { shut: "happy" }, brow: { ang: -6, y: -8 } }, oh: { eye: { pr: .5 }, brow: { ang: -8, y: -12 } }, gasp: { es: 1.12, eye: { pr: .4 }, brow: { ang: -12, y: -18 }, jaw: 10 }, scream: { es: 1.2, eye: { pr: .28 }, brow: { ang: -14, y: -26 }, jaw: 44, ms: .85 }, wavy: { eye: { px: -.7, py: .3 }, brow: { ang: -16, y: -4 } }, frown: { eye: { lid: .25, la: -8, py: .3 }, brow: { ang: -14 } }, grit: { eye: { lid: .3, la: 14, pr: .45 }, brow: { ang: 18, y: 12 } }, blep: { eye: { shut: "tight" }, brow: { ang: -4, y: -6 } } };
let s = "";
rows.forEach((r, j) => {
  const y = TOP + j * RH, base = y + 1070, PY = y + 130, PH = 1000;
  s += `<rect x="30" y="${y + 5}" width="${W - 60}" height="${RH - 30}" rx="40" fill="${r.bg}" stroke="${INK}" stroke-width="8"/>` + `<text x="70" y="${y + 95}" font-family="Dela" font-size="76" fill="${INK}">${r.n}</text>` + T(j === 1 ? 760 : j ? 380 : 440, y + 90, r.d, 39);
  const [ox, oy, ow, oh] = r.old, k = Math.min(480 / ow, 940 / oh) * .98;
  s += `<clipPath id="o${j}"><rect x="70" y="${PY}" width="500" height="${PH}" rx="28"/></clipPath><g clip-path="url(#o${j})"><rect x="70" y="${PY}" width="500" height="${PH}" fill="#7B6660"/><rect x="70" y="${PY + 560}" width="500" height="${PH}" fill="#C4AB8A"/><image href="${OLD}" x="${320 - (ox + ow / 2) * k}" y="${PY + PH - 24 - (oy + oh) * k}" width="${1540 * k}" height="${1230 * k}"/></g><rect x="70" y="${PY}" width="500" height="${PH}" rx="28" fill="none" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="600" y="${PY}" width="790" height="${PH}" rx="28" fill="#fff" opacity=".75"/><rect x="1420" y="${PY}" width="760" height="${PH}" rx="28" fill="#fff" opacity=".35"/>`;
  s += `<clipPath id="k${j}"><rect x="2210" y="${PY}" width="920" height="${PH}" rx="28"/></clipPath><g clip-path="url(#k${j})"><rect x="2210" y="${PY}" width="920" height="${PH}" fill="${r.ac}"/>${burst(2670, PY + 480, 640, 400, 20, "#FFF3C4", 7 + j)}</g>`;
  s += [["hero", 990, r.sc], ["glance", 1800, r.sc], ["shock", 2660, r.ss]].map(([p, x, k]) => `<ellipse cx="${x}" cy="${base + 4}" rx="${p === "shock" ? 160 : 210}" ry="22" fill="#3A1A55" opacity=".3" filter="url(#b7)"/><g transform="translate(${x} ${base - 8}) scale(${k})">${C[r.c](POSES[r.c][p])}</g>`).join("");
  const s1 = y + 1155, s2 = y + 1470;
  s += `<rect x="70" y="${s1}" width="3060" height="295" rx="28" fill="#FFF8E6" stroke="${INK}" stroke-width="6"/><rect x="70" y="${s2}" width="3060" height="345" rx="28" fill="#FFF8E6" stroke="${INK}" stroke-width="6"/>` + T(100, s2 + 160, "REACTION", 44) + T(100, s2 + 206, "KIT", 44);
  Object.keys(MOUTHS).forEach((m, i) => { const x = 205 + i * 253; s += `<g transform="translate(${x} ${s1 + 142 + r.hy * .7 - (m === "scream" ? 14 : 0)}) scale(${r.m})">${C[r.c + "Head"]({ mouth: m, reed: false, ...EYES[m], jaw: (EYES[m].jaw ?? 0) })}</g>` + T(x, s1 + 280, m, 30, mid); });
  REACT[r.c].forEach(([l, f, x], i) => { const cx = 590 + i * 540; s += `<g transform="translate(${cx} ${s2 + 150 + r.hy}) scale(${r.hsc})">${C[r.c + "Head"](f)}${x}</g>` + T(cx, s2 + 326, l, 34, mid); });
});
const head = [["OLD", 320], ["NEW", 990], ["1. BORED GLANCE", 1800], ["2. DOUBLE TAKE!", 2670]].map(([t, x]) => T(x, 205, t, 62, mid)).join("");
await shot(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}"><defs>${defs}</defs><rect width="${W}" height="${H}" fill="#FFF1D2"/><text x="${W / 2}" y="110" text-anchor="middle" font-family="Dela" font-size="76" fill="${INK}">DOUBLE TAKE: CAST UPGRADE</text>${head}${s}</svg>`, W, H, process.argv[2]);
