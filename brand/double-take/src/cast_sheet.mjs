// Composes step1d/cast-sheet.png. usage: node cast_sheet.mjs <folder with Cells, Lineup, Heads> <out.png>
import { readFileSync, readdirSync } from "fs"; import { shot } from "./render.mjs";
const [, , dir, out] = process.argv, num = f => +f.match(/(\d+)\.png$/)[1];
const load = c => Object.fromEntries(readdirSync(`${dir}/${c}`).filter(f => f.endsWith(".png")).map(f => [num(f), `data:image/png;base64,${readFileSync(`${dir}/${c}/${f}`).toString("base64")}`]));
const cells = load("Cells"), heads = load("Heads"), line = load("Lineup");
const img = (s, l, t, w, h, x = "") => `<img src="${s}" style="position:absolute;box-sizing:border-box;left:${l}px;top:${t}px;width:${w}px;height:${h}px;${x}">`;
const txt = (l, t, s, f, w) => `<div style="position:absolute;left:${l}px;top:${t}px;${w ? `width:${w}px;text-align:center;` : ""}font:${f}px Lilita;color:#321D26;white-space:nowrap">${s}</div>`;
const INFO = [["TAMU", "#D5EEE8", "knotted headwrap with side tail, V-neck, stitched strap and pouch, diamond hem, sash, bracelets, water jug"],
  ["BOSS HARU", "#D6E2FA", "curled hairs, big mustache, jewelled collar, open robe with gold edge and buttons, gem belt, pouch, bracelets, plan scroll"],
  ["BEK", "#DDF0CF", "flame hair, dotted scarf with knot, open vest with lapels and buttons, striped shirt, rope belt, patch, wrist wraps, mallet"]];
const MOUTH = ["smile", "bored", "smirk", "grin", "laugh", "oh", "talk", "gasp", "wavy", "frown", "grit", "tongue out"], KIT = ["flush", "sweat", "steam", "sparkle"], SWAP = ["jug on head", "scroll spyglass", "sand goggles"], LOOK = ["OLD (first Short)", "NEW, resting", "First look: bored", "Double take!"];
const W = 4110, g = 30, cw = 540, ch = 844, ph = 1040, top = 130, hw = 290, hh = 277; let b = `<div style="position:absolute;left:${g}px;top:26px;font:72px Dela;color:#321D26">DOUBLE TAKE: THE CAST</div>`;
INFO.forEach(([n, col, d], r) => { const y = top + r * (ph + 24), x2 = g + 24 + 4 * (cw + 14) + 10;
  b += `<div style="position:absolute;box-sizing:border-box;left:${g}px;top:${y}px;width:${W - 2 * g}px;height:${ph}px;background:${col};border:7px solid #321D26;border-radius:34px"></div><div style="position:absolute;left:${g + 34}px;top:${y + 20}px;font:56px Dela;color:#321D26">${n}</div>` + txt(620, y + 38, d, 38);
  for (let i = 0; i < 4; i++) { const x = g + 24 + i * (cw + 14); b += img(cells[r * 4 + i], x, y + 110, cw, ch, "border:6px solid #321D26;border-radius:22px") + txt(x, y + 110 + ch + 14, LOOK[i], 38, cw); }
  const H = i => heads[r * 18 + i], k = hw / 440, box = (t, h) => `<div style="position:absolute;box-sizing:border-box;left:${x2}px;top:${t}px;width:${W - g - 24 - x2}px;height:${h}px;background:#FFF6E2;border:6px solid #321D26;border-radius:22px"></div>`;
  b += box(y + 110, 580) + box(y + 704, 312);
  for (let i = 0; i < 12; i++) { const x = x2 + 14 + (i % 6) * 289, yy = y + 122 + (i > 5 ? 284 : 0); b += `<div style="position:absolute;overflow:hidden;left:${x}px;top:${yy}px;width:${hw}px;height:240px">${img(H(i), 0, -4, hw, hh)}</div>` + txt(x, yy + 242, MOUTH[i], 28, hw); }
  for (let i = 0; i < 5; i++) { const x = x2 + 14 + i * 289; b += `<div style="position:absolute;overflow:hidden;left:${x}px;top:${y + 716}px;width:${hw}px;height:240px">${img(H(12 + i), 0, 0, hw, hh)}</div>` + txt(x, y + 962, i < 4 ? KIT[i] : SWAP[r], 28, hw); }
  const cx = x2 + 14 + 5 * 289; [[48, 40, 106], [150, 115, 50]].forEach(([s, l, t]) => { const q = s / 285; b += `<div style="position:absolute;overflow:hidden;left:${cx + l}px;top:${y + 716 + t}px;width:${s}px;height:${s}px;border-radius:50%;background:#A9D3DA">${img(H(17), -62 * q, -98 * q, 440 * q, 420 * q)}</div>`; }); b += txt(cx, y + 962, "resting, 48 px and big", 28, hw); });
const yl = top + 3 * (ph + 24) + 10, lw = (W - 2 * g - 24) / 2, lh = lw * 1350 / 2400; b += img(line[0], g, yl, lw, lh, "border:7px solid #321D26;border-radius:34px") + img(line[1], g + lw + 24, yl, lw, lh, "border:7px solid #321D26;border-radius:34px") + txt(g + 20, yl + lh + 10, "Together, real sizes", 38) + txt(g + lw + 44, yl + lh + 10, "Black shape test", 38);
const HT = Math.round(yl + lh + 76); await shot(`<div style="position:relative;width:${W}px;height:${HT}px;background:#FBEBCB">${b}</div>`, W, HT, out);
