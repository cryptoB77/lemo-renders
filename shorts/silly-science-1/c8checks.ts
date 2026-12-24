// silly-science-1 · C8 camera checks (called from checks.ts). Every line measures the FILM camera (camera8.ts filmCam) frame by frame.
import * as THREE from "three";
import { rules, frameView, camOf, drawn, boxOf, visible, inside } from "./c8audit";
import { DONKEY_C7 } from "./story";
import { ACTORS7, HARU_CROWD7_E, actorsAt, toD } from "./acting7";
import { filmCam, SHOTS, shotAt, CUTS8, inInsert } from "./camera8";
import { storyF, W1, W2 } from "./story";
import { FRAMES, STATUE, GLIDE_STAKES, GLIDE_JARS, floorY } from "./layout";
type M3 = [number, number, number];
export function c8Lines(): { name: string; ok: boolean; detail: string }[] {
  const L: { name: string; ok: boolean; detail: string }[] = [], add = (name: string, ok: boolean, detail: string) => L.push({ name, ok, detail });
  // C10: the insert frames (f1537-1583) show the 2D cutaway, not the 3D world: nothing of the world is measured there
  const R = Array.from({ length: FRAMES }, (_, F) => { const r: any = rules(F); if (inInsert(F)) { r.lcBad = []; r.bigProp = []; r.cut = []; r.bodyCut = []; r.band = []; r.backs = []; r.near = 9; } return r; });
  const fr = (pred: (r: any) => boolean) => R.map((r, F) => (pred(r) ? F : -1)).filter((F) => F >= 0);
  const span = (fs: number[]) => (fs.length ? `${fs.length} f (first f${fs[0]}, last f${fs[fs.length - 1]})` : "0 f");
  // O25 / O26
  // O51 (owner 2026-12-23): "Keep the coil, O25 waived for this shot only." - coil0 in the laugh shot S4a (f379-446) is not counted
  const waived = (F: number, x: string) => storyF(F) >= 379 && storyF(F) < 447 && x.split(" ")[0] === "coil0";
  for (let F = 0; F < R.length; F++) R[F].lcBad = R[F].lcBad.filter((x: string) => !waived(F, x));
  const lc = fr((r) => r.lcBad.length > 0), big = fr((r) => r.bigProp.filter((p: string) => p !== "sledge").length > 0);
  const lcIds = [...new Set(lc.flatMap((F) => R[F].lcBad.map((x: string) => x.split(" ")[0])))];
  add("CHECK-O25 lower-centre", lc.length === 0, `frames with a dressing prop larger than the biggest named head in the lower-centre (x 25-75 %, y 60-100 %): ${span(lc)}${lcIds.length ? " - " + lcIds.join(", ") : ""}`);
  add("CHECK-O26 characters largest", big.length === 0, `frames where a dressing prop covers more screen than the largest character: ${span(big)} (hand props and set pieces - statue, sledge, mound - not counted)`);
  // O27: head cut by a frame edge, outside the 74 deg close-ups, characters >= 12 % of the height: runs of consecutive frames
  const runs: { id: string; a: number; n: number; shot: string }[] = []; const open: Record<string, number> = {};
  for (let F = 0; F <= FRAMES; F++) { const now = new Set<string>(F < FRAMES ? R[F].cut : []);
    for (const id of Object.keys(open)) if (!now.has(id)) { runs.push({ id, a: open[id], n: F - open[id], shot: shotAt(storyF(open[id])).id }); delete open[id]; }
    for (const id of now) if (open[id] === undefined) open[id] = F; }
  const named = ["tamu", "haru", "bek"], badRuns = runs.filter((r) => r.n > (named.includes(r.id) ? 12 : 20)), longest = [...runs].sort((a, b) => b.n - a.n).slice(0, 4);
  add("CHECK-O27 edge cuts", badRuns.length === 0, `head crossing a frame edge (exits and entries while the camera moves or a line walks past): ${runs.length} crossings, longest ${longest.map((r) => `${r.id} f${r.a} ${r.n} f`).join(", ")}; limit 12 f for Tamu/Haru/Bek, 20 f for crew and the donkey${badRuns.length ? "; OVER: " + badRuns.map((r) => `${r.id} f${r.a} ${r.n} f (${r.shot})`).join(", ") : ""}`);
  // O75 (C10 review r7 must-fix 1): the row-12 haulers' heads are not covered by Haru's body (torso: shoulders to hips, padded 0.22 m) f705-799,
  //   and do not sit on each other (head boxes overlap < 25 %)
  { const bad: string[] = []; const HAR = ACTORS7.find((a) => a.id === "haru")!;
    for (let F = 705; F < 800; F++) { const v = frameView(F), c = v.c, camD = toD(v.cp as M3) as M3, ho = drawn(HAR, storyF(F), camD).o;
      const torso = boxOf(c, [ho.shoulderR, ho.shoulderL, ho.hipR, ho.hipL], 0.22);
      const heads = actorsAt(storyF(F)).filter((a) => HARU_CROWD7_E.some((h) => h.id === a.id)).map((a) => { const { o, r } = drawn(a, storyF(F), camD); return { id: a.id, b: boxOf(c, [o.head], 2 * r) }; });
      const ov = (a: any, b: any) => Math.max(0, Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0)) * Math.max(0, Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0)) / ((a.x1 - a.x0) * (a.y1 - a.y0));
      for (const h of heads) { if (ov(h.b, torso) > 0.1) bad.push(`${h.id}@f${F} behind Haru`); for (const g of heads) if (g.id < h.id && ov(h.b, g.b) > 0.25) bad.push(`${h.id}/${g.id}@f${F} overlap`); } }
    add("CHECK-O75 row-12 haulers clear", bad.length === 0, bad.length ? `${bad.length} frame-hits, first ${bad.slice(0, 4).join(", ")}` : "f705-799: every row-12 hauler's head clear of Haru's torso and of each other"); }
  // camera never closer than 0.8 m to a character
  const nr = R.map((r) => r.near), nmin = Math.min(...nr), nF = nr.indexOf(nmin);
  add("CHECK-C8 camera distance", nmin >= 0.8, `closest camera-to-character distance ${nmin.toFixed(2)} m at f${nF} (>= 0.80)`);
  // faces in the caption zone (y 62-78 %)
  const band = fr((r) => r.band.length > 0);
  add("CHECK-C8 faces clear of captions", band.length <= Math.round(0.05 * FRAMES), `frames with a named face centred in the caption zone (y 62-78 %): ${span(band)} (<= 5 % of the film)`);
  // O32 statue in frame on "statue" (f268)
  { const c = camOf(268), pts: M3[] = []; for (const x of [-1.1, 1.1]) for (const z of [-0.7, 0.7]) for (const y of [0.5, 5.5]) pts.push([STATUE.at[0] + x, y, STATUE.at[1] + z]);
    const b = boxOf(c, pts), q = { x0: Math.max(0, b.x0), x1: Math.min(1, b.x1), y0: Math.max(0, b.y0), y1: Math.min(1, b.y1) }, share = b.front ? Math.max(0, q.x1 - q.x0) * Math.max(0, q.y1 - q.y0) : 0;
    add("CHECK-O32 statue on the word", b.front && share >= 0.08, `f268 ("statue"): the statue covers ${(share * 100).toFixed(0)} % of the frame (>= 8 %), shot ${shotAt(storyF(268)).id}`); }
  // O41 lying crew on screen <= 20 f
  const lying = fr((r) => r.v.seen.some((s: any) => s.lying && /^crew/.test(s.id) && visible(s.box))).filter((F) => F >= 1196 && F <= 1290);
  add("CHECK-O41 lying crew", lying.length <= 20, `frames f1196-1290 that show a hauler lying on the sand: ${span(lying)} (<= 20)`);
  // O42 W1 / W2: nothing that is re-dressed may be seen; the loop cut is hard at f2022
  const movers = ACTORS7.filter((a) => a.id !== "haru" && a.id !== "bek");
  const seenIn = (w: [number, number], ids: typeof ACTORS7) => { const out: string[] = [];
    for (let F = w[0]; F <= w[1]; F++) { const c = camOf(F), cp = filmCam(F).pos as M3, camD: M3 = [cp[0] / 0.5, cp[1] / 0.5, cp[2] / 0.5];
      for (const a of ids) { const { o } = drawn(a, storyF(F), camD); if (Object.values(o).some((p: any) => { const v = new THREE.Vector3(...(p as M3)).project(c); return v.z < 1 && Math.abs(v.x) < 1 && Math.abs(v.y) < 1; })) out.push(`${a.id}@f${F}`); } }
    return out; };
  // W2 movers are MEASURED: every actor whose head jumps more than 15 cm between two frames in W2 (or across its edges); the crew stand still there
  const jumpers = (w: [number, number]) => ACTORS7.filter((a) => { for (let F = w[0]; F <= w[1] + 1; F++) { const p = drawn(a, storyF(F - 1), [0, 4, -20] as M3).o.head, q = drawn(a, storyF(F), [0, 4, -20] as M3).o.head; if (Math.hypot(p[0] - q[0], p[2] - q[2]) > 0.15) return true; } return false; });
  const w2m = jumpers(W2);
  const w1 = seenIn(W1, movers), w2 = seenIn(W2, w2m);
  const roadIn = (() => { let n = 0; for (let F = W1[0]; F <= W1[1]; F++) { const c = camOf(F); for (let x = -2.6; x >= -14; x -= 0.4) { const v = new THREE.Vector3(x, floorY(x, 0), 0).project(c); if (v.z < 1 && Math.abs(v.x) < 1 && Math.abs(v.y) < 1) n++; } } return n; })();
  const dk2 = fr((r) => r.v.seen.some((s: any) => s.id === "donkey")).filter((F) => F >= W2[0] && F <= W2[1]);
  add("CHECK-O42 hidden windows", w1.length === 0 && roadIn === 0 && w2.length === 0 && dk2.length === 0 && CUTS8.includes(2022),
    `W1 f${W1[0]}-${W1[1]}: re-placed cast seen ${w1.length} times${w1.length ? " (" + w1.slice(0, 4).join(" ") + ")" : ""}, road ahead of the sledge in frame at ${roadIn} sample points; W2 f${W2[0]}-${W2[1]}: re-placed cast (${w2m.map((a) => a.id).join(" ")}) seen ${w2.length}, donkey seen ${dk2.length} f; hard loop cut at f2022 ${CUTS8.includes(2022) ? "declared" : "MISSING"}`);
  // O43 / O44 glide markers, f1384-1457
  { const items = [...GLIDE_STAKES.xs.map((x, i) => ({ id: `stake${i}`, x, z: GLIDE_STAKES.z, r: GLIDE_STAKES.r, h: GLIDE_STAKES.h })), ...GLIDE_JARS.at.map(([x, z], i) => ({ id: `jar${i}`, x, z, r: GLIDE_JARS.r, h: GLIDE_JARS.h }))];
    const best = items.map((it) => { let w = 0, hh = 0, on = 0; for (let F = 1384; F <= 1457; F++) { const c = camOf(F), y0 = floorY(it.x, it.z), pts: M3[] = [];
        for (const a of [0, Math.PI / 2, Math.PI, 1.5 * Math.PI]) for (const y of [y0, y0 + it.h]) pts.push([it.x + it.r * Math.cos(a), y, it.z + it.r * Math.sin(a)]);
        const b = boxOf(c, pts); if (!b.front || !visible(b) || b.x0 < 0 || b.x1 > 1) continue; on++; w = Math.max(w, (b.x1 - b.x0) * 1080); hh = Math.max(hh, b.y1 - b.y0); }
      return { ...it, w, hh, on }; });
    const passing = best.filter((b) => b.on > 0 && b.w >= 20), stakes = best.filter((b) => b.id.startsWith("stake") && b.on > 0);
    add("CHECK-O43/O44 glide markers", passing.length >= 3 && best.filter((b) => b.on > 0).every((b) => b.w >= 20) && stakes.every((s) => s.hh >= 0.03),
      `f1384-1457: ${best.map((b) => `${b.id} ${b.on ? `${b.w.toFixed(0)} px wide, ${(b.hh * 100).toFixed(1)} % tall, ${b.on} f on screen` : "not on screen"}`).join("; ")} - ${passing.length} pass the lens at >= 20 px (>= 3), stakes >= 3 % of the height`); }
  // set_spec 4: fov only 87.7 (base) or 74 (close shots) or between them while a push-in changes lens
  const fovs = Array.from({ length: FRAMES }, (_, F) => filmCam(F).fov), fl = Math.min(...fovs), fh = Math.max(...fovs);
  add("CHECK-C8 lens", fl >= 74 - 1e-6 && fh <= 87.7 + 1e-6, `fov ${fl.toFixed(1)}-${fh.toFixed(1)} deg (74 close, 87.7 base; set_spec 4)`);
  add("NOTE shots", true, SHOTS.map((s) => `${s.id} f${s.a}-${s.b}`).join(" | "));
  // O49 (owner 2026-12-23): the donkey whole in frame on its own beat, row 18 (the sit "enough" f1099-1125; the flag's landing on the mound top is the shot before the pan)
  { const pts: M3[] = []; const [dx, dz] = DONKEY_C7, y0 = floorY(dx, dz); for (const x of [dx - 0.3, dx + 0.3]) for (const z of [dz - 0.65, dz + 0.65]) for (const y of [y0, y0 + 1.3]) pts.push([x, y, z]);
    const bad: number[] = []; for (let F = 1099; F <= 1125; F++) { if (!inside(boxOf(camOf(F), pts))) bad.push(F); }
    add("CHECK-O49 donkey whole", bad.length === 0, `f1099-1125: the donkey's box (0.6 wide x 1.3 long x 1.3 m high round its mark, its length along z as it faces -z) inside the frame on ${27 - bad.length}/27 frames${bad.length ? `; out at f${bad[0]}-${bad[bad.length - 1]}` : ""}`); }
  return L;
}
