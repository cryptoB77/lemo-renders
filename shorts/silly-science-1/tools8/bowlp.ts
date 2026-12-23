// C8 helper: the bowl's place in the frame (fault 5). Env: FR, CAM optional (static)
import * as THREE from "three";
import { camOf, rules } from "../c8audit";
import { bowl, toM } from "../acting7";
for (const F of JSON.parse(process.env.FR!)) {
  const over = process.env.CAM ? (() => { const c = JSON.parse(process.env.CAM!); return { pos: c[0], target: c[1], fov: c[2], roll: 0 }; })() : undefined;
  const c = camOf(F, over as any), m = (process.env.RAW ? bowl(F).C : toM(bowl(F).C as any)) as any, v = new THREE.Vector3(...m).project(c), r = rules(F, over as any);
  const faces = r.v.seen.filter((s) => ["bek", "tamu", "haru"].includes(s.id) && s.box.front).map((s) => `${s.id} y${((s.head.y0 + s.head.y1) * 50).toFixed(0)} top${(s.head.y0 * 100).toFixed(0)}`);
  console.log(`F${F} bowl x${((v.x + 1) * 50).toFixed(0)} y${((1 - v.y) * 50).toFixed(0)} | ${faces.join(" ")} cut[${r.cut}]`);
}
