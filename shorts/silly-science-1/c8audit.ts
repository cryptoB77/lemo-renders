// silly-science-1 · C8 AUDIT: what the film camera shows, frame by frame, measured on the DRAWN cast (joints as drawn) and the dressing
// as numbers (no render). Used by checks.ts (C8 block) and runnable alone for the per-shot table:
//   npx esbuild shorts/silly-science-1/c8audit.ts --bundle --platform=node --outfile=out/c8audit.cjs && node out/c8audit.cjs
import * as THREE from "three";
import type { Shot } from "./layout";
import { solvePose } from "./kitc/skeleton";
import { ACTORS7, actorsAt, CROWD7, drawnM, toD, toM, donkeyPose7 } from "./acting7";
import { donkeyHead } from "./donkey";
import { storyF, W1, W2, nose } from "./story";
import { filmCam, SHOTS, shotAt, zoomAt } from "./camera8";
import { FRAMES, CORNER_BASKETS, BASKETS, BASKET, COILS, PAPYRUS, PAPYRUS_SIZE, WATER, GLIDE_STAKES, GLIDE_JARS, tuftSpots, SLEDGE_LOAD, STATUE, floorY } from "./layout";

type M3 = [number, number, number];
export type Box = { x0: number; x1: number; y0: number; y1: number; front: boolean };
const NAMES = ["head", "chin", "shoulderR", "shoulderL", "elbowR", "elbowL", "handR", "handL", "hipR", "hipL", "kneeR", "kneeL", "ankleR", "ankleL", "toeR", "toeL"] as const;
export const NAMED = ["tamu", "haru", "bek", "crew1", "crew2", "crew3", "crew4", "crew5", "crew6", "donkey"];
export const camOf = (F: number, over?: Shot) => { const s = over ?? filmCam(F), c = new THREE.PerspectiveCamera(s.fov, 1080 / 1920, 0.05, 2500);
  c.position.set(...s.pos); c.lookAt(new THREE.Vector3(...s.target)); c.updateMatrixWorld(); c.updateProjectionMatrix(); return c; };
/** screen box (0..1, y down) of points; front = every point in front of the lens */
export function boxOf(c: THREE.PerspectiveCamera, pts: M3[], padM = 0): Box {
  let x0 = 9, x1 = -9, y0 = 9, y1 = -9, front = true; const inv = c.matrixWorldInverse;
  for (const p of pts) { const v = new THREE.Vector3(...p), vc = v.clone().applyMatrix4(inv); if (vc.z > -0.05) { front = false; continue; }
    const n = v.project(c), pad = padM > 0 ? (padM / (-vc.z * 2 * Math.tan((c.fov * Math.PI) / 360))) : 0, x = (n.x + 1) / 2, y = (1 - n.y) / 2;
    x0 = Math.min(x0, x - pad * (1920 / 1080) / 2); x1 = Math.max(x1, x + pad * (1920 / 1080) / 2); y0 = Math.min(y0, y - pad / 2); y1 = Math.max(y1, y + pad / 2); }
  return { x0, x1, y0, y1, front };
}
export const visible = (b: Box) => b.x1 > 0 && b.x0 < 1 && b.y1 > 0 && b.y0 < 1 && b.x0 < b.x1;
export const inside = (b: Box) => b.front && b.x0 >= 0 && b.x1 <= 1 && b.y0 >= 0 && b.y1 <= 1;
const clip = (b: Box) => ({ x0: Math.max(0, b.x0), x1: Math.min(1, b.x1), y0: Math.max(0, b.y0), y1: Math.min(1, b.y1) });
export const areaPx = (b: Box) => { const q = clip(b); return Math.max(0, q.x1 - q.x0) * 1080 * Math.max(0, q.y1 - q.y0) * 1920; };

/** the dressing a viewer could read as a "prop" (O25/O26): baskets (+ leeks), coils, papyrus, the water station, reed tufts, the sledge's
 *  jars, the glide stakes and jars. Set pieces (statue, sledge, mound, dunes, palms) and hand props (jug, bowl, reed, scroll, collar,
 *  flag) are not dressing. Each as a box of corners, metres. */
export type Prop = { id: string; pts: (F: number) => M3[] };
const boxPts = (cx: number, cz: number, hx: number, hz: number, y0: number, y1: number): M3[] => {
  const o: M3[] = []; for (const x of [cx - hx, cx + hx]) for (const z of [cz - hz, cz + hz]) for (const y of [y0, y1]) o.push([x, y, z]); return o; };
export const PROPS: Prop[] = [
  ...[...CORNER_BASKETS, ...BASKETS.slice(3)].map((b, i) => ({ id: `basket${i}`, pts: () => boxPts(b[0], b[1], BASKET.radius, BASKET.radius, floorY(b[0], b[1]), floorY(b[0], b[1]) + 0.58) })),
  ...COILS.map((c, i) => ({ id: `coil${i}`, pts: () => boxPts(c[0], c[1], c[2], c[2], floorY(c[0], c[1]), floorY(c[0], c[1]) + 0.16) })),
  ...PAPYRUS.map((p, i) => ({ id: `papyrus${i}`, pts: () => { const h = PAPYRUS_SIZE.length / 2, cx = Math.cos(p[2]) * h, sz = -Math.sin(p[2]) * h, r = PAPYRUS_SIZE.radius, y = floorY(p[0], p[1]);
      return [-1, 1].flatMap((s) => boxPts(p[0] + s * cx, p[1] + s * sz, r, r, y, y + 2 * r)); } })),
  { id: "water station", pts: () => boxPts(WATER.at[0], WATER.at[1], WATER.size[0] / 2, WATER.size[1] / 2, floorY(WATER.at[0], WATER.at[1]), floorY(WATER.at[0], WATER.at[1]) + WATER.jarH) },
  ...tuftSpots().map((t, i) => ({ id: `tuft${i}`, pts: () => boxPts(t.x, t.z, t.reach, t.reach, floorY(t.x, t.z), floorY(t.x, t.z) + 1.25 * t.reach + 0.1) })),
  ...GLIDE_STAKES.xs.map((x, i) => ({ id: `stake${i}`, pts: () => boxPts(x, GLIDE_STAKES.z, GLIDE_STAKES.r, GLIDE_STAKES.r, floorY(x, GLIDE_STAKES.z), floorY(x, GLIDE_STAKES.z) + GLIDE_STAKES.h) })),
  ...GLIDE_JARS.at.map((j, i) => ({ id: `gjar${i}`, pts: () => boxPts(j[0], j[1], GLIDE_JARS.r, GLIDE_JARS.r, floorY(j[0], j[1]), floorY(j[0], j[1]) + GLIDE_JARS.h) })),
  ...SLEDGE_LOAD.jars.map((j, i) => ({ id: `sledge jar${i}`, pts: (F: number) => { const dx = nose(F) - nose(0); return boxPts(j[0] + dx, j[1], 0.14, 0.14, 0.44, 0.86); } })),
];

/** every joint of an actor as DRAWN (metres), its head radius, for camera position camD (D units) */
export function drawn(a: typeof ACTORS7[0], Fs: number, camD0: M3) {
  // C8: a falling / lying hauler is drawn rotated about its fall pivot (Desert.tsx): the camera is seen from the rotated frame and the
  //   joints are turned back by the same angle, so the boxes, faces and the O41 'lying' test see the drawn body, not the upright pose
  const fl = a.fall?.(Fs); let q: THREE.Quaternion | null = null, Pm: THREE.Vector3 | null = null, camD = camD0;
  if (fl && fl.ang > 0.001) { const Dv = new THREE.Vector3(fl.dir[0], 0, fl.dir[1]), nAx = new THREE.Vector3(Dv.z, 0, -Dv.x).normalize(); q = new THREE.Quaternion().setFromAxisAngle(nAx, fl.ang);
    const P = new THREE.Vector3(...fl.pivot), cl = new THREE.Vector3(...camD0).sub(P).applyQuaternion(q.clone().invert()).add(P); camD = [cl.x, cl.y, cl.z]; const pm = toM([P.x, P.y, P.z]); Pm = new THREE.Vector3(...pm); }
  const p = a.pose(Fs, camD), tc = new THREE.Vector3(camD[0] - p.hips[0], 0, camD[2] - p.hips[2]).normalize(), jt: any = solvePose(p, tc);
  const facing = jt.front ? jt.front.x * tc.x + jt.front.z * tc.z : 1;   // K1: > 0.05 = the face is turned to the camera
  const o: Record<string, M3> = {}; for (const n of NAMES) { const v = (jt as any)[n] as THREE.Vector3; o[n] = drawnM(p, a.k, [v.x, v.y, v.z]);
    if (q && Pm) { const w = new THREE.Vector3(...o[n]).sub(Pm).applyQuaternion(q).add(Pm); o[n] = [w.x, w.y, w.z]; } }
  const r = Math.hypot(o.head[0] - o.chin[0], o.head[1] - o.chin[1], o.head[2] - o.chin[2]);
  return { o, r, facing };
}
export type Seen = { id: string; box: Box; head: Box; hPx: number; part: boolean; lying: boolean; dist: number; facing?: number };
/** what frame F shows: actors (named + extras, the donkey) and dressing props */
export function frameView(F: number, over?: Shot, FsOver?: number) {
  const Fs = FsOver ?? storyF(F), c = camOf(F, over), cp = (over ?? filmCam(F)).pos as M3, camD = toD(cp) as M3, seen: Seen[] = [];
  for (const a of actorsAt(Fs)) {   // C10: the row-12 haulers inside shot S5 are measured too
    const { o, r, facing } = drawn(a, Fs, camD), pts = Object.values(o), box = boxOf(c, pts, 0.09);
    const head = boxOf(c, [o.head], 2 * r), lying = o.head[1] < 0.5;
    if (!visible(box) && !(box.front === false && visible(box))) { if (!visible(box)) continue; }
    seen.push({ id: a.id, facing, box, head, hPx: (box.y1 - box.y0) * 1920, part: !inside(box), lying, dist: Math.hypot(o.head[0] - cp[0], o.head[2] - cp[2]) });
  }
  { const d: any = donkeyPose7(Fs), at: M3 = [d.at[0] / 2, 0, d.at[2] / 2], hx = Math.cos(d.heading) * 0.7, hz = -Math.sin(d.heading) * 0.7, hgt = 1.25 - 0.35 * d.sit;
    const pts: M3[] = []; for (const e of [-1.2, 1.2]) for (const w of [-0.3, 0.3]) for (const y of [0, hgt + 0.2]) pts.push([at[0] + e * hx + w * hz / 0.7, y, at[2] + e * hz - w * hx / 0.7]);   // both ends padded (head or tail either way), ears included
    const hd = donkeyHead(d, toD(cp) as any).head, box = boxOf(c, pts), head = boxOf(c, [[hd[0] / 2, hd[1] / 2, hd[2] / 2]], 0.32);   // the true head (D units -> m)
    if (visible(box)) seen.push({ id: "donkey", box, head, hPx: (box.y1 - box.y0) * 1920, part: !inside(box), lying: false, dist: Math.hypot(at[0] - cp[0], at[2] - cp[2]) - 0.7 }); }   // donkey: distance to its nearer end
  // props hidden behind the statue block (nearer than the prop, covering the prop's box centre) are not seen
  const stB = boxOf(c, boxPts(STATUE.at[0], STATUE.at[1], 1.1, 0.7, 0.4, 5.1)), stDist = Math.hypot(STATUE.at[0] - cp[0], STATUE.at[1] - cp[2]);
  const props = PROPS.map((p) => ({ id: p.id, box: boxOf(c, p.pts(Fs)), pts: p.pts(Fs) })).filter((p) => { if (!visible(p.box) || !p.box.front) return false;
    const mx = (p.box.x0 + p.box.x1) / 2, my = (p.box.y0 + p.box.y1) / 2, pd = Math.hypot(p.pts[0][0] - cp[0], p.pts[0][2] - cp[2]);
    return !(stB.front && stDist < pd - 1 && mx > stB.x0 && mx < stB.x1 && my > stB.y0 && my < stB.y1); });
  return { F, Fs, c, cp, seen, props };
}

/** the per-frame rule numbers (C8) */
export function rules(F: number, over?: Shot, close?: boolean) {
  const v = frameView(F, over), sh0 = shotAt(v.Fs), fovNow = (over ?? filmCam(F)).fov, sh = close === undefined ? { ...sh0, close: sh0.close === true || (sh0.closeFrom !== undefined && v.Fs >= sh0.closeFrom) || (zoomAt(v.Fs)?.e ?? 0) > 0 } : { ...sh0, close };   // fix round F8: a snap zoom is a deliberate close-up   // C10 review (O27 gap): only the shots marked close: true are deliberate close-ups; a 74 deg lens alone is not (fovNow kept for reference)
  void fovNow;
  const named = v.seen.filter((s) => NAMED.includes(s.id));
  // occlusion: a head behind the statue block or behind a nearer character's body (screen boxes, nearer first); C8: for every character
  const stX = STATUE.at[0] + (nose(v.Fs) - nose(0));   // C8: the statue block where the glide has carried it (it moves with the sledge)
  const stBox = boxOf(v.c, boxPts(stX, STATUE.at[1], 1.1, 0.7, 0.4, 5.1)), stD = Math.hypot(stX - v.cp[0], STATUE.at[1] - v.cp[2]) - 0.8;
  const inB = (b: Box, x: number, y: number) => x > b.x0 && x < b.x1 && y > b.y0 && y < b.y1;
  const occluded = v.seen.filter((s) => { const hx = (s.head.x0 + s.head.x1) / 2, hy = (s.head.y0 + s.head.y1) / 2;
    if (stBox.front && stD < s.dist && inB(stBox, hx, hy)) return true;
    return v.seen.some((o) => o.id !== s.id && o.dist < s.dist - 0.3 && o.box.front && inB({ ...o.box, x0: o.box.x0 + 0.15 * (o.box.x1 - o.box.x0), x1: o.box.x1 - 0.15 * (o.box.x1 - o.box.x0) }, hx, hy)); }).map((s) => s.id);
  const hidden = named.filter((s) => occluded.includes(s.id)).map((s) => s.id);
  const biggestHead = Math.max(0, ...named.filter((s) => s.box.front).map((s) => areaPx(s.head)));
  const tallest = Math.max(0, ...v.seen.filter((s) => s.box.front && !occluded.includes(s.id)).map((s) => areaPx(s.box)));   // C8: a character hidden behind the statue or a nearer body does not count as in frame
  const LC = { x0: 0.25, x1: 0.75, y0: 0.6, y1: 1.0 };
  const lcBad = v.props.filter((p) => { const q = clip(p.box); return q.x1 > LC.x0 && q.x0 < LC.x1 && q.y1 > LC.y0 && areaPx(p.box) > biggestHead; }).map((p) => `${p.id} ${(areaPx(p.box) / 1000).toFixed(0)}k>${(biggestHead / 1000).toFixed(0)}k`);
  const bigProp = tallest > 0 ? v.props.filter((p) => areaPx(p.box) > tallest).map((p) => p.id) : [];   // O26 applies when a character is in frame
  // O27: a character cut by a frame edge (not on a deliberate close-up; distant extras under 12 % of the height may leave the frame)
  // O27 as measured: a character (>= 12 % of the frame height) whose HEAD crosses a frame edge, outside the 74 deg close-ups.
  // Bodies cut at the knees by the bottom edge (a medium shot) are reported apart as bodyCut, not failed.
  // C10: a head is CUT when it straddles an edge (part in, part out); a head wholly outside the frame is not cut
  const headOut = (b: Box) => { const inX = b.x1 > 0 && b.x0 < 1, inY = b.y1 > 0 && b.y0 < 1; return inX && inY && (b.x0 < 0 || b.x1 > 1 || b.y0 < 0 || b.y1 > 1); };
  const cut = v.seen.filter((s) => s.box.front && !sh.close && s.hPx >= 0.12 * 1920 && headOut(s.head)).map((s) => s.id);
  const bodyCut = v.seen.filter((s) => s.part && s.box.front && !sh.close && s.hPx >= 0.12 * 1920 && !headOut(s.head)).map((s) => s.id);
  const behind = v.seen.filter((s) => !s.box.front && s.dist < 3).map((s) => s.id);
  const near = Math.min(9, ...v.seen.map((s) => s.dist));
  // subtitle band (camera_and_cuts 1): no eyes or mouth of a named, readable character inside 67-75 % of the height
  const band = named.filter((s) => s.box.front && s.hPx >= 0.2 * 1920 && (s.head.y0 + s.head.y1) / 2 > 0.62 && (s.head.y0 + s.head.y1) / 2 < 0.78).map((s) => s.id);
  // K1: Tamu, Haru and Bek, in frame and not hidden, never seen from behind
  const backs = named.filter((s) => ["tamu", "haru", "bek"].includes(s.id) && (s.facing ?? 1) < 0.05 && !hidden.includes(s.id) && s.head.x1 > 0.05 && s.head.x0 < 0.95 && s.dist < 10).map((s) => s.id);
  return { v, sh, lcBad, bigProp, cut, bodyCut, behind, near, band, named, hidden, backs };
}

if (process.env.C8AUDIT_MAIN) {
  const step = Number(process.env.STEP ?? 6);
  for (const s of SHOTS) {
    const fr: number[] = []; for (let Fs = Math.max(0, s.a); Fs < s.b; Fs += step) fr.push(Fs); if (s.a < 0) fr.push(2022);
    const agg = { lc: new Map<string, number>(), big: new Map<string, number>(), cut: new Map<string, number>(), band: new Map<string, number>(), near: 9, behind: new Map<string, number>() };
    const bump = (m: Map<string, number>, ks: string[]) => ks.forEach((x) => m.set(x.split(" ")[0], (m.get(x.split(" ")[0]) ?? 0) + 1));
    let mid = ""; for (const F of fr) { const r = rules(F); bump(agg.lc, r.lcBad); bump(agg.big, r.bigProp); bump(agg.cut, r.cut); bump(agg.band, r.band); bump(agg.behind, r.behind); agg.near = Math.min(agg.near, r.near);
      if (F === fr[Math.floor(fr.length / 2)]) mid = r.named.map((n) => `${n.id}:${(n.hPx / 19.2).toFixed(0)}%`).join(" "); }
    const fmt = (m: Map<string, number>) => [...m].map(([a, b]) => `${a}x${b}`).join(",") || "-";
    console.log(`${s.id.padEnd(22)} ${String(s.a).padStart(5)}-${s.b} n=${fr.length} | mid: ${mid}\n    LC>head ${fmt(agg.lc)} | prop>char ${fmt(agg.big)} | cut ${fmt(agg.cut)} | band ${fmt(agg.band)} | nearest ${agg.near.toFixed(2)} m | behind<3m ${fmt(agg.behind)}`);
  }
}
void FRAMES; void STATUE; void W1; void W2; void CROWD7;
