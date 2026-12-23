import * as THREE from "three";
import { camOf, drawn } from "../c8audit";
import { ACTORS7 } from "../acting7";
import { filmCam } from "../camera8";
import { storyF } from "../story";
for (let F = 1810; F <= 1827; F += 3) { const c = camOf(F), cp = filmCam(F).pos; const L: string[] = [];
  for (const a of ACTORS7) { const { o } = drawn(a, storyF(F), [cp[0] / 0.5, cp[1] / 0.5, cp[2] / 0.5] as any); const ins = Object.entries(o).filter(([, p]) => { const v = new THREE.Vector3(...(p as any)).project(c); return v.z < 1 && Math.abs(v.x) < 1 && Math.abs(v.y) < 1; }).map(([k]) => k); if (ins.length) L.push(`${a.id}:${ins.join(",")}`); }
  console.log(F, L.join(" ")); }
