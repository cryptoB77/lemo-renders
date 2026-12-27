// Crow court · FIGURES of a frame. The boy, the crow and the tiger are the rigs of rig/ in the poses of acting.ts, standing on the points of people(F).
// Everybody else is still a plain box of the true height (camera plan) until their own sheets are built in Part 3.
import * as THREE from "three";
import { people } from "./shots";
import { D_SCALE, LOOP, H, GATE, PIT, TIGER_FEET } from "./layout";
import { FLOOR_DOCK, placeAt, onLever, bump, SLEEVE_SLIPS } from "./stage";
import { sleeve, claw, tail, pointing } from "./rig/extras";
import { buildBoy } from "./rig/boy";
import { buildPuppet, type P2 } from "./rig/puppet";
import { CROW, CROW_FEET, CROW_PPM, crowJoints } from "./rig/crow";
import { TIGER, TIGER_PPM, foreleg, tigerJoints } from "./rig/tiger";
import { boyPose, crowPose, tigerPose, type Version } from "./acting";
import { cv } from "./textures";

const V = THREE.Vector3;
export const figures = (F: number, cam: THREE.PerspectiveCamera, version: Version = 1) => {
  const group = new THREE.Group(), kill: (() => void)[] = []; if (F >= 1506 && F < 1663) return { group, dispose: () => {} };
  const night = placeAt(F) === "store", tint = night ? "#8d9cd6" : "#ffffff", P = people(F, version), done = new Set<string>();
  // ---- the boy ----
  const b = P.find((p) => p.id === "tamu");
  if (b) {
    const g = new THREE.Group(), rel = cam.position.clone().sub(new V(b.x, b.y, b.z)).divideScalar(D_SCALE), floor = F >= 78 && F < 1663 && !night ? FLOOR_DOCK : 0, onFloor = F >= 78 && b.y - floor < 0.35;
    const boy = buildBoy(boyPose(F, version), { cam: [rel.x, rel.y, rel.z], light: [-0.42, 0.6, 0.68], color: night ? "#b9c4f2" : "#fff0dc", ambient: night ? "#7f8ed0" : "#ffffff", ground: (floor - b.y) / D_SCALE + 0.01, shadow: onFloor ? 0.42 : 0, night });
    g.add(boy.group); g.scale.setScalar(D_SCALE); g.position.set(b.x, b.y, b.z); g.name = "boy"; group.add(g); kill.push(boy.dispose); done.add("tamu");
    // air streaks above him: he is dropping, not floating
    if (F < 62) { const [k, y] = cv(800, 700); y.lineCap = "round"; for (const [x, y0, y1, w] of [[90, 60, 330, 13], [205, 0, 190, 15], [330, 40, 150, 11], [520, 20, 170, 12], [650, 0, 250, 15], [745, 120, 380, 12]]) { const q = y.createLinearGradient(0, y0, 0, y1); q.addColorStop(0, "rgba(255,255,255,0)"); q.addColorStop(1, "rgba(255,255,255,0.95)"); y.strokeStyle = q; y.lineWidth = w; y.beginPath(); y.moveTo(x, y0 + 8); y.lineTo(x, y1); y.stroke(); }
      const t = new THREE.CanvasTexture(k), m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.3), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false })); t.colorSpace = THREE.SRGBColorSpace; m.position.set(b.x + 0.08, b.y + 1.62, b.z - 0.25); group.add(m); kill.push(() => { t.dispose(); m.geometry.dispose(); (m.material as THREE.Material).dispose(); }); }
  }
  // ---- crows ----
  for (const c of P.filter((p) => p.id.startsWith("crow"))) {
    const p = crowPose(F, c.id), yaw = Math.atan2(cam.position.x - c.x, cam.position.z - c.z), n = new V(Math.sin(yaw), 0, Math.cos(yaw)), r = new V(Math.cos(yaw), 0, -Math.sin(yaw)), o = new V(c.x, c.y, c.z).addScaledVector(n, !night && (F < 742 || F >= 1744) ? (F < 110 || F >= 1853 ? 0.03 : 0.2) : 0.02), s = c.h / H.crow;
    if (p.reachFor) {   // the wing tip lies on the target as the camera sees it
      const T = F >= 1744 ? new V(...onLever(0, 0.84)).add(new V(...LOOP)) : new V(...onLever(F, 0.84)), k = T.clone().sub(cam.position), t = o.clone().sub(cam.position).dot(n) / k.dot(n), hit = cam.position.clone().addScaledVector(k, t).sub(o), at: P2 = [CROW_FEET[0] + (hit.dot(r) * CROW_PPM) / s, CROW_FEET[1] - (hit.y * CROW_PPM) / s];
      p.reach = p.reachT && p.reachT < 1 ? [520 + (at[0] - 520) * p.reachT, 760 + (at[1] - 760) * p.reachT] : at;
    }
    const q = buildPuppet("crow", CROW, crowJoints(p), CROW_PPM, tint); q.group.position.copy(o); q.group.rotation.y = yaw; q.group.scale.setScalar(s); q.group.name = c.id; group.add(q.group); kill.push(q.dispose); done.add(c.id);
  }
  // ---- the tiger: one drawing plane for body and head, front legs in the real space of the pit ----
  const t = P.find((p) => p.id === "tiger");
  if (t) {
    const p = tigerPose(F), g = new THREE.Group(), q = buildPuppet("tiger", TIGER, tigerJoints(p), TIGER_PPM, tint), k = p.paws, lift = Math.sin(Math.PI * k), rise = F < 100 ? Math.max(0, t.y - TIGER_FEET[1]) : 0 /* the paws stay on the rim when it lunges up */;   /* up over the rim, then down into the pit */ q.group.position.set(-0.23, 1.995, -0.12); g.add(q.group);
    const toCam = cam.position.clone().sub(new V(t.x, t.y + 2, t.z)).normalize();
    if (F < 80 || F >= 1897) for (const s of [-1, 1]) foreleg(g, kill, new V(s * 0.3 + 0.03, 1.6, 0.12), new V(s * (s < 0 ? 0.43 : 0.56), 2.14 - 0.5 * rise + 0.12 * lift - 0.8 * k * k, 0.66 - 0.4 * k), new V(s * (s < 0 ? 0.235 : 0.43), 2.1 - rise + 0.36 * lift - 0.9 * k * k, (s < 0 ? 1.27 : 1.22) - 0.97 * k), toCam, tint, s > 0);
    g.position.set(t.x, t.y, t.z); g.name = "tiger"; group.add(g); kill.push(q.dispose); done.add("tiger");
  }
  // Haru's sleeve on the lever (only the sleeve), the claw through the shut doors, the pointing benches, the tiger's tail in the gate
  if (F < 92) sleeve(group, kill, F, onLever(Math.min(F, SLEEVE_SLIPS), 0.6), cam.position);
  if (bump(F) > 0.05 && F < 113) claw(group, kill, bump(F), cam.position, PIT.half);
  if (F >= 74 && F < 150 && b) for (const f of P.filter((p) => p.id.startsWith("folk"))) pointing(group, kill, new V(f.x, f.y, f.z), new V(b.x, 1.6, b.z), Math.min(1, (F - 73) / 3));
  if (F >= 1663 && F < 1712) tail(group, kill, F, GATE.x);
  const m = new THREE.MeshStandardMaterial({ color: "#1f8c85" }); kill.push(() => m.dispose());
  for (const p of P) if (!done.has(p.id)) { const x = new THREE.Mesh(new THREE.BoxGeometry(p.h * 0.3, p.h, 0.12), m); x.position.set(p.x, p.y + p.h / 2, p.z); group.add(x); kill.push(() => x.geometry.dispose()); }
  return { group, dispose: () => kill.forEach((f) => f()) };
};
