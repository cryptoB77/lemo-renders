// Owner choice: A = one cream skin as in the first Short, B = three warm skin tones. Everything else is identical.
import { defs, setSkin, INK } from "./kit.mjs"; import * as C from "./cast.mjs"; import { POSES } from "./poses.mjs"; import { shot } from "./render.mjs";
export const WARM = { tamu: ["#D99A66", "#A9657A", "#B97750"], haru: ["#CB8856", "#985A62", "#A86A46"], bek: ["#F0BE8E", "#C98A8C", "#D19A72"] };
const K = { tamu: 1.2, haru: .86, bek: .78 }; let s = "";
[["A: SAME CREAM SKIN AS THE FIRST SHORT", "#CFE9F5", 0], ["B: THREE WARM SKIN TONES", "#CFE9F5", 1]].forEach(([t, bg, w], j) => {
  const y = j * 1130; s += `<rect x="20" y="${y + 20}" width="3560" height="1090" rx="36" fill="${bg}" stroke="${INK}" stroke-width="8"/><text x="70" y="${y + 105}" font-family="Dela" font-size="58" fill="${INK}">${t}</text>`;
  ["tamu", "haru", "bek"].forEach((c, i) => { setSkin(w ? WARM[c] : undefined); [["hero", 0, 1], ["shock", 500, .84]].forEach(([p, dx, k]) => s += `<g transform="translate(${[300, 1420, 2700][i] + (dx ? [530, 700, 560][i] : 0)} ${y + 1070}) scale(${K[c] * k})">${C[c](POSES[c][p])}</g>`); });
}); setSkin();
await shot(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3600 2270" width="3600" height="2270"><defs>${defs}</defs><rect width="3600" height="2270" fill="#FFF1D2"/>${s}</svg>`, 3600, 2270, process.argv[2]);
