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
const ghost = (i, x, y, w, id) => { const [, , hw] = HEAD[i]; return `<clipPath id="${id}"><rect x="${x - w * 1.3}" y="${y - w * 1.6}" width="${w * 2.6}" height="${w * 2.13}"/></clipPath><g clip-path="url(#${id})" filter="url(#pale)">${spr(i, x, y, w)}</g>`; };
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
  const cx = 1384; let b = `<rect width="2560" height="1440" fill="url(#sky1)"/>` + rays(cx, 690, 22, 2200, "#FFF6D0", 0.28) + `<circle cx="${cx}" cy="700" r="372" fill="url(#sun)" stroke="#FFFBEA" stroke-width="14"/>` + cloud(330, 300, 1.15) + cloud(2240, 250, 1.3) + cloud(1680, 160, 0.8) + cloud(860, 170, 0.75) + cloud(170, 610, 0.6) + cloud(2430, 560, 0.62);
  // far: mesas and dunes
  b += [[-60, 260, 640], [200, 180, 720], [2190, 300, 640], [2470, 220, 700], [980, 0, 0]].filter(m => m[1]).map(([x, w, y]) => path(poly([[x, 960], [x + 26, y + 70], [x + 60, y], [x + w - 50, y + 6], [x + w - 20, y + 90], [x + w + 20, 960]]), "#D98F6A", 5) + path(poly([[x + w * 0.62, y + 4], [x + w - 50, y + 6], [x + w - 20, y + 90], [x + w + 20, 960], [x + w * 0.7, 960]]), "#A95C50", 0, 'opacity="0.5"') + line(`M${x + 40} ${y + 95}L${x + w - 22} ${y + 100}M${x + 30} ${y + 150}L${x + w - 8} ${y + 158}`, "#A95C50", 5, 'opacity="0.6"')).join("");
  b += path(dune(975, 20, 0.6), "url(#d1)", 5) + ripples(1000, 1030, 6, "#B98546", 11) + mini(385, 992, 0.85, 4) + mini(290, 1004, 0.6, 9) + mini(2330, 985, 0.72, 20);
  b += path(dune(1060, 26, 2.4), "url(#d2)", 7) + ripples(1110, 1260, 24, "#A9692F", 23);
  // wet patch and roots where the water lands
  const bx = 1015, by = 1150; b += `<ellipse cx="${bx + 10}" cy="${by + 18}" rx="190" ry="40" fill="#A9692F"/><ellipse cx="${bx + 5}" cy="${by + 14}" rx="135" ry="25" fill="#7FC8DE" opacity="0.75"/>`;
  // the palm: whips out of the sand, sideways, round and up behind Haru
  const hx = 1872, hy = 702, tip = [1910, 822];
  b += [[-3.0, 330, 0.1], [-2.62, 330, 0.12], [-2.2, 330, 0.12], [-1.82, 340, 0.1], [-1.42, 345, 0.08], [-1.02, 335, 0.12], [-0.6, 330, 0.16], [-0.2, 320, 0.22], [0.2, 300, 0.2]].map(([a, l, d], i) => frond(tip[0], tip[1], a, l * (i === 0 ? 0.72 : i === 1 ? 0.88 : 1), 62, i % 2 ? "#58A84F" : "#3F8F4C", "#1F5E43", d, 31 + i)).join("");
  b += tube([[[bx + 30, by + 10], [bx + 190, by - 150], [1500, 1235], [1760, 1190]], [[1760, 1190], [2050, 1140], [2150, 850], [1935, 800]]], 118, 54, "#B87640", "#6E3F26", "#E8AF6C", { rings: 25 });
  // sand thrown up at the root
  b += path(curve([[bx - 95, by + 34], [bx - 60, by + 2], [bx - 12, by + 6], [bx + 30, by - 34], [bx + 78, by - 12], [bx + 122, by - 22], [bx + 158, by + 22], [bx + 190, by + 40], [bx + 120, by + 66], [bx + 20, by + 72], [bx - 60, by + 60]], true), "#F0C987", 7) + line(`M${bx + 40} ${by + 6}q26 6 34 28M${bx + 112} ${by + 12}q20 4 26 22`, "#C98B45", 6) + line(`M${bx - 60} ${by + 40}l-60 26l-20 -8M${bx + 120} ${by + 44}l70 22l26 -10M${bx + 20} ${by + 48}l-10 40l22 20`, "#6E3F26", 7);
  [[-90, -70, 14], [150, -110, 12], [200, -50, 16], [-140, -20, 11], [40, -150, 10]].forEach(([x, y, r]) => { b += `<circle cx="${bx + x}" cy="${by + y}" r="${r}" fill="#F0C987" stroke="${INK}" stroke-width="5"/>`; });
  // Haru, hooked by the collar
  b += spr(3, hx, hy, 236, 6) + tube([[[1996, 838], [1985, 762], [1925, 758], [1922, 846]]], 50, 26, "#B87640", "#6E3F26", "#E8AF6C", { rings: 6 }) + scroll(1716, 588, 0.2, 22) + shadow(1850, 1352, 130, 18);
  b += [[1690, 820], [1706, 880]].map(([x, y], i) => drop(x + 22, y + 20, 13 - i * 2, 40)).join("");
  // Bek and Tamu
  b += shadow(690, 1290, 110) + shadow(870, 1302, 100) + ghost(2, 592, 752, 180, "g1") + swoosh(640, 748, 158, -2.5, -1.25) + spr(1, 700, 758, 194) ;
  b += spr(0, 876, 776, 192);
  b += water(`M1052 868C1064 850 1092 856 1092 880C1096 960 1086 1040 1078 ${by + 6}C1060 ${by + 22} 1030 ${by + 20} 1020 ${by + 6}C1040 1040 1052 960 1052 868Z`, [`M1070 890C1072 970 1062 1050 1052 ${by - 20}`]) + water(burst(1048, by + 14, 34, 66, 5, 5, Math.PI, Math.PI * 2, 0.9), []) + drop(968, by - 70, 13, -20) + drop(1130, by - 60, 11, 30);
  b += title(cx, 640, 106, "#FFF6DF", "#FF9A2E") + T(cx, 818, "Look again. It makes sense.", 45, "Lilita", INK) + T(cx, 868, "Science and human behaviour, in cartoons", 29, "Lilita", INK);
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
  const lamp = (x) => path(`M${x - 10} 1200V470H${x + 10}V1200Z`, "#2F6E68", 7) + path(`M${x - 26} 1215V1170Q${x} 1150 ${x + 26} 1170V1215Z`, "#2F6E68", 7) + path(`M${x - 34} 470L${x - 24} 390H${x + 24}L${x + 34} 470Z`, "#FFE9A8", 7) + path(`M${x - 38} 390L${x} 350L${x + 38} 390Z`, "#2F6E68", 7); b += lamp(215) + lamp(2445);
  // quiet panel behind the words: a big round sun-coloured glow
  b += `<ellipse cx="796" cy="712" rx="312" ry="262" fill="url(#sun)" stroke="${INK}" stroke-width="9"/><ellipse cx="796" cy="712" rx="292" ry="242" fill="none" stroke="#FF9A2E" stroke-width="8"/>`;
  // water jet: hydrant to Haru and past him
  const nx = 1790, ny = 884;
  b += shadow(1230, 1205, 110) + shadow(1440, 1225, 125) + shadow(1750, 1220, 110) + shadow(2060, 1232, 250, 24);
  b += water(`M${nx} ${ny - 26}C1800 ${ny - 60} 1900 ${ny - 40} 2010 ${ny - 34}C2130 ${ny - 30} 2230 ${ny + 10} 2330 ${ny + 120}C2380 ${ny + 190} 2400 ${ny + 260} 2404 ${ny + 330}C2330 ${ny + 300} 2300 ${ny + 230} 2230 ${ny + 170}C2130 ${ny + 110} 2020 ${ny + 118} 1920 ${ny + 104}C1830 ${ny + 92} 1760 ${ny + 60} ${nx} ${ny + 30}Z`, [`M1740 ${ny - 12}C1850 ${ny - 30} 1950 ${ny - 6} 2050 ${ny + 6}`, `M1790 ${ny + 34}C1900 ${ny + 66} 2060 ${ny + 40} 2200 ${ny + 118}`, `M2240 ${ny + 70}C2310 ${ny + 130} 2350 ${ny + 190} 2368 ${ny + 260}`]);
  b += water(burst(2400, 1225, 78, 140, 6, 19, Math.PI, Math.PI * 2, 0.9), []) ;
  b += spr(9, 1930, 706, 224, -52);
  b += water(burst(2092, 930, 52, 98, 9, 41), ["M2064 918q24 -26 52 -12", "M2074 950q24 16 48 4"]);
  // hydrant
  const H = 1745, c = "#D8432F"; b += path(`M${H - 62} 1218V1186H${H + 62}V1218Z`, "#8E2A25", 8) + path(`M${H - 44} 1186V900Q${H - 44} 830 ${H} 826Q${H + 44} 830 ${H + 44} 900V1186Z`, c, 8) + path(`M${H + 14} 836Q${H + 44} 846 ${H + 44} 900V1186H${H + 14}Z`, "#8E2A25", 0, 'opacity="0.5"') + line(`M${H - 24} 890V1150`, "#FF9C7E", 10) + path(`M${H - 56} 918H${H + 56}V944H${H - 56}Z`, "#F1B84A", 7) + path(`M${H - 56} 1130H${H + 56}V1156H${H - 56}Z`, "#F1B84A", 7) + path(`M${H - 16} 828V806H${H + 16}V828Z`, "#F1B84A", 7) + path(`M${H + 34} ${ny - 34}H${H + 66}V${ny + 38}H${H + 34}Z`, "#F1B84A", 7) + `<circle cx="${H}" cy="1040" r="28" fill="#F1B84A" stroke="${INK}" stroke-width="7"/><circle cx="${H}" cy="1040" r="10" fill="${INK}"/>`;
  // Tamu, Bek
  b += ghost(6, 1140, 756, 168, "g2") + swoosh(1186, 752, 146, -2.4, -1.2) + spr(5, 1238, 766, 188) + spr(7, 1412, 748, 200);
  b += scroll(1748, 596, 0.21, -24) + drop(1838, 806, 13, -60) + drop(1850, 985, 13, -110) + drop(2170, 830, 17, 60) + drop(2230, 760, 12, 40);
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
const pfpB = () => { const T1 = [1, 204, 312, 272, -5], B1 = [3, 596, 312, 272, 5]; return `<rect width="800" height="800" fill="#FFC53D"/>` + face(...T1) + face(...B1) + water(burst(400, 420, 105, 265, 9, 8, -Math.PI / 2 - 0.35, Math.PI * 1.5 - 0.35), ["M352 398q46 -34 96 0", "M364 432q34 22 72 0"], 12) + face(2, 400, 612, 272) + headOnly(...T1) + headOnly(...B1) + drop(330, 70, 20, -15) + drop(462, 60, 17, 15) + drop(172, 590, 24, -35) + drop(632, 590, 24, 35); };
const svg = (w, h, b) => `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${defs}${b}</svg>`;
await Promise.all([shot(svg(2560, 1440, desert()), 2560, 1440, `${out}/banner-1-desert.png`), shot(svg(2560, 1440, city()), 2560, 1440, `${out}/banner-2-city.png`), shot(svg(800, 800, pfpA()), 800, 800, `${out}/profile-A-tamu.png`), shot(svg(800, 800, pfpB()), 800, 800, `${out}/profile-B-trio.png`)]);
