// Builds step2: two banners (2560x1440), two profile pictures (800x800) and the contact sheet.
// usage: node brand.mjs <folder with Sprites and Faces> <out folder>
import { readFileSync, readdirSync } from "fs"; import { shot } from "./render.mjs"; import * as S from "./scenery.mjs";
const [, , dir, out] = process.argv, { INK, path, line, curve, poly, lg, tube, frond, water, drop, burst, dune, ripples, rays, rnd } = S;
const load = c => Object.fromEntries(readdirSync(`${dir}/${c}`).filter(f => f.endsWith(".png")).map(f => [+f.match(/(\d+)\.png$/)[1], `data:image/png;base64,${readFileSync(`${dir}/${c}/${f}`).toString("base64")}`]));
const SP = load("Sprites"), FA = load("Faces");
// head centre and head width of every sprite, in its own 1800 px picture
const HEAD = { 0: [905, 878, 280], 1: [900, 774, 324], 2: [858, 780, 324], 3: [886, 486, 396], 5: [891, 880, 280], 6: [852, 900, 280], 7: [931, 765, 324], 8: [858, 783, 324], 9: [900, 486, 396] };
const spr = (i, x, y, w, rot = 0, extra = "") => { const [hx, hy, hw] = HEAD[i], k = w / hw; return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${k}) translate(${-hx} ${-hy})" ${extra}><image href="${SP[i]}" width="1800" height="1800"/></g>`; };
const scroll = (x, y, k, rot) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${k}) translate(-891 -911)"><image href="${SP[4]}" width="1800" height="1800"/></g>`;
/** the first look, a moment earlier: only the head, faded, with swoosh lines towards the second look */
const ghost = (i, x, y, w, id) => { const [, , hw] = HEAD[i]; return `<clipPath id="${id}"><path d="M${x - w * 1.3} ${y}V${y - w * 1.6}H${x + w * 1.3}V${y}H${x + w * 0.61}A${w * 0.61} ${w * (i === 2 ? 0.52 : 0.6)} 0 0 1 ${x - w * 0.61} ${y}Z"/></clipPath><g clip-path="url(#${id})" filter="url(#pale)">${spr(i, x, y, w)}</g>`; };
const swoosh = (x, y, r, a0, a1, n = 3) => Array.from({ length: n }, (_, k) => { const q = r + k * 17, A = a0 + k * 0.05, B = a1 - k * 0.09; return line(`M${x + q * Math.cos(A)} ${y + q * Math.sin(A)}A${q} ${q} 0 0 1 ${x + q * Math.cos(B)} ${y + q * Math.sin(B)}`, "#FFFDF2", 9 - k * 2) }).join("");
const T = (x, y, s, size, font, fill, sw = 0, anchor = "middle") => `<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${font}" font-size="${size}" fill="${fill}" ${sw ? `stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round" paint-order="stroke"` : ""}>${s}</text>`;
/** two-line title with an ink block shadow */
const title = (x, y, s, c1, c2) => [["DOUBLE", 0, s, c1], ["TAKE", s * 1.0, s * 1.06, c2]].map(([t, dy, z, c]) => Array.from({ length: 7 }, (_, k) => T(x + k * 1.6, y + dy + 14 - k * 2, t, z, "Dela", INK, z * 0.17)).join("") + T(x, y + dy, t, z, "Dela", c, z * 0.13)).join("");
const defs = `<defs>${lg("wat", [[0, "#C9F1FF"], [0.45, "#5CC3F0"], [1, "#2B86D2"]])}${lg("sky1", [[0, "#3FA6BF"], [0.55, "#A9DCD3"], [0.8, "#FBE6B4"]])}${lg("d1", [[0, "#F0C987"], [1, "#D9A561"]])}${lg("d2", [[0, "#EDBB70"], [1, "#C98B45"]])}${lg("d3", [[0, "#F3C77F"], [0.5, "#D99E53"], [1, "#A9692F"]])}${lg("rock", [[0, "#C9764A"], [1, "#7E3E2C"]])}${lg("sky2", [[0, "#58B7D6"], [0.6, "#BFE6E2"], [1, "#FDF0C9"]])}${lg("road", [[0, "#7E8791"], [1, "#4F5863"]])}${lg("walk", [[0, "#EFD9AE"], [1, "#D6B682"]])}${lg("shade", [[0, "#1E3A55", 0], [1, "#1E3A55", 0.35]])}${lg("fade", [[0, "#FFF6DC", 0], [0.25, "#FFF6DC", 0.42], [1, "#FFF6DC", 0.12]])}<radialGradient id="sun"><stop offset="0" stop-color="#FFF9DF"/><stop offset="0.72" stop-color="#FFEFB0"/><stop offset="1" stop-color="#FFE08A"/></radialGradient><filter id="pale" color-interpolation-filters="sRGB"><feColorMatrix values="0.45 0 0 0 0.5  0 0.45 0 0 0.5  0 0 0.45 0 0.47  0 0 0 1 0"/></filter></defs>`;
const cloud = (x, y, k, c = "#FFF9EC") => `<g transform="translate(${x} ${y}) scale(${k})">${path("M-150 30C-190 30 -190 -30 -140 -30C-140 -80 -60 -90 -40 -55C-10 -105 80 -90 80 -40C130 -60 170 -10 140 20C130 35 100 30 100 30Z", c, 6 / k, 'opacity="0.95"')}</g>`;
const shadow = (x, y, rx, ry = 20) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="#4a293b" opacity="0.35"/>`;
const mini = (x, y, k, seed) => { let o = `<g transform="translate(${x} ${y}) scale(${k})">` + tube([[[0, 0], [10, -60], [-20, -140], [20, -220]]], 26, 16, "#A66A3A", "#6E3F26", "#D79A5C", { rings: 7 }); [-2.9, -2.3, -1.7, -1.1, -0.5, 0.0].forEach((a, i) => { o += frond(20, -222, a, 120, 24, i % 2 ? "#4E9B52" : "#6BB35A", "#2C6B45", 0.45, seed + i); }); return o + "</g>"; };

// ------------------------------------------------------------------ Banner 1: desert
function desert() {
  const cx = 1386; let b = `<rect width="2560" height="1440" fill="url(#sky1)"/>` + rays(cx, 690, 22, 2200, "#FFF6D0", 0.28) + `<circle cx="${cx}" cy="700" r="372" fill="url(#sun)" stroke="#FFFBEA" stroke-width="14"/>` + cloud(330, 300, 1.15) + cloud(2240, 250, 1.3) + cloud(1680, 160, 0.8) + cloud(860, 170, 0.75) + cloud(170, 610, 0.6) + cloud(2430, 560, 0.62);
  // far: mesas and dunes
  b += [[-60, 260, 640], [200, 180, 720], [2190, 300, 640], [2470, 220, 700], [980, 0, 0]].filter(m => m[1]).map(([x, w, y]) => path(poly([[x, 960], [x + 26, y + 70], [x + 60, y], [x + w - 50, y + 6], [x + w - 20, y + 90], [x + w + 20, 960]]), "#D98F6A", 5) + path(poly([[x + w * 0.62, y + 4], [x + w - 50, y + 6], [x + w - 20, y + 90], [x + w + 20, 960], [x + w * 0.7, 960]]), "#A95C50", 0, 'opacity="0.5"') + line(`M${x + 40} ${y + 95}L${x + w - 22} ${y + 100}M${x + 30} ${y + 150}L${x + w - 8} ${y + 158}`, "#A95C50", 5, 'opacity="0.6"')).join("");
  b += path(dune(975, 20, 0.6), "url(#d1)", 5) + ripples(1000, 1030, 6, "#B98546", 11) + mini(385, 992, 0.85, 4) + mini(290, 1004, 0.6, 9) + mini(2330, 985, 0.72, 20);
  b += path(dune(1060, 26, 2.4), "url(#d2)", 7) + ripples(1110, 1260, 24, "#A9692F", 23);
  // wet patch and roots where the water lands
  const bx = 1062, by = 1150; b += `<ellipse cx="${bx + 10}" cy="${by + 18}" rx="190" ry="40" fill="#A9692F"/><ellipse cx="${bx + 5}" cy="${by + 14}" rx="135" ry="25" fill="#7FC8DE" opacity="0.75"/>`;
  // the palm: out of the sand, along the ground BELOW his feet, up on the far side, crown above and behind him, holding the back of his collar
  const hx = 1806, hy = 706, crown = [2052, 604];
  b += shadow(1810, 1392, 150, 18);
  b += tube([[[bx + 34, by + 14], [bx + 190, by - 120], [1400, 1385], [1740, 1382]], [[1740, 1382], [2230, 1376], [2420, 760], [crown[0] + 6, crown[1] - 6]]], 112, 50, "#B87640", "#6E3F26", "#E8AF6C", { rings: 30 });
  b += [[-3.05, 330, 0.06], [-2.65, 300, 0.05], [-2.2, 290, 0.05], [-1.75, 290, 0.05], [-1.3, 300, 0.05], [-0.85, 320, 0.1], [-0.4, 330, 0.2], [0.1, 310, 0.35], [0.75, 270, 0.25]].map(([a, l, d], k) => frond(crown[0], crown[1], a, l, 60, k % 2 ? "#58A84F" : "#3F8F4C", "#1F5E43", d, 31 + k)).join("");
  // the back of his robe, pulled up to a peak
  b += path(`M1880 868Q1950 770 1992 652Q2010 628 2026 650Q2032 760 2010 872Z`, "#2F62C9", 8) + path(`M2003 660Q2012 760 1986 872L2010 872Q2032 760 2022 652Z`, "#F1B84A", 5) + line("M1985 700Q1965 780 1922 838", "#1C3F8C", 5);
  b += path(`M1976 668Q2004 700 2042 672L2064 612Q2040 590 2012 604Z`, "#B87640", 8) + line("M1990 650Q2016 668 2046 648", INK, 5);
  // sand thrown up at the root
  b += path(curve([[bx - 95, by + 34], [bx - 60, by + 2], [bx - 12, by + 6], [bx + 30, by - 34], [bx + 78, by - 12], [bx + 122, by - 22], [bx + 158, by + 22], [bx + 190, by + 40], [bx + 120, by + 66], [bx + 20, by + 72], [bx - 60, by + 60]], true), "#F0C987", 7) + line(`M${bx + 40} ${by + 6}q26 6 34 28M${bx + 112} ${by + 12}q20 4 26 22`, "#C98B45", 6) + line(`M${bx - 60} ${by + 40}l-60 26l-20 -8M${bx + 120} ${by + 44}l70 22l26 -10M${bx + 20} ${by + 48}l-10 40l22 20`, "#6E3F26", 7);
  // Haru, held by the back of the collar, legs dangling well above his shadow
  b += spr(3, hx, hy, 220, 5) + scroll(1668, 858, 0.19, 24);
  // Bek and Tamu
  b += shadow(752, 1255, 105) + shadow(925, 1262, 100) + ghost(2, 626, 742, 160, "g1") + swoosh(690, 700, 150, -2.75, -1.75) + spr(1, 772, 754, 180);
  b += spr(0, 930, 768, 180);
  b += water(`M1097 860C1109 842 1137 848 1137 872C1141 960 1132 1040 1124 ${by + 6}C1106 ${by + 22} 1076 ${by + 20} 1066 ${by + 6}C1086 1040 1097 960 1097 860Z`, [`M1115 882C1117 970 1108 1050 1098 ${by - 20}`]) + water(burst(1094, by + 14, 34, 66, 5, 5, Math.PI, Math.PI * 2, 0.9), []) + drop(1012, by - 70, 13, -20) + drop(1176, by - 60, 11, 30);
  b += title(cx, 648, 93, "#FFF6DF", "#FF9A2E") + T(cx, 808, "Look again. It makes sense.", 41, "Lilita", INK) + T(cx, 857, "Science and human behaviour, in cartoons", 26, "Lilita", INK);
  // near: dark rocks and dry grass frame the picture
  b += path(dune(1385, 16, 4.1), "url(#d3)", 8);
  const rock = (x, f) => `<g transform="translate(${x} 0) scale(${f} 1)">${path("M-60 1460L-40 1120Q0 1010 90 1030Q170 1000 220 1090Q310 1110 330 1210Q430 1240 450 1460Z", "url(#rock)", 9)}${path("M220 1090Q310 1110 330 1210Q430 1240 450 1460L250 1460Q290 1250 220 1090Z", "#4B2430", 0, 'opacity="0.35"')}${line("M60 1100Q80 1160 60 1230M150 1080Q190 1150 180 1210M300 1260Q320 1310 300 1350", INK, 6)}</g>`;
  b += rock(0, 1) + rock(2560, -1); [[470, 1420], [2080, 1425], [1500, 1430]].forEach(([x, y], j) => { for (let i = -3; i <= 3; i++) b += line(`M${x + i * 9} ${y}Q${x + i * 16} ${y - 60} ${x + i * 27} ${y - 92 + Math.abs(i) * 12}`, i % 2 ? "#6D7F3A" : INK, 8); });
  return b;
}

// ------------------------------------------------------------------ Banner 2: city street
function city() {
  const R = rnd(77), gy = 1130; let b = `<rect width="2560" height="1440" fill="url(#sky2)"/>` + cloud(300, 170, 1.1) + cloud(1050, 130, 0.9) + cloud(1960, 190, 1.2);
  // far skyline
  let x = -20; while (x < 2600) { const w = 90 + R() * 120, h = 330 + R() * 330; b += `<rect x="${x}" y="${gy - 80 - h}" width="${w}" height="${h + 90}" fill="${R() > 0.5 ? "#8FC4CC" : "#9ED0D2"}"/>`; for (let yy = gy - 50 - h; yy < gy - 120; yy += 44) for (let xx = x + 16; xx < x + w - 22; xx += 34) if (R() > 0.35) b += `<rect x="${xx}" y="${yy}" width="14" height="20" fill="#D8EFEA" opacity="0.8"/>`; x += w + 4; }
  // middle houses with awnings, no lettering
  const house = (x, w, top, col, dk, aw, k) => { let o = path(`M${x} ${gy}V${top}H${x + w}V${gy}Z`, col, 8) + `<rect x="${x + w * 0.8}" y="${top + 4}" width="${w * 0.2 - 4}" height="${gy - top - 4}" fill="${dk}" opacity="0.45"/>` + path(`M${x - 14} ${top - 26}H${x + w + 14}V${top + 8}H${x - 14}Z`, dk, 8); const n = Math.max(2, Math.round(w / 120)), s = w / n; for (let yy = top + 48; yy < gy - 330; yy += 150) for (let i = 0; i < n; i++) { const xx = x + i * s + s / 2 - 32; o += path(`M${xx} ${yy + 96}V${yy + 22}Q${xx + 32} ${yy - 8} ${xx + 64} ${yy + 22}V${yy + 96}Z`, (i + yy) % 3 < 1.4 ? "#FFE9A8" : "#5E9FB0", 6) + line(`M${xx + 32} ${yy + 8}V${yy + 94}M${xx} ${yy + 54}H${xx + 64}`, INK, 4) + path(`M${xx - 9} ${yy + 96}H${xx + 73}V${yy + 110}H${xx - 9}Z`, dk, 5); }
    const sy = gy - 230; o += path(`M${x + 26} ${gy}V${sy + 40}H${x + w * 0.62}V${gy - 34}H${x + 26}Z`, "#BFE3E4", 7) + line(`M${x + 60} ${gy - 60}L${x + 140} ${sy + 60}M${x + 100} ${gy - 60}L${x + 180} ${sy + 60}`, "#F4FFFF", 9, 'opacity="0.8"') + path(`M${x + w * 0.7} ${gy}V${sy + 40}H${x + w * 0.92}V${gy}Z`, k, 7) + `<circle cx="${x + w * 0.74}" cy="${gy - 90}" r="7" fill="${INK}"/>`;
    const m = Math.round((w - 10) / 46), q = (w - 10) / m; for (let i = 0; i < m; i++) o += path(`M${x + 5 + i * q} ${sy - 20}H${x + 5 + (i + 1) * q}L${x + 5 + (i + 1) * q} ${sy + 46}Q${x + 5 + (i + 0.5) * q} ${sy + 78} ${x + 5 + i * q} ${sy + 46}Z`, i % 2 ? "#FFF6E2" : aw, 6); return o; };
  b += house(-40, 330, 430, "#E8895E", "#9C4A3C", "#3E8E8A", "#7A4526") + house(300, 300, 560, "#F1C15E", "#B07A2E", "#D8432F", "#2E6B3C") + house(610, 400, 360, "#6FB0A2", "#38706C", "#EE8A2F", "#7A4526") + house(1020, 330, 500, "#F0A78A", "#B0604E", "#2F62C9", "#2E6B3C") + house(1360, 300, 400, "#EBD39A", "#A98652", "#D8432F", "#3E6E8E") + house(1670, 400, 540, "#7FA9C9", "#456F94", "#EE8A2F", "#7A4526") + house(2080, 280, 380, "#E8895E", "#9C4A3C", "#3E8E8A", "#2E6B3C") + house(2370, 260, 520, "#F1C15E", "#B07A2E", "#D8432F", "#7A4526");
  b += `<rect y="300" width="2560" height="${gy - 300}" fill="url(#fade)"/>`;
  b += path(`M-20 ${gy}H2580V1262H-20Z`, "url(#walk)", 8); for (let i = 0; i < 17; i++) b += line(`M${i * 165 - 60} ${gy + 4}L${i * 165 - 110} 1258`, "#B99763", 5); b += path("M-20 1262H2580V1292H-20Z", "#C9AE82", 7) + path("M-20 1292H2580V1460H-20Z", "url(#road)", 8) + [100, 620, 1140, 1660, 2180].map(x => path(`M${x} 1372h260l-14 26h-260z`, "#FFF1C4", 0)).join("");
  const lamp = (x) => path(`M${x - 10} 1200V470H${x + 10}V1200Z`, "#2F6E68", 7) + path(`M${x - 26} 1215V1170Q${x} 1150 ${x + 26} 1170V1215Z`, "#2F6E68", 7) + path(`M${x - 34} 470L${x - 24} 390H${x + 24}L${x + 34} 470Z`, "#FFE9A8", 7) + path(`M${x - 38} 390L${x} 350L${x + 38} 390Z`, "#2F6E68", 7); b += lamp(215) + lamp(2505);
  // quiet panel behind the words: a big round sun-coloured glow
  b += `<ellipse cx="796" cy="712" rx="312" ry="262" fill="url(#sun)" stroke="${INK}" stroke-width="9"/><ellipse cx="796" cy="712" rx="292" ry="242" fill="none" stroke="#FF9A2E" stroke-width="8"/>`;
  // water jet: hydrant to Haru and past him
  const nx = 1790, ny = 884;
  b += shadow(1230, 1205, 110) + shadow(1440, 1225, 125) + shadow(1750, 1220, 110) + shadow(2060, 1232, 250, 24);
  // the jet stops on his chest: a big burst behind him, a small one in front; nothing runs on past him
  const ix = 1972, iy = 872;
  b += water(burst(ix + 24, iy - 8, 138, 196, 13, 4, 0, Math.PI * 2, 0.8), []) + water(`M${nx} ${ny - 34}C1850 ${ny - 62} 1910 ${ny - 74} ${ix + 20} ${iy - 66}L${ix + 20} ${iy + 72}C1910 ${ny + 76} 1850 ${ny + 62} ${nx} ${ny + 34}Z`, [`M1822 ${ny - 22}C1860 ${ny - 34} 1890 ${ny - 38} 1930 ${ny - 40}`, `M1840 ${ny + 26}C1870 ${ny + 34} 1890 ${ny + 38} 1920 ${ny + 38}`]);
  b += spr(9, 1896, 690, 220, -46);
  b += water(burst(ix - 14, iy + 22, 40, 86, 8, 41), [`M${ix - 40} ${iy + 14}q14 -20 34 -20`]);
  // hydrant
  const H = 1745, c = "#D8432F"; b += path(`M${H - 62} 1218V1186H${H + 62}V1218Z`, "#8E2A25", 8) + path(`M${H - 44} 1186V900Q${H - 44} 830 ${H} 826Q${H + 44} 830 ${H + 44} 900V1186Z`, c, 8) + path(`M${H + 14} 836Q${H + 44} 846 ${H + 44} 900V1186H${H + 14}Z`, "#8E2A25", 0, 'opacity="0.5"') + line(`M${H - 24} 890V1150`, "#FF9C7E", 10) + path(`M${H - 56} 918H${H + 56}V944H${H - 56}Z`, "#F1B84A", 7) + path(`M${H - 56} 1130H${H + 56}V1156H${H - 56}Z`, "#F1B84A", 7) + path(`M${H - 16} 828V806H${H + 16}V828Z`, "#F1B84A", 7) + path(`M${H + 34} ${ny - 34}H${H + 66}V${ny + 38}H${H + 34}Z`, "#F1B84A", 7) + `<circle cx="${H}" cy="1040" r="28" fill="#F1B84A" stroke="${INK}" stroke-width="7"/><circle cx="${H}" cy="1040" r="10" fill="${INK}"/>`;
  // Tamu, Bek
  b += ghost(6, 1140, 756, 168, "g2") + swoosh(1186, 752, 146, -2.4, -1.2) + spr(5, 1230, 766, 188) + spr(7, 1414, 748, 198);
  b += scroll(1706, 600, 0.21, -24) + drop(1838, 990, 14, -110) + drop(2215, 760, 15, 50) + drop(2250, 930, 13, 90) + drop(2130, 1090, 15, 160) + drop(1900, 1100, 13, 200);
  const hit = [1688, 850]; b += Array.from({ length: 7 }, (_, i) => { const a = -3.0 + i * 0.3; return line(`M${hit[0] + 62 * Math.cos(a)} ${hit[1] + 62 * Math.sin(a)}L${hit[0] + (i % 2 ? 92 : 112) * Math.cos(a)} ${hit[1] + (i % 2 ? 92 : 112) * Math.sin(a)}`, "#FFF6DF", 13) + line(`M${hit[0] + 62 * Math.cos(a)} ${hit[1] + 62 * Math.sin(a)}L${hit[0] + (i % 2 ? 92 : 112) * Math.cos(a)} ${hit[1] + (i % 2 ? 92 : 112) * Math.sin(a)}`, INK, 5); }).join("");
  b += title(796, 646, 96, "#FFF6DF", "#FF9A2E") + T(796, 806, "Look again. It makes sense.", 40, "Lilita", INK) + T(796, 856, "Science and human behaviour, in cartoons", 26, "Lilita", INK);
  // near: bushes in the front corners
  const bush = (x, k, s) => path(burst(x, 1450, 150 * k, 215 * k, 13, s, Math.PI, Math.PI * 2), "#2F7D54", 9) + path(burst(x + 40, 1470, 90 * k, 140 * k, 11, s + 3, Math.PI, Math.PI * 2), "#56A85C", 7); b += bush(60, 1.2, 8) + bush(330, 0.7, 21) + bush(2500, 1.3, 13) + bush(2240, 0.7, 29);
  return b;
}

// ------------------------------------------------------------------ profile pictures
// head centre of every close-up in its own 1400 px picture; a head is 470 px wide there
const face = (i, x, y, w, rot = 0) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${w / (i ? 370 : 470)}) translate(-${FC[i][0]} -${FC[i][1]})"><image href="${FA[i]}" width="1400" height="1400"/></g>`;
const FC = { 0: [640, 800], 1: [686, 490], 2: [677, 490], 3: [643, 482] };
const pfpA = () => `<rect width="800" height="800" fill="#149A98"/>` + rays(400, 430, 14, 900, "#5FD0C2", 0.75, 0.1) + `<circle cx="400" cy="400" r="386" fill="none" stroke="${INK}" stroke-width="0"/>` + face(0, 390, 486, 476);
/** only the head of a close-up, so a neighbour's hair can never cross the face */
const headOnly = (i, x, y, w, rot) => `<clipPath id="h${i}"><path d="M${x - 400} ${y}V-300H${x + 400}V${y}H${x + w * 0.61}A${w * 0.61} ${w * 0.61} 0 0 1 ${x - w * 0.61} ${y}Z"/></clipPath><g clip-path="url(#h${i})">${face(i, x, y, w, rot)}</g>`;
const pfpB = () => { const T1 = [1, 204, 312, 272, -5], B1 = [3, 596, 312, 272, 5]; return `<rect width="800" height="800" fill="#FFC53D"/>` + water(burst(400, 450, 296, 346, 15, 4, 0, Math.PI * 2, 0.8), [], 12) + `<g opacity="0.9">` + line("M150 520q-14 -70 6 -130M650 520q14 -70 -6 -130M352 330q48 -30 96 0M190 690q40 46 90 66M610 690q-40 46 -90 66", "#F2FCFF", 11) + `</g>` + face(2, 400, 612, 272) + headOnly(...T1) + headOnly(...B1) + drop(330, 70, 20, -15) + drop(462, 60, 17, 15) + drop(192, 566, 24, -35) + drop(612, 566, 24, 35); };
const svg = (w, h, b) => `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${defs}${b}</svg>`;
await Promise.all([shot(svg(2560, 1440, desert()), 2560, 1440, `${out}/banner-1-desert.png`), shot(svg(2560, 1440, city()), 2560, 1440, `${out}/banner-2-city.png`), shot(svg(800, 800, pfpA()), 800, 800, `${out}/profile-A-tamu.png`), shot(svg(800, 800, pfpB()), 800, 800, `${out}/profile-B-trio.png`)]);
