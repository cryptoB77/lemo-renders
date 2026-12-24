// Composes step1c/eye-options.png. usage: node eye_options.mjs <cells rendered at SCALE=2> <out.png>
import { readFileSync, existsSync } from "fs"; import { shot } from "./render.mjs";
const [, , dir, out] = process.argv, src = i => { const f = [`${dir}/element-${i}.png`, `${dir}/element-${String(i).padStart(2, "0")}.png`].find(existsSync); return `data:image/png;base64,${readFileSync(f).toString("base64")}`; };
const cls = [6, 7, 8, 9, 10].map(i => `.i${i}{background-image:url(${src(i)})}`).join("");
const cw = 720, g = 24, W = 4 * cw + 5 * g, X = c => g + c * (cw + g);
// a window on cell i: the cell drawn `w` px wide, showing from (x, y) in the 960x1500 frame
const win = (i, l, t, bw, bh, x, y, w, extra = "border:7px solid #321D26;border-radius:26px") => { const k = w / 960; return `<div class="i${i}" style="position:absolute;box-sizing:border-box;background-origin:border-box;left:${l}px;top:${t}px;width:${bw}px;height:${bh}px;background-size:${w}px auto;background-position:${-x * k}px ${-y * k}px;background-repeat:no-repeat;${extra}"></div>`; };
const txt = (l, t, s, f = 36) => `<div style="position:absolute;left:${l}px;top:${t}px;font:${f}px Lilita;color:#321D26;white-space:nowrap">${s}</div>`;
const N = [["1", "Old Tamu's eyes, a bit bigger"], ["2", "Black half-moons, 60% size"], ["3", "Small round black eyes"], ["4", "Pupils with a relaxed lid"]];
const y1 = 210, h1 = 1064, y2 = y1 + h1 + 80, h2 = 620, y3 = y2 + h2 + 70, y4 = y3 + 260, h4 = 560, H = y4 + h4 + 40; let b = "";
N.forEach(([n, t], c) => { const i = 7 + c, x = X(c);
  b += `<div style="position:absolute;left:${x}px;top:122px;width:72px;height:72px;border-radius:50%;background:#321D26;color:#FFC759;font:44px/72px Dela;text-align:center">${n}</div>` + txt(x + 90, 138, t, 40);
  b += win(i, x, y1, cw, h1, 0, 50, cw); b += win(i, x, y2, cw, h2, 235, 375, 1290);
  [[48, "48 px"], [96, "96 px"]].forEach(([d], j) => { b += win(i, x + (j ? 130 : 30), y3 + 40 + (j ? 0 : 24), d, d, 288, 425, (960 * d) / 385, "border-radius:50%"); b += win(6, x + (j ? 510 : 410), y3 + 40 + (j ? 0 : 24), d, d, 345, 335, (960 * d) / 390, "border-radius:50%"); });
  b += txt(x + 30, y3 + 148, "resting, 48 and 96 px", 28) + txt(x + 410, y3 + 148, "shocked, 48 and 96 px", 28);
  b += win(6, x, y4, cw, h4, 255, 290, 1220); });
b += txt(g, y2 - 52, "Close-up, resting") + txt(g, y3 - 10, "Profile-picture test") + txt(g, y4 - 48, "Same double-take face under each (unchanged)");
await shot(`<style>${cls}</style><div style="position:relative;width:${W}px;height:${H}px;background:#FBEBCB"><div style="position:absolute;left:${g}px;top:20px;font:70px Dela;color:#321D26">TAMU B: RESTING EYES<span style="font:40px Lilita;margin-left:30px">only the resting face changes</span></div>${b}</div>`, W, H, out);
