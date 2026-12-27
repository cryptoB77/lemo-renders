// what the shot checker sees at the middle frame of each shot (or given frames)
import * as THREE from "three";
import { film, camera, people, ID } from "../../my-shorts/shorts/crow-court/shots";
import L from "../../my-shorts/shorts/crow-court/plan/shot-list.json";
const cam = new THREE.PerspectiveCamera(), sz = (f: number) => { const c = camera(f); return 2 * Math.hypot(...c.pos.map((v, i) => v - c.target[i])) * Math.tan((c.fov * Math.PI) / 360); };
const show = (f: number, id: string) => { const c = camera(f); cam.fov = c.fov; cam.aspect = 9 / 16; cam.near = .02; cam.far = 3000; cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.target); cam.rotateZ((c.roll ?? 0) * Math.PI / 180); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  const P = people(f).map((p) => { const q = (h: number) => { const v = new THREE.Vector3(p.x, p.y + p.h * h, p.z).project(cam); return [(v.x + 1) / 2, (1 - v.y) / 2]; }; const a = q(.88), b = q(0), t = q(1); return { id: p.id, sh: Math.abs(b[1] - t[1]), x: a[0], y: a[1], rel: (c.pos[1] - p.y) / p.h, d: Math.hypot(p.x - c.pos[0], p.y + p.h / 2 - c.pos[1], p.z - c.pos[2]) }; }).filter((p) => !p.id.startsWith("folk")).sort((a, b) => b.sh - a.sh);
  console.log(id.padEnd(4), f, "size", sz(f).toFixed(2), "pos", c.pos.map((v) => v.toFixed(2)).join(","), "|", P.slice(0, 5).map((p) => `${p.id} ${(p.sh * 100).toFixed(0)}% head(${p.x.toFixed(2)},${p.y.toFixed(2)}) rel${p.rel.toFixed(2)} d${p.d.toFixed(1)}`).join(" ; ")); };
const a = process.argv.slice(2);
if (a.length && !isNaN(+a[0])) a.forEach((f) => show(+f, "")); else (L as any[]).filter((r) => !a.length || a.includes(r.id)).forEach((r) => show(r.a + Math.floor((r.b - r.a) / 2), r.id));
