// Double Take · the upgraded cast: Tamu, Boss Haru, Bek. Pure functions of a pose + face; original designs.
import { INK, SKIN, SKIN_SH, sh, hi, mix, part, line, ell, g, tube, hand, arm, eye, brow, MOUTHS, drop, star, steam, flushInner, cheeks } from "./kit.mjs";
const HEAD = { get shade() { return SKIN_SH; }, dx: -16, dy: -14, blur: 16, light: false, sw: 10 };
const flushOf = (fl, y0, y1) => fl ? flushInner(fl[0], fl[1], y0, y1) : "";
function face(F, o) { // o: ex eye offset x, ey, rx, ry, by brow y, bw, bt, bc, my mouth y, ms mouth scale, iris
  const t = F.turn ?? 0, sx = t * o.shift, n = 1 - Math.abs(t) * .16, L = t < 0 ? n : 1, R = t > 0 ? n : 1, es = F.es ?? 1, e = F.eye ?? {}, eL = { ...e, ...F.eyeL }, eR = { ...e, ...F.eyeR };
  const gap = o.ex * (1 + (es - 1) * .75), b = F.brow ?? {}, dy = F.eyDy ?? 0;
  return g(`translate(${sx} 0)`, [
    eye(-gap * L, o.ey + dy, o.rx * es * L, o.ry * es * (F.esy ?? 1), { iris: o.iris, ...eL, shut: eL.shut }),
    eye(gap * R, o.ey + dy, o.rx * es * R, o.ry * es * (F.esy ?? 1), { iris: o.iris, ...eR, la: -(eR.la ?? 0) || (eR.laR ?? 0), shut: eR.shut === "tight" ? "tightR" : eR.shut }),
    F.browTop ? "" : g("scale(-1 1)", brow(gap * L, o.by + (b.y ?? 0) + (b.yL ?? 0), o.bw * L, o.bt, -(b.angL ?? b.ang ?? 0), o.bc)),
    F.browTop ? "" : brow(gap * R, o.by + (b.y ?? 0) + (b.yR ?? 0), o.bw * R, o.bt, -(b.angR ?? b.ang ?? 0), o.bc),
  ].join("")) + (o.mid?.(sx * 1.25) ?? "") + g(`translate(${sx * 1.15 + (F.mx ?? 0)} ${o.my + (F.my ?? 0)}) scale(${o.ms * (F.ms ?? 1)})`, MOUTHS[F.mouth ?? "smile"]()) + (o.over?.(sx * 1.25) ?? "");
}
const browsTop = (F, o) => { if (!F.browTop) return ""; const gap = o.ex * (1 + ((F.es ?? 1) - 1) * .75), b = F.brow ?? {}, y = o.by + (b.y ?? 0); return g(`translate(${(F.turn ?? 0) * o.shift} 0)`, g("scale(-1 1)", brow(gap, y, o.bw * 1.1, o.bt, -(b.ang ?? 0), o.bc, 20)) + brow(gap, y, o.bw * 1.1, o.bt, -(b.ang ?? 0), o.bc, 20)); };
const sandal = (x, dir, col, s = 1, rot = 0) => g(`translate(${x} 0) scale(${dir * s} ${s}) rotate(${rot})`, part("M-20 -26Q8 -34 30 -20Q58 -14 56 -4H-22Z", SKIN, { shade: SKIN_SH, sw: 8 }) + part("M-26 -7H62Q64 6 54 6H-20Q-28 4 -26 -7Z", col, { sw: 7 }) + line("M-22 -24Q-6 -18 8 -31M22 -7Q26 -16 36 -20", 8, INK) + line("M-22 -24Q-6 -18 8 -31M22 -7Q26 -16 36 -20", 3.5, hi(col)));

// ============================================================ TAMU: small, bell-shaped, onion headwrap with flying tails, water jug
export function tamuHead(F = {}) {
  const jaw = F.jaw ?? 0, lift = F.lift ?? 0, hw = "#EFA52B";
  const head = `M-122 -8C-124 ${-74 - lift * .6} -72 ${-112 - lift * .75} 0 ${-112 - lift * .75}C72 ${-112 - lift * .75} 124 ${-74 - lift * .6} 122 -8C120 ${52 + jaw * .7} 70 ${98 + jaw} 0 ${98 + jaw}C-70 ${98 + jaw} -120 ${52 + jaw * .7} -122 -8Z`;
  const tail = (d) => part(d, hw, { inner: line("M150 -60Q190 -30 210 30", 5, "#FFF0C2", .0) });
  const w = F.wind ?? 0;
  const tails = g(`translate(112 -52) rotate(${-w * 60})`, part("M0 0Q52 -8 84 34Q92 62 116 74Q76 92 46 62Q22 40 -4 22Z", hw) + g(`rotate(${22 - w * 8})`, part("M0 4Q40 14 58 58Q58 88 78 108Q36 108 18 74Q6 44 -14 20Z", sh(hw, .12))) + line("M30 16Q54 30 70 56M20 48Q30 70 44 84", 4.5, "#FFE9B0"));
  const wrap = g(`translate(0 ${-lift}) rotate(${F.wrapRot ?? 0})`,
    g(`rotate(${w * 10} 0 -140)`, part("M4 -134Q-34 -150 -58 -196Q-72 -226 -112 -232Q-104 -178 -78 -150Q-50 -122 -4 -118Z", hw, { inner: line("M-12 -128Q-60 -156 -92 -212", 5, sh(hw, .45)) }) + part("M-6 -134Q8 -176 36 -204Q60 -226 62 -258Q100 -222 88 -178Q70 -132 14 -116Z", hw, { inner: line("M10 -128Q48 -170 72 -226", 5, sh(hw, .45)) }))
    + part("M-126 -34Q-136 -128 -20 -140Q118 -146 126 -36Q70 -76 0 -76Q-70 -76 -126 -34Z", hw, { inner: line("M-122 -66Q-60 -116 40 -132M-112 -92Q-50 -132 10 -138", 5, sh(hw, .42)) + line("M-118 -46Q-60 -92 0 -92Q66 -92 120 -48", 6, "#FFE9B0") })
    + part("M-28 -142Q-34 -112 -14 -104Q8 -98 26 -108Q38 -128 22 -146Q-4 -158 -28 -142Z", hw, { sw: 8, inner: line("M-14 -146Q-8 -126 -12 -108M10 -148Q10 -128 12 -106", 4.5, sh(hw, .45)) })
    + part("M92 -72Q116 -92 132 -66Q138 -42 116 -34Q92 -36 92 -72Z", hw, { sw: 8 })
    + part(ell(0, -84, 16, 14), "#19B7AE", { sw: 7, dx: -5, dy: -5, blur: 3 }) + `<circle cx="-5" cy="-88" r="4" fill="#fff"/>`);
  return g(`translate(0 ${-lift})`, g(`rotate(${F.wrapRot ?? 0})`, tails))
    + part(ell(-120, 6, 17, 22), SKIN, { ...HEAD, sw: 8 }) + part(ell(120, 6, 17, 22), SKIN, { ...HEAD, sw: 8 })
    + part(head, SKIN, { ...HEAD, inner: cheeks((F.turn ?? 0) * 20, 44, 26, F.cheek ?? .32, 78) + flushOf(F.flush, 110 + jaw, -60) })
    + g(`translate(0 14) scale(1 ${1 + lift * .0062}) translate(0 -14)`, part(`M-124 14Q-132 -66 -84 -98Q-40 -124 0 -122Q40 -124 84 -98Q132 -66 124 14L104 2Q106 -36 96 -76Q40 -106 0 -106Q-40 -106 -96 -76Q-106 -36 -104 2Z`, "#4A2A22", { sw: 8, light: false }))
    + face(F, { ex: 45, ey: 0, rx: 37, ry: 43, by: -57, bw: 32, bt: 19, bc: "#4A2A22", my: 62, ms: .62, shift: 26, iris: "#1C9C94", mid: x => line(`M${x - 5} 34q6 7 12 0`, 6) })
    + wrap + (F.jugHat ? jug(0, -170, 180, 1.12) + drop(-92, -66, .7) + drop(96, -30, .8) + drop(-118, 40, .6) : "") + browsTop(F, { ex: 47, by: -58, bw: 32, bt: 19, bc: "#4A2A22", shift: 26 });
}
export const jug = (x, y, r, s = 1, inner = "") => g(`translate(${x} ${y}) rotate(${r}) scale(${s})`, inner
  + line("M-40 -50Q-84 -48 -66 0", 19) + line("M-40 -50Q-84 -48 -66 0", 9, "#2C86D8")
  + part("M-26 -84Q-24 -62 -40 -50Q-72 -26 -64 18Q-54 58 -30 62H30Q54 58 64 18Q72 -26 40 -50Q24 -62 26 -84Z", "#2C86D8", { inner: `<path d="M-90 -20H90V24H-90Z" fill="#F6E6C4"/>` + line("M-80 6Q-66 -16 -52 2T-24 2T4 2T32 2T60 2T90 2", 8, "#E2622E") + line("M-90 -21H90M-90 25H90", 5) })
  + part("M-36 -96Q0 -106 36 -96Q40 -80 34 -78Q0 -70 -34 -78Q-40 -80 -36 -96Z", "#49A6EE", { sw: 8 }) + `<ellipse cx="0" cy="-91" rx="24" ry="5" fill="${INK}"/>`);
export const splash = (x, y, s = 1, r = 0) => g(`translate(${x} ${y}) rotate(${r}) scale(${s})`, part("M-18 0Q-30 -50 -66 -74Q-34 -78 -20 -58Q-34 -112 -14 -150Q-2 -112 6 -92Q18 -124 52 -132Q34 -100 32 -66Q54 -84 84 -72Q36 -44 18 0Z", "#58BDF2", { shade: "#2C86D8", sw: 8, inner: line("M-6 -20Q-12 -70 -10 -110M14 -24Q22 -70 34 -96", 6, "#DDF5FF") }) + drop(-52, -118, .55, -30) + drop(70, -124, .6, 30) + drop(8, -176, .5));
export function tamu(P = {}) {
  const F = P.face ?? {}, teal = "#12968C", br = "#9A5A2A", oc = "#EFA52B", t = P.tilt ?? 0;
  const legs = (P.legs ?? [[-40, -120, -50, -14], [40, -120, 50, -14]]).map(([a, b, c, d], i) => tube(`M${a} ${b}L${c} ${d}`, 26, SKIN) + g(`translate(${c} ${d + 12})`, sandal(0, i ? 1 : -1, "#8A4B2A", .82, P.toe ?? 0))).join("");
  const skirt = part("M-80 -232C-100 -190 -122 -140 -126 -98Q-70 -78 -14 -96L0 -150L14 -96Q70 -78 126 -98C122 -140 100 -190 80 -232Z", br, { inner: line("M-52 -216Q-72 -160 -80 -92M52 -216Q72 -160 80 -92M0 -230V-150M-22 -206Q-30 -180 -44 -168M24 -206Q32 -180 46 -168", 5, sh(br, .5)) + line("M-130 -110Q-70 -90 -10 -108M130 -110Q70 -90 10 -108", 10, oc) + `<path d="M56 -182H96V-140H56Z" fill="#C98A4A" stroke="${INK}" stroke-width="4.5"/>` + line("M50 -172h11M50 -152h11M91 -172h11M91 -152h11", 3.5, "#FFE9B0") });
  const top = part("M-60 -372C-78 -340 -84 -270 -92 -222Q0 -196 92 -222C84 -270 78 -340 60 -372Q0 -396 -60 -372Z", teal, { inner:
    `<path d="M-110 -262Q0 -232 110 -262V-236Q0 -206 -110 -236Z" fill="#0A6B70"/>` + line("M-96 -248Q-84 -262 -72 -243T-48 -236T-24 -231T0 -229T24 -231T48 -236T72 -243T96 -250", 6, "#A9F0E2")
    + `<path d="M-40 -392Q-34 -352 -8 -348V-318H8V-348Q34 -352 40 -392Z" fill="${SKIN}"/>` + line("M-42 -392Q-36 -352 -8 -348V-318H8V-348Q36 -352 42 -392", 16) + line("M-42 -392Q-36 -352 -8 -348V-318H8V-348Q36 -352 42 -392", 8, "#FFE9B0") + line("M0 -306V-270", 4, sh(teal, .5)) })
    + line("M-52 -372Q-6 -300 74 -236", 17) + line("M-52 -372Q-6 -300 74 -236", 8, "#C98A4A") + line("M-52 -372Q-6 -300 74 -236", 8, "#7E4A22").replace("/>", ' stroke-dasharray="1 14"/>');
  const sash = part("M-94 -236Q0 -208 94 -236L98 -204Q0 -174 -98 -204Z", oc, { inner: line("M-96 -218Q0 -190 96 -218", 5, sh(oc, .4)) })
    + part("M-58 -204Q-74 -160 -86 -140Q-66 -132 -52 -140Q-44 -170 -40 -200Z", oc) + part("M-46 -204Q-40 -170 -44 -128Q-22 -124 -14 -134Q-18 -170 -28 -204Z", hi(oc, .2)) + part(ell(-46, -206, 19, 15), oc, { sw: 8 });
  const gourd = g("translate(88 -196) rotate(-8)", part("M-11 -34Q-8 -14 -22 0Q-34 30 0 38Q34 30 22 0Q8 -14 11 -34Z", "#D98A3D", { sw: 8, dx: -6, dy: -6 }) + part("M-9 -44H9V-30H-9Z", "#6B3A20", { sw: 6 }));
  const A = o => ({ w: 25, sleeve: teal, sw: 48, sl: .42, cuff: oc, hs: .86, ...o });
  const aL = arm([-60, -340], ...(P.armL ?? [[-108, -278], [-84, -214]]), A({ flip: -1, ...P.armLo })), aR = arm([60, -340], ...(P.armR ?? [[112, -290], [120, -232]]), A({ ...P.armRo }));
  const hd = g(`translate(${P.hx ?? 0} ${-452 + (P.hy ?? 0)}) rotate(${P.hr ?? 0}) scale(${P.hs ?? 1})`, tamuHead(F));
  return g(`translate(0 ${-(P.jump ?? 0)}) rotate(${t})`, `<g>${P.behind ?? ""}</g>` + (P.armLBack ? aL : "") + (P.armRBack ? aR : "") + legs + skirt + top + sash + gourd + (P.mid ?? "") + (P.armLBack ? "" : aL) + (P.handsOver ? hd : "") + (P.armRBack ? "" : aR) + (P.handsOver ? "" : hd) + (P.front ?? ""));
}

// ============================================================ BOSS HARU: a huge barrel, handlebar mustache, jewelled collar, three spring hairs
export function haruHead(F = {}) {
  const jaw = (F.jaw ?? 0) + 22, hl = F.hairLift ?? 0, br = "#3B2230";
  const head = `M-112 -70C-108 -138 -58 -164 0 -164C58 -164 108 -138 112 -70C118 -30 166 -6 164 56C162 ${112 + jaw * .8} 92 ${132 + jaw} 0 ${132 + jaw}C-92 ${132 + jaw} -162 ${112 + jaw * .8} -164 56C-166 -6 -118 -30 -112 -70Z`;
  const hair = (x, r, h) => { const H = h + hl; const d = hl ? `M${x} -158q-16 ${-H * .2} 4 ${-H * .3}t-2 ${-H * .28}t4 ${-H * .3}` : `M${x} -158C${x + r * .1} ${-158 - H} ${x + r} ${-168 - H} ${x + r * 1.15} ${-150 - H * .62}C${x + r * 1.1} ${-134 - H * .55} ${x + r * .72} ${-140 - H * .5} ${x + r * .8} ${-156 - H * .55}`; return line(d, 12); };
  const m = F.must ?? 0; // mustache tips: 0 rest, 1 blown up
  const half = `M0 6C22 -16 58 -14 84 8C108 26 138 ${20 - m * 40} 146 ${-8 - m * 60}C152 ${-34 - m * 60} 122 ${-42 - m * 58} 118 ${-22 - m * 52}C130 ${-26 - m * 50} 132 ${-8 - m * 40} 120 ${-4 - m * 30}C150 ${40 - m * 70} 76 58 40 38C22 30 8 26 0 24Z`;
  const must = x => g(`translate(${x} ${44 + (F.mustY ?? 0)})`, g("scale(-1 1)", part(half, br, { sw: 6, dx: -5, dy: -8, blur: 3 })) + part(half, br, { sw: 6, dx: -5, dy: -8, blur: 3 }) + line("M20 6Q50 0 76 18M-20 6Q-50 0 -76 18", 5, "#7C5266"));
  const nose = x => part(`M${x - 15} -14Q${x - 40} 20 ${x - 34} 38Q${x - 18} 52 ${x} 45Q${x + 18} 52 ${x + 34} 38Q${x + 40} 20 ${x + 15} -14Q${x} -26 ${x - 15} -14Z`, mix(SKIN, "#F0A47C", .4), { sw: 7, dx: -6, dy: -7, blur: 3, light: false, shade: mix(SKIN_SH, "#D07A66", .45) }) + line(`M${x - 17} 38q6 -7 12 0M${x + 5} 38q6 -7 12 0`, 5);
  const ear = s => g(`translate(${s * 148} 12) scale(${s} 1)`, part("M-18 -22Q18 -44 30 -10Q34 24 -8 34Z", SKIN, { ...HEAD, sw: 9 }) + line("M2 -14Q16 -8 6 14", 5) + part(ell(12, 46, 13, 15), "#FFC83A", { sw: 7, dx: -4, dy: -4, blur: 3 }));
  return hair(-20, -62, 66) + hair(0, 40, 92) + hair(22, 74, 60) + ear(-1) + ear(1)
    + part(head, SKIN, { ...HEAD, inner: cheeks((F.turn ?? 0) * 24, 60, 34, F.cheek ?? .5, 116) + line(`M-60 ${118 + jaw}Q0 ${142 + jaw} 60 ${118 + jaw}`, 6, "#C9A2B4") + flushOf(F.flush, 140 + jaw, -120) })
    + face(F, { ex: 52, ey: -36, rx: 40, ry: 44, by: -96, bw: 46, bt: 24, bc: br, my: 108, ms: .98, shift: 28, iris: "#8A4B1E", mid: () => "", over: x => must(x) + nose(x) + (F.scope ? g(`translate(${x * .8 + 56} -36)`, part(ell(0, 0, 66, 64), "#F3DDB0", { sw: 9, inner: `<circle r="56" fill="none" stroke="#C99C5E" stroke-width="5"/>` }) + `<circle r="48" fill="#2A1522"/>` + eye(0, 2, 40, 40, { iris: "#8A4B1E", pr: .62, px: .1 }) + line("M58 -26Q82 -30 96 -12M62 14Q84 14 98 26", 5, "#C99C5E")) + g(`translate(${x * .8 + 118} 40) rotate(-24)`, hand(0, 60, 0, "grip", 1.1)) : "") });
}
export const scroll = (x, y, r, s = 1) => g(`translate(${x} ${y}) rotate(${r}) scale(${s})`, part("M-20 -96H20V96H-20Z", "#F3DDB0", { inner: line("M-30 -40L30 -20M-30 0L30 20M-30 40L30 60", 4, "#C99C5E"), sw: 8 }) + part("M-26 -14H26V14H-26Z", "#C7372F", { sw: 7 }) + part(ell(0, -96, 21, 9), "#FFF2D2", { sw: 7, light: false }) + part(ell(0, 96, 21, 9), "#D9B478", { sw: 7, light: false }) + line("M-8 -96q8 -5 14 1", 4));
export function haru(P = {}) {
  const F = P.face ?? {}, blue = "#2C62D6", red = "#C7372F", gold = "#FFC02E", bk = "#5E3322";
  const legs = (P.legs ?? [[-78, -120, -88, -16], [78, -120, 88, -16]]).map(([a, b, c, d], i) => tube(`M${a} ${b}L${c} ${d}`, 48, SKIN) + g(`translate(${c} ${d + 14}) scale(${i ? 1 : -1} 1)`, part("M-36 -70Q-4 -80 30 -70Q30 -50 44 -44Q80 -38 80 -6V4H-36Q-44 -30 -36 -70Z", bk, { sw: 9, inner: line("M-44 -8H90", 13, "#3A2018") + line("M-40 -58Q0 -48 34 -58", 12, gold) + line("M26 -44Q36 -34 30 -20", 5, sh(bk, .5)) }))).join("");
  const skirt = part("M-186 -346C-200 -250 -190 -160 -182 -96Q-120 -72 -60 -88Q0 -72 60 -88Q120 -72 182 -96C190 -160 200 -250 186 -346Z", red, { blur: 30, dx: -34, dy: -8, inner: line("M-110 -330Q-122 -200 -112 -84M-44 -330Q-46 -200 -40 -80M44 -330Q46 -200 40 -80M110 -330Q122 -200 112 -84", 6, sh(red, .5)) + line("M-200 -122Q-120 -96 -60 -112Q0 -96 60 -112Q120 -96 200 -122", 20) + line("M-200 -122Q-120 -96 -60 -112Q0 -96 60 -112Q120 -96 200 -122", 12, gold) });
  const lap = s => g(`scale(${s} 1)`, part("M34 -680Q120 -664 118 -600Q104 -470 74 -330L44 -330Q58 -480 22 -600Z", mix(blue, "#122A7A", .45), { sw: 8, inner: line("M30 -604Q66 -480 52 -326", 13, gold) + line("M30 -604Q66 -480 52 -326", 3, "#B97A14") }));
  const body = part("M-150 -664C-214 -620 -246 -500 -230 -420C-224 -372 -204 -346 -190 -330Q0 -296 190 -330C204 -346 224 -372 230 -420C246 -500 214 -620 150 -664Q0 -704 -150 -664Z", blue, { sw: 11, dx: -34, dy: -16, blur: 30, inner: `<path d="M-46 -700H46L64 -300H-64Z" fill="#F7E3BC"/><path d="M8 -700H46L64 -300H24Z" fill="#DDBE9C"/>` + [-548, -492, -436].map(y => `<circle cx="0" cy="${y}" r="13" fill="${gold}" stroke="${INK}" stroke-width="6"/><circle cx="-4" cy="${y - 4}" r="3.5" fill="#fff"/>`).join("") + line("M-190 -560Q-214 -480 -196 -400M176 -520Q196 -460 180 -390M-150 -470Q-160 -430 -148 -390", 6, sh(blue, .5)) }) + lap(-1) + lap(1);
  const belt = part("M-216 -386Q0 -340 216 -386L210 -318Q0 -274 -210 -318Z", bk, { inner: line("M-214 -372Q0 -326 214 -372M-210 -330Q0 -286 210 -330", 4, "#D9A066").replace("/>", ' stroke-dasharray="12 11"/>') }) + part(ell(0, -330, 50, 46), gold, { sw: 9, inner: `<circle cx="0" cy="-330" r="34" fill="none" stroke="#B97A14" stroke-width="5"/>` }) + part(ell(0, -330, 21, 19), "#19B7AE", { sw: 7, dx: -5, dy: -5, blur: 3 }) + `<circle cx="-7" cy="-336" r="5" fill="#fff"/>` + g("translate(140 -310) rotate(-6)", part("M-36 -18H36L40 44Q0 62 -40 44Z", "#8A5230", { sw: 8 }) + part("M-38 -22H38L34 10Q0 30 -34 10Z", bk, { sw: 7 }) + `<circle cx="0" cy="12" r="8" fill="${gold}" stroke="${INK}" stroke-width="5"/>`);
  const n = 11; let segs = ""; for (let i = 0; i < n; i++) { const a = Math.PI * (.07 + .86 * i / (n - 1)), x = -Math.cos(a) * 150, y = -668 + Math.sin(a) * 84; segs += `<g transform="translate(${x} ${y}) rotate(${90 - a * 180 / Math.PI})"><path d="M-15 -16H15L0 22Z" fill="${["#D6402F", "#19B7AE"][i % 2]}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/></g>`; }
  const collar = part("M-172 -690C-196 -640 -150 -556 0 -552C150 -556 196 -640 172 -690Q0 -740 -172 -690Z", gold, { inner: line("M-128 -690Q-118 -616 0 -608Q118 -616 128 -690", 8, "#B97A14") + segs + line("M-172 -640Q-120 -566 0 -563Q120 -566 172 -640", 6, "#FFE79A").replace("/>", ' stroke-dasharray="2 14"/>') });
  const A = o => ({ w: 46, sleeve: blue, sw: 92, sl: .66, cuff: gold, hs: 1.35, ...o });
  const aL = arm([-164, -604], ...(P.armL ?? [[-282, -480], [-206, -384]]), A({ flip: -1, ...P.armLo })), aR = arm([164, -604], ...(P.armR ?? [[282, -480], [206, -384]]), A({ ...P.armRo }));
  const hd = g(`translate(${P.hx ?? 0} ${-770 + (P.hy ?? 0)}) rotate(${P.hr ?? 0}) scale(${P.hs ?? 1})`, haruHead(F));
  return g(`translate(0 ${-(P.jump ?? 0)}) rotate(${P.tilt ?? 0})`, (P.behind ?? "") + (P.armLBack ? aL : "") + (P.armRBack ? aR : "") + legs + skirt + body + belt + (P.mid ?? "") + collar + (P.handsOver ? hd : "") + (P.armLBack ? "" : aL) + (P.armRBack ? "" : aR) + (P.handsOver ? "" : hd) + (P.front ?? ""));
}

// ============================================================ BEK: a bean pole, flame hair, open vest, neckerchief, mallet, reed
export function bekHead(F = {}) {
  const jaw = F.jaw ?? 0, hs = F.hairS ?? 1, hc = "#3A2230";
  const head = `M-88 -30C-90 ${-100 - (F.lift ?? 0) * .7} -54 ${-128 - (F.lift ?? 0)} 0 ${-128 - (F.lift ?? 0)}C54 ${-128 - (F.lift ?? 0)} 90 ${-100 - (F.lift ?? 0) * .7} 88 -30C88 30 70 ${84 + jaw * .8} 46 ${112 + jaw}Q0 ${140 + jaw} -46 ${112 + jaw}C-70 ${84 + jaw * .8} -88 30 -88 -30Z`;
  const flameP = `M-98 -40C-124 -86 -118 -120 -142 -146C-112 -148 -98 -138 -88 -124C-104 -176 -96 -214 -122 -246C-78 -236 -52 -202 -44 -172C-40 -220 -22 -262 14 -292C12 -250 26 -218 34 -186C52 -218 82 -232 120 -234C96 -202 100 -166 92 -128C110 -140 126 -140 146 -134C116 -108 116 -80 98 -40C84 -74 70 -92 48 -84C34 -104 14 -104 2 -84C-14 -102 -34 -102 -46 -80C-66 -92 -84 -74 -98 -40Z`;
  const flame = g(`translate(0 ${-(F.lift ?? 0)}) translate(0 -40) scale(${1 + (hs - 1) * .25} ${hs}) translate(0 40)`, part(flameP, hc, { dx: -10, dy: -6, blur: 3, inner: line("M-74 -100Q-86 -170 -96 -210M-18 -112Q-20 -190 2 -246M56 -110Q58 -170 88 -208M-104 -96Q-112 -120 -122 -134M100 -92Q108 -112 122 -122", 9, "#8A5468") }));
  const ear = s => g(`translate(${s * 84} -4) scale(${s} 1)`, part("M-8 -26Q34 -58 46 -24Q48 10 -4 30Z", SKIN, { ...HEAD, sw: 8 }) + line("M8 -16Q28 -26 28 -10Q26 4 10 8", 5));
  const nose = x => part(`M${x - 8} -10Q${x + 40} 14 ${x + 38} 26Q${x + 30} 38 ${x - 10} 32`, "#FBC7A8", { sw: 7, shade: "#DE9A9C", dx: -5, dy: -6, blur: 3, light: false });
  const reed = F.reed === false ? "" : g(`translate(${(F.turn ?? 0) * 26 + 26} ${76 + (F.my ?? 0)}) rotate(${F.reedR ?? 0})`, line("M0 0Q34 -4 74 -26", 13) + line("M0 0Q34 -4 74 -26", 6, "#8CCB3F") + part("M70 -24Q82 -56 112 -58Q104 -26 74 -22Z", "#6DB23A", { sw: 6, dx: -4, dy: -4, blur: 3 }));
  const shades = F.shades ? g(`translate(${(F.turn ?? 0) * 22} -32)`, line("M-92 -8L-70 -12M92 -8L70 -12", 12) + [-42, 42].map(x => part(`M${x - 40} -30H${x + 40}Q${x + 42} 30 ${x} 32Q${x - 42} 30 ${x - 40} -30Z`, "#8A5230", { sw: 8, inner: `<rect x="${x - 27}" y="-10" width="54" height="16" rx="8" fill="#1C0F18"/>` + line(`M${x - 24} -20H${x + 22}`, 4, "#D9A066") })).join("") + line("M-6 -20H6", 14)) : "";
  return ear(-1) + ear(1) + part(head, SKIN, { ...HEAD, inner: cheeks((F.turn ?? 0) * 18, 34, 22, F.cheek ?? .4, 58) + flushOf(F.flush, 130 + jaw, -90) })
    + g(`translate(${(F.turn ?? 0) * 18} 0)`, [[-62, 30], [-50, 40], [-68, 44], [60, 30], [50, 42], [68, 43]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="3.6" fill="#C9805E"/>`).join(""))
    + face(F, { ex: 38, ey: -34, rx: 33, ry: 41, by: -92, bw: 31, bt: 15, bc: hc, my: 76, ms: .6, shift: 20, iris: "#3E9B4F", mid: nose }) + shades + flame + reed + browsTop(F, { ex: 38, by: -92, bw: 31, bt: 15, bc: hc, shift: 20 });
}
export const mallet = (x, y, r, s = 1) => g(`translate(${x} ${y}) rotate(${r}) scale(${s})`, part("M-8 -20H8L10 92H-10Z", "#C98A4A", { sw: 7, dx: -4, dy: -3, blur: 3 }) + part("M-46 -62Q0 -70 46 -62V-16Q0 -8 -46 -16Z", "#9A5A2A", { sw: 8, inner: line("M-30 -70V-8M30 -70V-8", 6, "#5E3322") }));
export function bek(P = {}) {
  const F = P.face ?? {}, gr = "#3DA653", cr = "#FBEBCB", dk = "#23603A", vest = "#8E4F2C", or = "#F2722B";
  const legs = (P.legs ?? [["M-30 -350Q-48 -200 -44 -84", -44], ["M30 -350Q52 -200 46 -84", 46]]).map(([d, x, y = 0, r = 0], i) => { const ey = d.match(/(-?\d+)$/)[1] * 1; return tube(`M${x} ${ey - 10}V${y - 20}`, 24, SKIN) + g(`translate(0 ${y - 2})`, sandal(x, i ? 1 : -1, "#C98A4A", .95, r)) + tube(d, 62, dk) + tube(d, 70, cr, { from: .9, to: .99 }) + (i ? "" : g(`translate(${x + 2} ${ey - 128}) rotate(-8)`, part("M-19 -19H19V19H-19Z", "#5FAE5B", { sw: 5, dx: -4, dy: -4, blur: 3 }) + line("M-26 -10h12M-26 8h12M14 -10h12M14 8h12", 4, cr))); }).join("");
  const hip = part("M-62 -392H62Q70 -340 62 -310Q30 -290 0 -322Q-30 -290 -62 -310Q-70 -340 -62 -392Z", dk);
  let str = ""; for (let y = -668; y < -360; y += 56) str += `<path d="M-120 ${y}Q0 ${y + 22} 120 ${y}V${y + 28}Q0 ${y + 50} -120 ${y + 28}Z" fill="${gr}"/>`;
  const body = part("M-58 -668C-72 -580 -60 -460 -64 -372Q0 -350 64 -372C60 -460 72 -580 58 -668Q0 -690 -58 -668Z", cr, { inner: str });
  const v = s => g(`scale(${s} 1)`, part("M28 -684Q66 -682 74 -650Q88 -520 84 -384Q60 -366 34 -376Q46 -480 26 -590Z", vest, { sw: 8, inner: line("M44 -372Q56 -480 38 -590", 4, "#E2AE74").replace("/>", ' stroke-dasharray="9 9"/>') }) + part("M26 -684L64 -640L40 -590L22 -610Z", "#A9683C", { sw: 7, dx: -4, dy: -4, blur: 3 }) + [-540, -490, -440].map(y => `<circle cx="48" cy="${y}" r="7.5" fill="#FFC83A" stroke="${INK}" stroke-width="4.5"/>`).join(""));
  const pocket = part("M50 -468H82V-420Q66 -410 50 -420Z", "#A9683C", { sw: 6, dx: -3, dy: -3, blur: 3 });
  const belt = line("M-68 -384Q0 -360 68 -384", 24) + line("M-68 -384Q0 -360 68 -384", 14, "#E2B878") + line("M-68 -384Q0 -360 68 -384", 14, "#9A6A36").replace("/>", ' stroke-dasharray="3 13" stroke-linecap="butt"/>') + line("M-10 -370Q-24 -340 -20 -316M-4 -370Q4 -346 -2 -322", 14) + line("M-10 -370Q-24 -340 -20 -316M-4 -370Q4 -346 -2 -322", 6, "#E2B878") + g("translate(-62 -348) rotate(6)", part("M-24 -20H24L28 24Q0 42 -28 24Z", "#C98A4A", { sw: 7 }) + part("M-26 -24H26L22 2Q0 14 -22 2Z", "#9A5A2A", { sw: 6 }));
  const neck = part("M-24 -740H24V-660H-24Z", SKIN, { shade: "#C9A0B8", light: false, dx: -20, dy: 12 });
  const ker = part("M-62 -690Q0 -716 62 -690Q70 -664 48 -654Q28 -606 -2 -580Q-32 -606 -50 -654Q-70 -664 -62 -690Z", or, { inner: line("M-50 -668Q0 -644 50 -668", 6, "#FFD9A0") + [[-16, -636], [14, -636], [-2, -612]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="#FFE9B0"/>`).join("") }) + g(`translate(-54 -676) rotate(${(P.wind ?? 0) * 50})`, part("M0 -8Q-36 -20 -54 4Q-34 14 -4 12Z", or, { sw: 7 }) + part("M0 4Q-30 14 -34 42Q-10 36 6 14Z", sh(or, .12), { sw: 7 }));
  const A = o => ({ w: 23, sleeve: cr, stripes: gr, sw: 38, sl: .62, cuff: null, hs: 1, ...o });
  const aL = arm([-62, -640], ...(P.armL ?? [[-128, -520], [-62, -412]]), A({ flip: -1, ...P.armLo })), aR = arm([62, -640], ...(P.armR ?? [[128, -520], [96, -420]]), A({ ...P.armRo }));
  const hd = g(`translate(${P.hx ?? 0} ${-826 + (P.hy ?? 0)}) rotate(${P.hr ?? 0}) scale(${P.hs ?? 1})`, bekHead(F));
  return g(`translate(0 ${-(P.jump ?? 0)}) rotate(${P.tilt ?? 0})`, (P.behind ?? "") + (P.armLBack ? aL : "") + (P.armRBack ? aR : "") + legs + hip + body + v(-1) + v(1) + pocket + belt + (P.noMallet ? "" : mallet(74, -330, 8, .8)) + (P.armLBack ? "" : aL) + (P.armRBack ? "" : aR) + neck + ker + hd + (P.front ?? ""));
}
