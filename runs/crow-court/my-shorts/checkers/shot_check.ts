// CHECKER · SHOTS (2026-12-27): the owner's master-prompt rules and the measured Rick's Clips rules, read from the REAL
// camera path and positions, without rendering. Every Short has shorts/<slug>/shots.ts exporting a Film (below).
import * as THREE from "three";
import type { V3, CamFrame } from "./camera_check";

export type Person = { id: string; x: number; y: number; z: number; h: number };
export type Shot = { a: number; b: number; type: string; why: string; beat: string; light: string; join: "fade" | "cut" | "move"; fade?: number;
  move?: string; push?: number[]; hold?: { from: number; to: number; why: string }; lens?: string; light_why?: string; focus?: V3; twist?: boolean };
export type Cue = { f?: number; t?: number; kind?: string };
export type Film = { frames: number; camera: (F: number) => CamFrame; shots: Shot[]; people: (F: number) => Person[]; words?: { f0: number }[]; cues?: Cue[] };

const TYPES = ["hook_mcu", "wide_reveal", "two_shot", "insert_cu", "reaction_cu", "env_move", "birds_eye", "low_angle", "over_shoulder"];
const BEATS: Record<string, string[]> = { normal: ["day", "afternoon"], drama: ["golden", "sunset", "dawn"], decline: ["golden", "sunset", "dawn"], emotion: ["golden", "sunset", "dawn"],
  mystery: ["night"], explanation: ["night"], scheming: ["lamp", "interior"], timejump: [], twist: ["night"] };
const sub = (a: V3, b: V3): V3 => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], len = (a: number[]) => Math.hypot(a[0], a[1], a[2]);
const view = (c: CamFrame) => { const d = sub(c.target, c.pos), l = len(d); return { dir: d.map((v) => v / l), size: 2 * l * Math.tan((c.fov * Math.PI) / 360), dist: l }; };
const deg = (a: number[], b: number[]) => (Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))) * 180) / Math.PI;
const azim = (c: CamFrame) => (Math.atan2(c.pos[0] - c.target[0], c.pos[2] - c.target[2]) * 180) / Math.PI;
type Vw = ReturnType<typeof view>;
const MOVES: Record<string, (C: CamFrame[], V: Vw[]) => true | string> = {
  snap_in: (C, V) => { let r = 1, K = 0, J = 0; for (let k = 0; k < V.length; k++) for (let j = k + 1; j < Math.min(V.length, k + 25); j++) if (V[k].size / V[j].size > r) { r = V[k].size / V[j].size; K = k; J = j; }
    if (r < 3.5) return "needs a 3.5x close-in within 24 frames";
    const p = (t: number) => Math.log(V[K].size / V[t].size) / Math.log(r); let st = K, half = J, end = J;
    for (let t = K; t <= J; t++) if (p(t) < 0.05) st = t;
    for (let t = J; t >= st; t--) { if (p(t) >= 0.5) half = t; if (p(t) >= 0.95) end = t; }
    return (half - st) / Math.max(1, end - st) <= 0.47 || "needs a fast start and a soft stop"; },
  pull_reveal: (C, V) => V[V.length - 1].size / V[0].size >= 1.7 || "needs to pull back to 1.7x wider or more",
  zoom_hit: (C, V) => { for (let k = 0; k < V.length; k++) for (let j = k + 2; j < Math.min(V.length, k + 6); j++) { const r = V[k].size / V[j].size; if (r >= 1.14 && r <= 1.3 && V[k].size / V[Math.min(V.length - 1, j + 8)].size >= 1.1) return true; } return "needs a 14-26% jump in within 2-5 frames"; },
  travel: (C, V) => len(sub(C[C.length - 1].pos, C[0].pos)) / V[0].size >= 0.8 || "needs to fly past or through something to a new view",
  follow: (C, V) => len(sub(C[C.length - 1].target, C[0].target)) / V[0].size >= 0.25 || "the aim point must chase something",
  arc: (C) => Math.abs(((azim(C[C.length - 1]) - azim(C[0]) + 540) % 360) - 180) >= 30 || "needs to swing 30 degrees or more",
  descend: (C, V) => (C[0].pos[1] - C[C.length - 1].pos[1]) / V[0].size >= 0.35 || "needs to crane down",
  slow_push: (C, V) => { const r = V[0].size / V[V.length - 1].size; return (r >= 1.06 && r <= 1.2) || "needs a gentle 1.06-1.2x push"; },
  whip: (C, V) => { for (let k = 0; k < V.length; k++) for (let j = k + 3; j < Math.min(V.length, k + 18); j++) if (deg(V[k].dir, V[j].dir) >= 20) return true; return "needs a turn of 20 degrees or more within 17 frames"; },
  roll_low: (C) => C.some((c) => c.pos[1] < c.target[1] && Math.abs(c.roll ?? 0) >= 5) || "needs a low angle with at least 5 degrees of roll",
};

/** history: earlier films' shot-type order. Returns lines plus the fails. roll is in DEGREES. */
export function checkShots(F: Film, history: { film: string; types: string[] }[] = [], filmName = "this film") {
  const fails: string[] = [], bad = (rule: string, n: number, msg: string) => fails.push(`FAIL  ${rule}${n ? " | shot " + n : ""}: ${msg}`);
  const S = F.shots, mins = F.frames / 1800, long = F.frames >= 900, used: Record<string, number> = {}, types = new Set<string>(), whys = new Map<string, number>();
  if (!S.length) { bad("shots", 0, "no shots"); return { pass: false, fails, types: [] as string[] }; }
  if (S[0].a !== 0 || S[S.length - 1].b !== F.frames) bad("continuity", 0, "shots must cover the whole film");
  const cam = new THREE.PerspectiveCamera();
  const project = (c: CamFrame, p: V3) => { cam.fov = c.fov; cam.aspect = 9 / 16; cam.near = 0.05; cam.far = 3000; cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.target); cam.rotateZ(((c.roll ?? 0) * Math.PI) / 180); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); const v = new THREE.Vector3(...p).project(cam); return { x: (v.x + 1) / 2, y: (1 - v.y) / 2, front: v.z < 1 }; };
  let hard = 0, pushes = 0, holds = 0, lastHold = -9, twists = 0;
  S.forEach((s, i) => {
    const n = i + 1, L = s.b - s.a, C: CamFrame[] = []; for (let f = s.a; f < s.b; f++) C.push(F.camera(f));
    const V = C.map(view), mid = Math.floor(C.length / 2), M = C[mid], mv = V[mid];
    if (i && S[i - 1].b !== s.a) bad("continuity", n, "gap or overlap with the shot before");
    if (L > 90) bad("3 seconds", n, `${L} frames, limit 90`);
    if (L < 16) bad("framing", n, `${L} frames: at least 16`);
    const P = F.people(s.a + mid).map((p) => { const head = project(M, [p.x, p.y + p.h * 0.88, p.z]), foot = project(M, [p.x, p.y, p.z]), top = project(M, [p.x, p.y + p.h, p.z]);
      return { ...p, sh: Math.abs(foot.y - top.y), hx: head.x, hy: head.y, on: head.front && head.x > 0 && head.x < 1 && head.y > 0 && head.y < 1, dist: len(sub([p.x, p.y + p.h / 2, p.z], M.pos)) }; });
    const on = P.filter((p) => p.on), big = Math.max(0, ...P.map((p) => p.sh)), down = (-Math.asin(mv.dir[1]) * 180) / Math.PI;
    if (!TYPES.includes(s.type)) bad("shot type", n, `type must be one of ${TYPES.join(", ")}`);
    else { types.add(s.type); if (i && S[i - 1].type === s.type) bad("shot type", n, `${s.type} twice in a row`);
      const why = ({ hook_mcu: big >= 0.55 || "character does not fill the frame", reaction_cu: big >= 1.0 || "face does not fill the frame", wide_reveal: big <= 0.45 || "not wide",
        two_shot: on.length >= 2 || "fewer than two in frame", insert_cu: (!!s.focus && 2 * len(sub(s.focus, M.pos)) * Math.tan((M.fov * Math.PI) / 360) <= 2) || "needs focus on the key object, framed under 2 m high",
        env_move: len(sub(C[C.length - 1].pos, C[0].pos)) / mv.size >= 0.25 || "camera does not travel", birds_eye: down >= 40 || "camera does not look down",
        low_angle: M.pos[1] < M.target[1] || "camera does not look up", over_shoulder: (on.length >= 2 && Math.min(...on.map((p) => p.dist)) < 0.6 * Math.max(...on.map((p) => p.dist))) || "needs a near shoulder and a far one" } as Record<string, true | string>)[s.type];
      if (why !== true) bad("shot type", n, `${s.type}: ${why}`); }
    if (i === 0 && s.type !== "hook_mcu") bad("hook", n, "the first shot must be hook_mcu");
    const w = (s.why || "").trim().toLowerCase();
    if (w.split(/\s+/).length < 4) bad("why", n, "say what in this line needs this shot (4 words or more)");
    else if (whys.has(w)) bad("why", n, `same reason as shot ${whys.get(w)}`); else whys.set(w, n);
    if (!(s.beat in BEATS)) bad("light", n, `beat must be one of ${Object.keys(BEATS).join(", ")}`);
    else if (s.beat !== "timejump" && !BEATS[s.beat].includes(s.light) && (s.light_why || "").trim().split(/\s+/).length < 4) bad("light", n, `beat ${s.beat} wants ${BEATS[s.beat].join("/")} light, got ${s.light} (or say why in light_why)`);
    const narrow = Math.min(...C.map((c) => c.fov));
    if (narrow < 70 && (s.lens || "").trim().split(/\s+/).length < 4) bad("lens", n, `field of view ${narrow.toFixed(0)}: never under 70 without a reason in lens`);
    if (["hook_mcu", "two_shot", "over_shoulder"].includes(s.type)) { const lead = P.reduce<(typeof P)[0] | null>((a, p) => (p.sh > (a?.sh ?? 0) ? p : a), null);
      if (lead) { const at = (M.pos[1] - lead.y) / lead.h; if (at < 0.3 || at > 0.9) bad("camera height", n, `camera at ${at.toFixed(2)} of the character's height (0.6-0.75, 0.3 for low)`); } }
    for (const p of P) if (p.on && p.sh >= 0.25 && p.hy > 0.67 && p.hy < 0.75) { bad("caption line", n, `${p.id}'s face sits on the caption line`); break; }
    if (big > 0 && !["wide_reveal", "birds_eye", "env_move", "insert_cu"].includes(s.type) && big < 0.25) bad("too small", n, `tallest character ${(big * 100).toFixed(0)}% of the height (25%)`);
    // joins
    if (!["fade", "cut", "move"].includes(s.join)) bad("join", n, 'join must be "fade", "cut" or "move"');
    else if (i) {
      const a = F.camera(s.a - 1), b = C[0], jump = len(sub(a.pos, b.pos)) / view(a).size + len(sub(a.target, b.target)) / view(a).size;
      if (s.join === "cut") hard++;
      if (s.join === "fade") { const f = s.fade ?? 5; if (f < 5 || f > (s.beat === "timejump" ? 16 : 8)) bad("join", n, `cross-fade of ${f} frames: 5 to 8 (16 on a time jump)`); }
      if (s.join === "move" && jump > 0.35) bad("join", n, 'the camera jumps here: use "fade" or "cut"');
    }
    if (s.move) { if (!MOVES[s.move]) bad("move", n, `move must be one of ${Object.keys(MOVES).join(", ")}`); else { const r = MOVES[s.move](C, V); if (r !== true) bad("move", n, `${s.move}: ${r}`); else used[s.move] = (used[s.move] || 0) + 1; } }
    for (const p of s.push ?? []) { const at = (f: number) => V[f - s.a].size; if (!(p >= s.a && p + 10 < s.b)) bad("push", n, `push at ${p} needs 10 frames inside the shot`); else if (at(p) / at(p + 4) >= 1.13 && at(p) / at(p + 4) <= 1.3 && at(p + 10) / at(p + 4) >= 1.1) pushes++; else bad("push", n, `push at ${p} is not on the camera path`); }
    const h = s.hold;   // Rick's freeze: the camera (and the pose) may stand still in a declared reaction hold
    if (h) { holds++; const d = h.to - h.from;
      if (s.type !== "reaction_cu" || s.twist || i === 0) bad("hold", n, "a hold is for a reaction close-up, never the hook or the twist");
      if (!["surprise", "disbelief", "realisation", "deadpan"].includes(h.why)) bad("hold", n, "why: surprise, disbelief, realisation or deadpan");
      if (!(h.from >= s.a && h.to <= s.b && d >= 12 && d <= 31)) bad("hold", n, `hold ${d} frames: 12 to 31, inside the shot`);
      if (lastHold === n - 1) bad("hold", n, "two holds in a row"); lastHold = n; }
    for (let k = 1; k < C.length; k++) if (!["whip", "travel", "snap_in", "zoom_hit"].includes(s.move ?? "") && (deg(V[k - 1].dir, V[k].dir) > 2 || Math.abs((C[k].roll ?? 0) - (C[k - 1].roll ?? 0)) > 2)) { bad("camera speed", n, `over 2 degrees per frame at ${s.a + k}`); break; }
    for (let k = 0; k + 6 < C.length; k += 3) { if (h && s.a + k >= h.from - 3 && s.a + k + 6 <= h.to + 3) continue; if ((s.push ?? []).some((p) => s.a + k < p + 10 && s.a + k + 6 > p)) continue;
      const a = C[k], b = C[k + 6], d = V[k].dist; if (len(sub(a.pos, b.pos)) / d + len(sub(a.target, b.target)) / d + Math.abs(a.fov - b.fov) / a.fov + Math.abs((a.roll ?? 0) - (b.roll ?? 0)) / 57 < 0.0015) { bad("still camera", n, `camera stands still at ${s.a + k} outside a hold`); break; } }
    if (s.twist) { twists++;
      if (!C.some((c) => Math.abs(c.roll ?? 0) >= 3)) bad("twist", n, "no roll on the twist");
      if (V[V.length - 1].size >= V[0].size) bad("twist", n, "no push-in on the twist");
      const cue = (kind: string, from: number, to: number) => (F.cues ?? []).some((c) => { const f = c.f ?? (c.t ?? -1) * 30; return c.kind === kind && f >= from && f <= to; });
      if (!cue("low_hit", s.a - 3, s.a + 3)) bad("twist", n, `needs a cue of kind "low_hit" on frame ${s.a}`);
      if (!cue("drone", s.a, F.frames)) bad("twist", n, 'needs a cue of kind "drone" after the twist'); }
  });
  if (twists !== 1) bad("twist", 0, `mark exactly one shot with twist: true (found ${twists})`);
  if (hard > Math.round(2 * mins)) bad("join", 0, `${hard} hard cuts, at most ${Math.round(2 * mins)}`);
  if (F.frames / S.length > 75) bad("pace", 0, `a new view every ${(F.frames / S.length / 30).toFixed(1)} s: at least every 2.5 s`);
  if (F.words && F.words.length) { const off = S.slice(1).map((s, i) => [i + 2, Math.min(...F.words!.map((w) => Math.abs(w.f0 - s.a)))]).filter(([, d]) => d > 4);
    if (off.length > 0.2 * (S.length - 1)) for (const [n, d] of off) bad("join on word", n, `starts ${d} frames from the nearest word (within 4)`); }
  else if (long) bad("join on word", 0, "no word times: export words from the voice");
  if (long) {
    const sum = (...k: string[]) => k.reduce((t, m) => t + (used[m] || 0), 0), two = Math.max(1, Math.round(2 * mins));
    for (const m of ["snap_in", "pull_reveal", "travel"]) if (sum(m) < two) bad("move", 0, `${sum(m)} ${m}, need ${two}`);
    const kinds = ["follow", "arc", "roll_low", "descend", "whip", "zoom_hit"].filter((k) => used[k]);
    if (kinds.length < 2 || sum(...kinds) < two) bad("move", 0, `need ${two} shots from at least 2 of follow, arc, roll_low, descend, whip, zoom_hit`);
    if (pushes < Math.round(25 * mins)) bad("push", 0, `${pushes} pushes, need ${Math.round(25 * mins)}`);
    if (types.size < 9) bad("shot type", 0, `${types.size} of 9 shot types, missing ${TYPES.filter((t) => !types.has(t)).join(", ")}`);
  }
  if (holds > Math.max(1, Math.ceil(4 * mins))) bad("hold", 0, `${holds} holds: at most 4 a minute`);
  // not a template
  const seq = S.map((s) => s.type), runs: Record<string, number[]> = {};
  for (let i = 0; i + 4 <= seq.length; i++) (runs[seq.slice(i, i + 4).join(" > ")] ||= []).push(i);
  for (const k in runs) if (runs[k].filter((v, j, a) => !j || v - a[j - 1] >= 4).length >= 3) bad("template", runs[k][0] + 1, `"${k}" repeats 3 times`);
  for (const p of [2, 3]) for (let i = 0; i + 3 * p <= seq.length; i++) if (Array.from({ length: 2 * p }, (_, k) => seq[i + k] === seq[i + k + p]).every(Boolean)) { bad("template", i + 1, `${seq.slice(i, i + p).join(" > ")} three times in a row`); break; }
  const others = history.filter((h) => h.film !== filmName), j = (a: string[]) => "|" + a.join("|") + "|";
  for (const h of others) for (let i = 0; i + 6 <= seq.length; i++) if (j(h.types).includes(j(seq.slice(i, i + 6)))) { bad("template", i + 1, `6 shot types in the same order as "${h.film}"`); break; }
  const last = others[others.length - 1];
  if (last && long && j(last.types.slice(0, 4)) === j(seq.slice(0, 4))) bad("template", 1, `opens like "${last.film}"`);
  return { pass: !fails.length, fails, types: seq };
}
