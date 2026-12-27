// node gate.mjs [--story ../story.js] [--w 1920 --h 1080] [--no-twist] [--no-hold]   The motion and camera gate (master prompt steps 8 and 10).
// Reads the REAL film (shots, cameras, people, set motion) in the browser, not the text of the plan.
// PASS writes web/gate.json with the film's fingerprint; render.mjs refuses any clip without it.
import { createRequire } from "module"; const { chromium } = createRequire(import.meta.url)("playwright");
import http from "http"; import fs from "fs"; import path from "path";
import { fingerprint } from "./fingerprint.mjs";
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf("--" + k); return i >= 0 ? args[i + 1] : d; };
// FRAME SHAPE (2026-12-27): a widescreen film is measured in a widescreen frame, never in the vertical one
const WIDE = +opt("w", 1080) > +opt("h", 1920), VW = WIDE ? 480 : 270, VH = WIDE ? 270 : 480;
// same short-side angle in both shapes: fov 70 on 9:16 equals about 43 (vertical) on 16:9
const MIN_FOV = WIDE ? 43 : 70, BASE_FOV = WIDE ? 57 : 87.7;
const STORY = opt("story", "../story.js"), NOTWIST = args.includes("--no-twist"), NOHOLD = args.includes("--no-hold");
// the history lives at the repo root (commit it with the film) so every film is compared with the earlier ones
const repoRoot = () => { let d = process.cwd(); while (d !== path.dirname(d)) { if (fs.existsSync(path.join(d, ".git"))) return d; d = path.dirname(d); } return path.dirname(process.cwd()); };
const FILM = opt("film", path.basename(process.cwd()) + (STORY === "../story.js" ? "" : ":" + STORY)), HISTORY = opt("history", path.join(repoRoot(), "stickman-shot-history.json"));
const root = path.resolve("web"), types = { ".js": "text/javascript", ".html": "text/html", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg" };
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const page = await browser.newPage({ viewport: { width: VW, height: VH } });
page.on("pageerror", (e) => { console.error("ERR", e.message); process.exit(2); });
await page.goto(`http://localhost:${srv.address().port}/index.html?w=${VW}&h=${VH}&story=${encodeURIComponent(STORY)}`);
await page.waitForFunction("window.ready === true", { timeout: 180000 });
const shots = await page.evaluate(() => window.shots());
const TYPES = ["hook_mcu", "wide_reveal", "two_shot", "insert_cu", "reaction_cu", "env_move", "birds_eye", "low_angle", "over_shoulder"];
const BEATS = { normal: ["day"], drama: ["golden", "goldenWarm"], decline: ["golden", "goldenWarm"], emotion: ["golden", "goldenWarm"], mystery: ["night"], explanation: ["night"], scheming: ["lamp"], timejump: null, twist: ["night"] };
// Rick's Clips camera moves. Each name is PROVEN from the camera path, so a label alone passes nothing.
const deg = (a, b) => (Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))) * 180) / Math.PI;
const azim = (c) => (Math.atan2(c.pos[0] - c.look[0], c.pos[2] - c.look[2]) * 180) / Math.PI;
const zoomIn = (V, w) => { let best = 1; for (let k = 0; k < V.length; k++) for (let j = k + 1; j < Math.min(V.length, k + w + 1); j++) best = Math.max(best, V[k].size / V[j].size); return best; };
const MOVES = {
  snap_in: (C, V) => {
    let r = 1, K = 0, J = 0; for (let k = 0; k < V.length; k++) for (let j = k + 1; j < Math.min(V.length, k + 25); j++) if (V[k].size / V[j].size > r) { r = V[k].size / V[j].size; K = k; J = j; }
    if (r < 3.5) return "needs a 3.5x close-in within 24 frames (Rick: 3.5-4.5x on a key word)";
    const prog = (t) => Math.log(V[K].size / V[t].size) / Math.log(r); let st = K, half = J, end = J;
    for (let t = K; t <= J; t++) if (prog(t) < 0.05) st = t;
    for (let t = J; t >= st; t--) { if (prog(t) >= 0.5) half = t; if (prog(t) >= 0.95) end = t; }
    return (half - st) / Math.max(1, end - st) <= 0.47 || "needs a fast start and a soft stop (easeOut), not an even zoom"; },
  pull_reveal: (C, V) => V[V.length - 1].size / V[0].size >= 1.7 || "needs to pull back to 1.7x wider or more",
  zoom_hit: (C, V) => { for (let k = 0; k < V.length; k++) for (let j = k + 2; j < Math.min(V.length, k + 6); j++) { const r = V[k].size / V[j].size; if (r >= 1.14 && r <= 1.3 && V[k].size / V[Math.min(V.length - 1, j + 8)].size >= 1.1) return true; } return "needs a 14-26% jump in within 2-5 frames, on the key word"; },
  travel: (C, V) => len(sub(C[C.length - 1].pos, C[0].pos)) / V[0].size >= 0.8 || "needs to fly on into a new place",
  follow: (C, V) => len(sub(C[C.length - 1].look, C[0].look)) / V[0].size >= 0.25 || "the aim point must chase something",
  arc: (C) => Math.abs(((azim(C[C.length - 1]) - azim(C[0]) + 540) % 360) - 180) >= 30 || "needs to swing 30 degrees or more round the subject",
  descend: (C, V) => (C[0].pos[1] - C[C.length - 1].pos[1]) / V[0].size >= 0.35 || "needs to crane down",
  slow_push: (C, V) => { const r = V[0].size / V[V.length - 1].size; return (r >= 1.06 && r <= 1.2) || "needs a gentle 1.06-1.2x push"; },
  whip: (C, V) => { for (let k = 0; k < V.length; k++) for (let j = k + 3; j < Math.min(V.length, k + 18); j++) if (deg(V[k].dir, V[j].dir) >= 20) return true; return "needs a turn of 20 degrees or more within 17 frames"; },
  roll_low: (C) => (C.some((c) => c.pos[1] < c.look[1] && Math.abs(c.roll) >= 0.087)) || "needs a low angle with at least 5 degrees of roll",
};
const WHY = ["surprise", "disbelief", "realisation", "deadpan"];
const hard = []; const usedMoves = {}; let holds = 0, lastHold = -9, pushes = 0;
const events = []; let cuts = 0; const usedTypes = new Set(); const whys = new Map(); const perShot = [];
const fails = [], notes = []; const bad = (rule, n, msg) => fails.push({ rule, shot: n, msg });
if (!shots.length) bad("shots", 0, "the story must `export const SHOTS`");
const sub = (a, b) => a.map((v, i) => v - b[i]), len = (a) => Math.hypot(...a);
const view = (c) => { const d = sub(c.look, c.pos), l = len(d); return { dir: d.map((v) => v / l), size: 2 * l * Math.tan((c.fov * Math.PI) / 360), dist: l }; };
let prev = null; const blinked = {}, seen = {}; let twists = 0;
for (let i = 0; i < shots.length; i++) {
  const s = shots[i], n = i + 1, len_ = s.b - s.a;
  if (len_ > 90) bad("3 seconds", n, `${len_} frames (${(len_ / 30).toFixed(1)} s), limit 90`);
  if (i && shots[i - 1].b !== s.a) bad("continuity", n, "gap or overlap with the shot before");
  const F = await page.evaluate(([a, b]) => { const out = []; for (let f = a; f < b; f++) out.push(window.inspect(f, (f - a) % 10 === 0 || f === Math.floor((a + b) / 2))); return out; }, [s.a, s.b]);
  const M = F[Math.floor(F.length / 2)], mv = view(M.cam), onScreen = M.people.filter((p) => p.screen.inFrame), big = Math.max(0, ...M.people.map((p) => p.screen.h));
  const dirY = mv.dir[1], down = (-Math.asin(dirY) * 180) / Math.PI;
  // Rick's lens and framing (both shapes): wide angle, camera close and at chest height, faces off the caption line
  const narrow = Math.min(...F.map((x) => x.cam.fov));
  if (narrow < MIN_FOV && (s.lens || "").trim().split(/\s+/).length < 4) bad("lens", n, `field of view ${narrow.toFixed(0)}: never go under ${MIN_FOV} (base ${BASE_FOV}); if this line needs a long lens say why in lens:"..." (4 words or more)`);
  if (["hook_mcu", "two_shot", "over_shoulder"].includes(s.type)) {
    const lead = M.people.reduce((a, p) => (p.screen.h > (a?.screen.h ?? 0) ? p : a), null);
    if (lead) { const at = (M.cam.pos[1] - lead.y) / (lead.screen.tall || 1.75); if (at < 0.3 || at > 0.9) bad("camera height", n, `camera at ${at.toFixed(2)} of the character's height: chest height is 0.6-0.75 (0.3 for a low angle)`); }
  }
  for (const p of M.people) if (!WIDE && p.screen.inFrame && p.screen.h >= 0.25 && p.screen.y > 0.67 && p.screen.y < 0.75) { bad("caption line", n, `${p.id}'s face sits on the caption line (67-75% of the height)`); break; }
  // join: short cross-fade by default, hard cut only as a punch or a reply
  if (!["fade", "cut"].includes(s.join)) bad("join", n, 'join must be "fade" (default) or "cut"');
  else if (s.join === "cut") { if (i) hard.push(n); }
  else if (s.beat === "timejump" ? s.fade < 5 || s.fade > 16 : s.fade < 5 || s.fade > 8) bad("join", n, `cross-fade of ${s.fade} frames: 5 to 8 (up to 16 only on a time jump)`);
  // framing distance (master camera rules and the Rick's Clips numbers)
  if (len_ < 16) bad("framing", n, `${len_} frames: at least 16 between framings`);
  // shot variety: declared type, proven by the picture
  if (!TYPES.includes(s.type)) bad("shot type", n, `type must be one of ${TYPES.join(", ")}`);
  else {
    usedTypes.add(s.type);
    if (i && shots[i - 1].type === s.type) bad("shot type", n, `${s.type} twice in a row`);
    const why = { hook_mcu: big >= 0.55 || "character does not fill the frame", reaction_cu: big >= 1.0 || "face does not fill the frame", wide_reveal: big <= 0.45 || "not wide (a person is over 45% of the height)",
      two_shot: onScreen.length >= 2 || "fewer than two people in frame", insert_cu: (s.focus && 2 * len(sub(s.focus, M.cam.pos)) * Math.tan((M.cam.fov * Math.PI) / 360) <= 2) || "needs focus:[x,y,z] on the key object, framed under 2 m high",
      env_move: len(sub(F[F.length - 1].cam.pos, F[0].cam.pos)) / mv.size >= 0.25 || "camera does not travel", birds_eye: down >= 40 || "camera does not look down on the scene",
      low_angle: M.cam.pos[1] < M.cam.look[1] || "camera does not look up", over_shoulder: (onScreen.length >= 2 && Math.min(...onScreen.map((p) => p.screen.dist)) < 0.6 * Math.max(...onScreen.map((p) => p.screen.dist))) || "needs a near shoulder and a far person" }[s.type];
    if (why !== true) bad("shot type", n, `${s.type}: ${why}`);
  }
  // every shot says why it is framed this way, in its own words: that is what stops a template
  const w = (s.why || "").trim().toLowerCase();
  if (w.split(/\s+/).length < 4) bad("why", n, "add why: what in THIS line needs this shot type and move (4 words or more)");
  else if (whys.has(w)) bad("why", n, `same reason as shot ${whys.get(w)}: say what this line needs`);
  else whys.set(w, n);
  if (i === 0 && s.type !== "hook_mcu") bad("shot type", n, "the hook shot must be hook_mcu");
  // light for beats
  if (!(s.beat in BEATS)) bad("light", n, `beat must be one of ${Object.keys(BEATS).join(", ")}`);
  else if (s.beat === "timejump") { const fl = F.slice(0, 10).filter((x) => x.flash > 0.3).length; if (fl < 3 || fl > 6) bad("light", n, `time jump needs a 6-frame white flash (${fl} frames seen)`); }
  else { const wrong = F.find((x) => !BEATS[s.beat].includes(x.light)); if (wrong) bad("light", n, `beat ${s.beat} needs ${BEATS[s.beat].join(" or ")} light, got ${wrong.light}`); }
  if (s.beat === "drama" && !F.some((x) => Math.abs(x.cam.roll) >= 0.05 && Math.abs(x.cam.roll) <= 0.09)) bad("roll", n, "dramatic moment needs a 3-5 degree roll");
  if (s.move) {
    if (!MOVES[s.move]) bad("rick move", n, `move must be one of ${Object.keys(MOVES).join(", ")}`);
    else { const C = F.map((x) => x.cam), why = MOVES[s.move](C, C.map(view)); if (why !== true) bad("rick move", n, `${s.move}: ${why}`); else usedMoves[s.move] = (usedMoves[s.move] || 0) + 1; }
  }
  for (const p of s.push || []) {
    const at = (f) => view(F[f - s.a].cam).size;
    if (!(Number.isInteger(p) && p >= s.a && p + 10 < s.b)) bad("push", n, `push at ${p} needs 10 frames inside the shot`);
    else if (s.hold && p + 10 > s.hold.from && p < s.hold.to) bad("push", n, `push at ${p} is inside the reaction hold`);
    else if (at(p) / at(p + 4) >= 1.13 && at(p) / at(p + 4) <= 1.3 && at(p + 10) / at(p + 4) >= 1.1) pushes++;
    else bad("push", n, `push at ${p} is not seen on the camera path (13-25% in and back out)`);
  }
  // reaction hold (Rick's Clips): the ONLY time the camera may stand still. Everything else creeps.
  const h = s.hold;
  if (h) {
    holds++;
    const d = h.to - h.from;
    if (s.type !== "reaction_cu") bad("hold", n, "a reaction hold is only for a reaction_cu shot");
    if (s.twist || i === 0) bad("hold", n, "never on the hook or the twist shot: those push in");
    if (!WHY.includes(h.why)) bad("hold", n, `why must be one of ${WHY.join(", ")}`);
    if (!(h.from >= s.a && h.to <= s.b && d >= 12 && d <= 31)) bad("hold", n, `hold ${d} frames: 12 to 31, inside the shot`);
    else if (lastHold === n - 1) bad("hold", n, "two holds in a row: the second one loses its effect");
    else {
      const H = F.slice(h.from - s.a, h.to - s.a), C0 = H[0].cam, dist = view(C0).dist;
      if (H.some((x) => len(sub(x.cam.pos, C0.pos)) / dist + len(sub(x.cam.look, C0.look)) / dist + Math.abs(x.cam.fov - C0.fov) / C0.fov + Math.abs(x.cam.roll - C0.roll) > 0.001)) bad("hold", n, "the camera moves during the hold (use two equal K() keys)");
      // the character must visibly DO something at least every 8 frames (breathing alone does not count)
      const act_ = (x) => x.people.map((p) => [p.id, p.opts.expr, p.opts.blink || 0, p.opts.tilt || 0, p.opts.headTilt || 0, p.opts.wave || 0, p.opts.mode, Math.round(p.x * 50), Math.round(p.z * 50)].join()).join("|");
      let last = 0;
      for (let k = 1; k <= H.length; k++) if (k === H.length || act_(H[k]) !== act_(H[k - 1])) { if (k - last > 8) { bad("hold", n, `nothing changes on the character for ${k - last} frames at ${h.from + last} (limit 8: expression, blink, head, arm)`); break; } last = k; }
      const lead = F.slice(Math.max(0, h.from - s.a - 8), h.to - s.a);
      if (!lead.some((x, k) => k && x.people.some((p, j) => lead[k - 1].people[j] && p.opts.expr !== lead[k - 1].people[j].opts.expr))) bad("hold", n, "a reaction hold needs the face to CHANGE expression just before or during it");
    }
    lastHold = n;
  }
  // camera technique: turn and roll at most 2 degrees per frame; never through a wall or bush
  if (!["whip", "travel", "snap_in", "zoom_hit"].includes(s.move)) for (let k = 1; k < F.length; k++) {
    const a = view(F[k - 1].cam).dir, b = view(F[k].cam).dir, turn = (Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))) * 180) / Math.PI;
    if (turn > 2 || (Math.abs(F[k].cam.roll - F[k - 1].cam.roll) * 180) / Math.PI > 2) { bad("camera speed", n, `over 2 degrees per frame at ${s.a + k}`); break; }
  }
  for (let k = 3; k < F.length; k += 3) if (await page.evaluate(([a, b]) => window.pathHit(a, b), [s.a + k - 3, s.a + k])) { bad("camera path", n, `camera passes through something solid near frame ${s.a + k}`); break; }
  // look check: faces not blocked, people not too small, outdoor sets built
  const blocked = {}; F.forEach((x) => x.people.forEach((p) => { if (p.screen.blocked) blocked[p.id] = (blocked[p.id] || 0) + 1; }));
  for (const who in blocked) if (blocked[who] >= 2) bad("blocked face", n, `${who} is behind a set piece`);
  if (M.people.length && s.type !== "insert_cu") { const min = ["wide_reveal", "birds_eye", "env_move"].includes(s.type) ? 0.08 : 0.25; if (big < min) bad("too small", n, `tallest person is ${(big * 100).toFixed(0)}% of the height (need ${min * 100}%): stage in depth`); }
  if (i === 0 && !onScreen.length && !s.focus) bad("frame 0", n, "nobody and no focus object in the first frame");
  if (M.outdoor) { const k = await page.evaluate(() => window.scenery()); if (!k.hills || !k.trees || !(k.mountains || k.houses)) bad("world", n, "outdoor shot needs hills, trees and mountains or distant houses (engine/scenery.js)"); }
  // sound events this shot asks for
  for (const e of s.events) { events.push(e); if (e.type === "impact" && !F.slice(e.f - s.a, e.f - s.a + 8).some((x) => x.shake > 0)) bad("impact", n, `impact at ${e.f} needs the 7-frame shake`); }
  if (s.move || s.type === "env_move") events.push({ f: s.a, type: "camera" });
  if (i && shots[i - 1].set !== s.set) events.push({ f: s.a, type: "camera" });
  if (s.twist) events.push({ f: s.a, type: "twist" });
  perShot.push({ a: s.a, b: s.b, light: M.light, exprs: [...new Set(F.flatMap((x) => x.people.map((p) => p.opts.expr || "neutral")))] });
  // camera: a new angle every shot
  if (prev) {
    const p = view(prev.mid), q = view(M.cam);
    const ang = (Math.acos(Math.max(-1, Math.min(1, p.dir.reduce((t, v, k) => t + v * q.dir[k], 0)))) * 180) / Math.PI;
    const ratio = Math.max(p.size / q.size, q.size / p.size), moved = len(sub(prev.mid.look, M.cam.look)) / Math.min(p.size, q.size);
    const jump = len(sub(prev.cam.pos, F[0].cam.pos)) / p.size + len(sub(prev.cam.look, F[0].cam.look)) / p.size; if (jump > 0.15) cuts++;
    if (prev.set === s.set && ang < 25 && ratio < 1.35 && moved < 0.6) bad("camera angle", n, `same angle as shot ${n - 1} (turn ${ang.toFixed(0)} deg, size x${ratio.toFixed(2)})`);
  }
  // camera: never static (6-frame windows)
  for (let k = 0; k + 6 < F.length; k += 3) {
    if (h && s.a + k >= h.from - 3 && s.a + k + 6 <= h.to + 3) continue;   // the declared hold
    if ((s.push || []).some((p) => s.a + k < p + 10 && s.a + k + 6 > p)) continue;   // a push goes in and back out
    const a = F[k].cam, b = F[k + 6].cam, d = view(a).dist;
    const m = len(sub(a.pos, b.pos)) / d + len(sub(a.look, b.look)) / d + Math.abs(a.fov - b.fov) / a.fov + Math.abs(a.roll - b.roll);
    if (m < 0.0015) { bad("camera creep", n, `camera stands still at frame ${s.a + k}`); break; }
  }
  // people: idle life, facing, walking, wind-up
  F[0].people.forEach((P0, j) => {
    const T = F.map((x) => x.people[j]); if (T.some((x) => !x || x.id !== P0.id)) return;
    const who = P0.id;
    if (P0.still) { notes.push(`shot ${n}: ${who} is flagged still (reviewer: must be a corpse, statue or picture)`); return; }
    seen[who] = (seen[who] || 0) + T.length; if (T.some((x) => x.opts.blink > 0)) blinked[who] = true;
    const sig = (x) => [x.x, x.y, x.z, x.roll, x.opts.phase || 0, x.opts.blink || 0, x.opts.wave || 0, x.opts.tilt || 0, x.opts.headTilt || 0];
    for (let k = 0; k + 4 < T.length; k++) {
      const moved = [1, 2, 3, 4].some((d) => sig(T[k + d]).some((v, m) => Math.abs(v - sig(T[k])[m]) > 0.0002));
      if (!moved) { bad("idle life", n, `${who} frozen more than 4 frames at frame ${s.a + k}`); break; }
    }
    const walking = /march|stroll/.test(P0.opts.mode || "");
    for (let k = 4; k < T.length; k += 4) {
      const c = F[k].cam, fw = sub(c.look, c.pos), rl = Math.hypot(fw[0], fw[2]) || 1, right = [-fw[2] / rl, fw[0] / rl];
      const dx = T[k].x - T[k - 4].x, dz = T[k].z - T[k - 4].z, sp = Math.hypot(dx, dz) / 4, across = (dx * right[0] + dz * right[1]) / 4;
      if (sp > 0.006 && walking && T[k].opts.phase === T[k - 4].opts.phase) { bad("walk legs", n, `${who} glides (no walk phase) at frame ${s.a + k}`); break; }
      if (walking && T[k].side && Math.abs(across) > 0.006 && (across < 0) !== T[k].mirror) { bad("facing", n, `${who} walks backwards at frame ${s.a + k}`); break; }
      if (sp > 0.006 && !walking && !/fall|push|swing|sit/.test(T[k].opts.mode || "") && sp <= 0.03) { bad("walk legs", n, `${who} slides without walking at frame ${s.a + k}`); break; }
    }
    // big actions need a wind-up and a settle
    for (let k = 1; k < T.length; k++) {
      const jump = Math.hypot(T[k].x - T[k - 1].x, T[k].y - T[k - 1].y, T[k].z - T[k - 1].z);
      const modeHit = T[k].opts.mode !== T[k - 1].opts.mode && /fall|push|swing/.test(T[k].opts.mode || "");
      if (!modeHit && (walking || jump <= 0.03)) continue;
      // main axis of the action, measured over the next 14 frames
      const end = T[Math.min(T.length - 1, k + 14)], ax = ["x", "y", "z", "roll"];
      const before = T.slice(Math.max(0, k - 12), k + 1);
      const main = ax.reduce((m, a) => (Math.abs(end[a] - T[k - 1][a]) > Math.abs(end[m] - T[k - 1][m]) ? a : m), "y");
      const dir = Math.sign(end[main] - T[k - 1][main]) || -1, first = before[0][main];
      const windup = Math.max(...before.map((x) => -dir * (x[main] - first))) >= 0.02;
      const path_ = T.slice(k, Math.min(T.length, k + 30)).map((x) => dir * x[main]), over = Math.max(...path_) - path_[path_.length - 1] >= 0.01;
      if (!windup || !over) bad("anticipation", n, `${who} at frame ${s.a + k}: ${!windup ? "no wind-up" : ""}${!windup && !over ? " and " : ""}${!over ? "no overshoot and settle" : ""} (use act() from engine/life.js)`);
      break;
    }
  });
  // background: something moves with the camera held and the people and clouds removed
  const mid = s.a + Math.floor(len_ / 2), end = s.b - 1;
  const base = await page.evaluate(([f, c]) => window.background(f, c), [s.a, s.a]);
  let best = 0;
  for (const f of [s.a + 7, mid, end]) {
    const now = await page.evaluate(([f, c]) => window.background(f, c), [f, s.a]);
    best = Math.max(best, now.filter((v, k) => Math.abs(v - base[k]) > 10).length / now.length);
    if (best >= 0.002) break;
  }
  if (best < 0.002) bad("background motion", n, `only ${(best * 100).toFixed(2)}% of the set moves (need 0.20%): add dust, flame, leaves, water, a flag or cloth`);
  // twist
  if (s.twist) { twists++;
    const a = F[0].cam, b = F[F.length - 1].cam;
    if (!F.some((x) => Math.abs(x.cam.roll) >= 0.05)) bad("twist", n, "no roll on the twist shot");
    if (view(b).size >= view(a).size) bad("twist", n, "no push-in on the twist shot");
  }
  prev = { cam: F[F.length - 1].cam, mid: M.cam, set: s.set };
}
for (const who in seen) if (seen[who] >= 90 && !blinked[who]) bad("blink", 0, `${who} never blinks`);
if (!NOTWIST && twists !== 1) bad("twist", 0, `mark exactly one shot with twist: true (found ${twists}); a long chapter without the twist uses --no-twist`);
const total = shots.length ? shots[shots.length - 1].b - shots[0].a : 0, mins = total / 1800;
// Hard cuts have NO limit: the 3-second rule comes first. Rick's techniques must still be used.
if (total >= 900) {
  const sum = (...k) => k.reduce((t, m) => t + (usedMoves[m] || 0), 0), need = Math.max(1, Math.round(2 * mins));
  if (sum("snap_in") < need) bad("rick move", 0, `${sum("snap_in")} snap_in shot(s), need ${need}`);
  if (sum("pull_reveal") < need) bad("rick move", 0, `${sum("pull_reveal")} pull_reveal shot(s), need ${need}`);
  if (sum("travel") < need) bad("rick move", 0, `${sum("travel")} travel (fly-into-the-next-place) shot(s), need ${need}`);
  const any = Math.max(1, Math.round(mins));
  const kinds = ["follow", "arc", "roll_low", "descend", "whip", "zoom_hit"].filter((k) => usedMoves[k]);
  if (kinds.length < 2 || sum(...kinds) < 2 * any) bad("rick move", 0, `need ${2 * any} shot(s) from at least 2 of follow, arc, roll_low, descend, whip, zoom_hit (Rick: 1-2 of each per Short); got ${kinds.join(", ") || "none"}`);
  if (hard.length > Math.round(2 * mins)) bad("join", hard[0], `${hard.length} hard cuts, at most ${Math.round(2 * mins)} (Rick: 6 in 4 videos; the rest are cross-fades or camera moves)`);
  if (total / shots.length > 75) bad("pace", 0, `a new shot every ${(total / shots.length / 30).toFixed(1)} s on average: Rick changes view every 1.8-2.5 s`);
  if (pushes < Math.round(25 * mins)) bad("rick push", 0, `${pushes} pushes, need ${Math.round(25 * mins)} (Rick: 25-45 a minute, on spoken words: push:[frame])`);
  if (!holds && !NOHOLD) bad("hold", 0, "no reaction hold: mark the best reaction beat with hold:{from,to,why}, or run with --no-hold and say why in PLAN.md");
}
if (holds > Math.max(1, Math.ceil(4 * mins))) bad("hold", 0, `${holds} holds (limit 4 per 60 s): a hold works because it is rare`);
if (total >= 900 && usedTypes.size < 9) bad("shot type", 0, `${usedTypes.size} of the 9 shot types used, missing: ${TYPES.filter((t) => !usedTypes.has(t)).join(", ")}`);
// not a template: no repeated 4-shot pattern inside the film, no copied order from an earlier film
const seq = shots.map((s) => s.type), runs = {};
for (let i = 0; i + 4 <= seq.length; i++) { const k = seq.slice(i, i + 4).join(" > "); (runs[k] ||= []).push(i); }
for (const k in runs) { const at = runs[k].filter((v, j, a) => !j || v - a[j - 1] >= 4); if (at.length >= 3) bad("template", at[0] + 1, `"${k}" repeats ${at.length} times: a pattern, not direction`); }
// two or three framings ping-ponging three times in a row is a template too
for (const p of [2, 3]) for (let i = 0; i + 3 * p <= seq.length; i++) if (Array.from({ length: 2 * p }, (_, k) => seq[i + k] === seq[i + k + p]).every(Boolean)) { bad("template", i + 1, `${seq.slice(i, i + p).join(" > ")} three times in a row`); break; }
let hist = [];
if (total >= 900) {
  if (!FILM || !HISTORY) bad("template", 0, "pass --film <slug> --history <stickman-shot-history.json> so this film is compared with earlier ones");
  else {
    if (fs.existsSync(HISTORY)) hist = JSON.parse(fs.readFileSync(HISTORY, "utf8"));
    const others = hist.filter((h) => h.film !== FILM), joined = (a) => "|" + a.join("|") + "|";
    for (const h of others) for (let i = 0; i + 6 <= seq.length; i++) if (joined(h.types).includes(joined(seq.slice(i, i + 6)))) { bad("template", i + 1, `6 shot types in the same order as "${h.film}"`); break; }
    const last = others[others.length - 1];
    if (last && joined(last.types.slice(0, 4)) === joined(seq.slice(0, 4))) bad("template", 1, `opens with the same 4 shot types as "${last.film}"`);
  }
}
if (total >= 900) { if (shots[0].b - shots[0].a > 40 && !["snap_in", "pull_reveal", "zoom_hit"].includes(shots[0].move)) bad("hook", 1, "a new framing by frame 40 (Rick): cut, or move snap_in, pull_reveal or zoom_hit on the hook"); }
const wordsFile = path.resolve("work", "words.json");
if (fs.existsSync(wordsFile) && shots.length > 1) {
  const W = JSON.parse(fs.readFileSync(wordsFile, "utf8")).map((w) => w.f);
  const off = shots.slice(1).map((s, i) => [i + 2, Math.min(...W.map((f) => Math.abs(f - s.a)))]).filter(([, d]) => d > 4);
  if (off.length > 0.2 * (shots.length - 1)) for (const [n, d] of off) bad("join on word", n, `new shot starts ${d} frames from the nearest word: start it on the word (within 4 frames; Rick 85%)`);
} else if (total >= 900) notes.push("no work/words.json yet: run the gate again after the voice so joins are checked against the words");
await browser.close(); srv.close();
const pass = !fails.length;
if (pass && total >= 900) fs.writeFileSync(HISTORY, JSON.stringify([...hist.filter((h) => h.film !== FILM), { film: FILM, types: seq, moves: shots.map((s) => s.move || "") }], null, 1));
for (const x of fails) console.log(`FAIL  ${x.rule}${x.shot ? " | shot " + x.shot : ""}: ${x.msg}`);
for (const x of notes) console.log("NOTE  " + x);
console.log(`\nGATE: ${pass ? "PASS" : "FAIL"} (${shots.length} shots, ${fails.length} fail)`);
const file = path.resolve("web", "gate.json"); let all = {}; try { all = JSON.parse(fs.readFileSync(file, "utf8")); } catch {}
all[STORY] = { pass, frame: WIDE ? "wide" : "tall", fingerprint: fingerprint(STORY), shots: shots.length, noTwist: NOTWIST, noHold: NOHOLD, holds, cuts, moves: usedMoves, fails: fails.length, twist: shots.filter((s) => s.twist).map((s) => [s.a, s.b]), events, perShot, date: new Date().toISOString() };
fs.writeFileSync(file, JSON.stringify(all, null, 1));
process.exit(pass ? 0 : 1);
