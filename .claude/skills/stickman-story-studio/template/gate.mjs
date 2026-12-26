// node gate.mjs [--story ../story.js] [--no-twist]   The motion and camera gate (master prompt steps 8 and 10).
// Reads the REAL film (shots, cameras, people, set motion) in the browser, not the text of the plan.
// PASS writes web/gate.json with the film's fingerprint; render.mjs refuses any clip without it.
import { createRequire } from "module"; const { chromium } = createRequire(import.meta.url)("playwright");
import http from "http"; import fs from "fs"; import path from "path";
import { fingerprint } from "./fingerprint.mjs";
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf("--" + k); return i >= 0 ? args[i + 1] : d; };
const STORY = opt("story", "../story.js"), NOTWIST = args.includes("--no-twist");
const root = path.resolve("web"), types = { ".js": "text/javascript", ".html": "text/html", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg" };
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const page = await browser.newPage({ viewport: { width: 270, height: 480 } });
page.on("pageerror", (e) => { console.error("ERR", e.message); process.exit(2); });
await page.goto(`http://localhost:${srv.address().port}/index.html?w=270&h=480&story=${encodeURIComponent(STORY)}`);
await page.waitForFunction("window.ready === true", { timeout: 180000 });
const shots = await page.evaluate(() => window.shots());
const TYPES = ["hook_mcu", "wide_reveal", "two_shot", "insert_cu", "reaction_cu", "env_move", "birds_eye", "low_angle", "over_shoulder"];
const BEATS = { normal: ["day"], drama: ["golden", "goldenWarm"], decline: ["golden", "goldenWarm"], emotion: ["golden", "goldenWarm"], mystery: ["night"], explanation: ["night"], scheming: ["lamp"], timejump: null, twist: ["night"] };
const events = []; let cuts = 0; const usedTypes = new Set(); const perShot = [];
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
  if (i === 0 && s.type !== "hook_mcu") bad("shot type", n, "the hook shot must be hook_mcu");
  // light for beats
  if (!(s.beat in BEATS)) bad("light", n, `beat must be one of ${Object.keys(BEATS).join(", ")}`);
  else if (s.beat === "timejump") { const fl = F.slice(0, 10).filter((x) => x.flash > 0.3).length; if (fl < 3 || fl > 6) bad("light", n, `time jump needs a 6-frame white flash (${fl} frames seen)`); }
  else { const wrong = F.find((x) => !BEATS[s.beat].includes(x.light)); if (wrong) bad("light", n, `beat ${s.beat} needs ${BEATS[s.beat].join(" or ")} light, got ${wrong.light}`); }
  if (s.beat === "drama" && !F.some((x) => Math.abs(x.cam.roll) >= 0.05 && Math.abs(x.cam.roll) <= 0.09)) bad("roll", n, "dramatic moment needs a 3-5 degree roll");
  // camera technique: turn and roll at most 2 degrees per frame; never through a wall or bush
  if (!["whip", "travel", "snap_in"].includes(s.move)) for (let k = 1; k < F.length; k++) {
    const a = view(F[k - 1].cam).dir, b = view(F[k].cam).dir, turn = (Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))) * 180) / Math.PI;
    if (turn > 2 || (Math.abs(F[k].cam.roll - F[k - 1].cam.roll) * 180) / Math.PI > 2) { bad("camera speed", n, `over 2 degrees per frame at ${s.a + k}`); break; }
  }
  for (let k = 3; k < F.length; k += 3) if (await page.evaluate(([a, b]) => window.pathHit(a, b), [s.a + k - 3, s.a + k])) { bad("camera path", n, `camera passes through something solid near frame ${s.a + k}`); break; }
  // look check: faces not blocked, people not too small, outdoor sets built
  const blocked = {}; F.forEach((x) => x.people.forEach((p) => { if (p.screen.blocked) blocked[p.id] = (blocked[p.id] || 0) + 1; }));
  for (const who in blocked) if (blocked[who] >= 2) bad("blocked face", n, `${who} is behind a set piece`);
  if (M.people.length && s.type !== "insert_cu") { const min = ["wide_reveal", "birds_eye", "env_move"].includes(s.type) ? 0.08 : 0.18; if (big < min) bad("too small", n, `tallest person is ${(big * 100).toFixed(0)}% of the height (need ${min * 100}%): stage in depth`); }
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
const total = shots.length ? shots[shots.length - 1].b - shots[0].a : 0, maxCuts = Math.max(1, Math.ceil((12 * total) / 1800));
if (cuts > maxCuts) bad("cuts", 0, `${cuts} hard cuts (limit ${maxCuts}): join framings with glides, pull-backs and travels; hard cuts only for a new place or time`);
if (total >= 900 && usedTypes.size < 7) bad("shot type", 0, `only ${usedTypes.size} of the 9 shot types used (cycle through at least 7)`);
await browser.close(); srv.close();
const pass = !fails.length;
for (const x of fails) console.log(`FAIL  ${x.rule}${x.shot ? " | shot " + x.shot : ""}: ${x.msg}`);
for (const x of notes) console.log("NOTE  " + x);
console.log(`\nGATE: ${pass ? "PASS" : "FAIL"} (${shots.length} shots, ${fails.length} fail)`);
const file = path.resolve("web", "gate.json"); let all = {}; try { all = JSON.parse(fs.readFileSync(file, "utf8")); } catch {}
all[STORY] = { pass, fingerprint: fingerprint(STORY), shots: shots.length, noTwist: NOTWIST, fails: fails.length, twist: shots.filter((s) => s.twist).map((s) => [s.a, s.b]), events, perShot, date: new Date().toISOString() };
fs.writeFileSync(file, JSON.stringify(all, null, 1));
process.exit(pass ? 0 : 1);
