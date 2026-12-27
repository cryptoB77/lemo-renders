// Crow court · THE MEASURABLE RULES of work/RULES.md, without rendering. Exit 0 = all PASS. Run from my-shorts:
//   npx esbuild shorts/crow-court/checks.ts --bundle --platform=node --outfile=out/cc_checks.cjs --log-level=error --alias:three=./node_modules/three/build/three.module.js && node out/cc_checks.cjs
import * as THREE from "three";
import { camera, SHOTS, words, cues, FRAMES, ID, everyone } from "./shots";
import { tamuFall, placeAt, FLOOR_DOCK, PLANK, bump, doorDeg, leverPull, SLEEVE_SLIPS } from "./stage";
import { boyPose } from "./acting";
import { mouthR, SACK } from "./Sack";
import { BENCH, H, PIT, BALCONY, TIGER_FEET, WALL } from "./layout";
import { ASK, CAPTION_Y } from "./wording";
import { TAMU2 as TAMU, HARU2 as HARU } from "./cast/cast_dt";
let bad = 0; const ok = (rule: number, name: string, pass: boolean, info = "") => { if (!pass) bad++; console.log(`${pass ? "PASS" : "FAIL"}  rule ${rule} | ${name}${info ? " | " + info : ""}`); };
const all = Array.from({ length: FRAMES }, (_, i) => i), who = (F: number, id: string) => everyone(F).find((p) => p.id === id), S = (id: string) => SHOTS[ID(id)];
const cam = new THREE.PerspectiveCamera();
const view = (F: number, x: number, y: number, z: number) => { const c = camera(F); cam.fov = c.fov; cam.aspect = 9 / 16; cam.near = 0.02; cam.far = 3000; cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.target); cam.rotateZ(((c.roll ?? 0) * Math.PI) / 180); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); const v = new THREE.Vector3(x, y, z).project(cam); return [(v.x + 1) / 2, (1 - v.y) / 2]; };
ok(2, "bench at least 3x a person", BENCH.h / H.bek >= 3, `${BENCH.h} m / Bek ${H.bek} m = ${(BENCH.h / H.bek).toFixed(2)}`);
{ const f = all.filter((F) => everyone(F).filter((p) => p.id === "tiger").length > 1); ok(3, "never two tigers", !f.length); }
{ const f = all.filter((F) => F >= 934 && F < 1178 && placeAt(F) === "court").filter((F) => { const c = who(F, "crow")!, t = who(F, "tamu")!; return Math.hypot(c.x - t.x, c.z - t.z) > 0.02 || Math.abs(c.y - t.y - t.h) > 0.02; }); ok(5, "crow on Tamu's head 934-1178", !f.length, f.slice(0, 3).join()); }
{ const c = who(1265, "crow")!; ok(5, "crow at the front of the dock in 14", c.z > 1.02 && c.z < 3); }
{ const f = all.filter((F) => F >= 92 && F < 1290 && placeAt(F) === "court").filter((F) => { const t = who(F, "tamu")!; return Math.hypot(t.x, t.z) > 0.9 || Math.abs(t.y - FLOOR_DOCK - (F < 113 ? PLANK * bump(F) : 0)) > 0.001; }); ok(6, "Tamu inside the dock on the closed doors 1c-14", !f.length); }
ok(7, "king and cook up in 2b, 6b and down from 8a", [160, 630].every((F) => who(F, "king")!.y === BALCONY.y && who(F, "cook")!.y === BALCONY.y) && all.filter((F) => F >= 742 && F < 1290).every((F) => who(F, "king")!.y === 0 && who(F, "cook")!.y === 0));
{ const f = all.filter((F) => F >= 1290).filter((F) => { const h = who(F, "haru"); return placeAt(F) === "court" && h && h.z > WALL.back; }); ok(9, "Haru never inside the court after 14", !f.length, f.slice(0, 3).join()); }
ok(15, "the one ask 1685-1745, upper part", ASK.from === 1685 && ASK.to === 1745 && ASK.y / 1920 > 0.08 && ASK.y / 1920 < 0.4 && !words.some((w) => /subscribe/i.test(w.t)));
{ const lo = Math.min(...all.filter((F) => F < 92).map((F) => tamuFall(F))); ok(16, "Tamu never below floor level", lo >= 0, `lowest ${lo.toFixed(2)} m`); const f = all.filter((F) => F < 84 && who(F, "tamu")!.y < who(F, "tiger")!.y + who(F, "tiger")!.h * 0.72); ok(16, "Tamu's feet above the tiger's lower jaw", !f.length, f.slice(0, 3).join()); }
{ let w = 0, t = ""; for (const id of ["crow", "tiger"]) { const p = (F: number, k: number) => { const q = who(F, id)!; return view(F, q.x, q.y + q.h * k, q.z); }; for (const k of [0, 1]) { const a = p(0, k), b = p(1908, k), d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (d > w) { w = d; t = id; } } } ok(18, "loop: 1908 matches frame 0", w < 0.02, `worst ${(w * 100).toFixed(1)} % of the frame (${t})`); }
ok(19, "holds only 10b and 12b", SHOTS.filter((s) => s.hold).length === 2 && S("10b").hold!.from === 970 && S("10b").hold!.to === 986 && S("12b").hold!.from === 1136 && S("12b").hold!.to === 1155);
ok(21, "skin colours", JSON.stringify(TAMU).toUpperCase().includes("#E0A06B") && JSON.stringify(HARU).toUpperCase().includes("#C98552"));
{ const r = Math.max(...all.filter((F) => F >= 1198 && F < 1231).map((F) => Math.abs(camera(F).roll ?? 0))); ok(26, "twist: roll 3-5 deg, low hit 1198, drone 1204", r >= 3 && r <= 5 && cues.some((c) => c.kind === "low_hit" && c.f === 1198) && cues.some((c) => c.kind === "drone" && c.f === 1204), `roll ${r.toFixed(1)}`); }
ok(31, "230 words, first on frame 0, captions at y 1344", words.length === 230 && words[0].f0 === 0 && CAPTION_Y === 1344);
ok(31, "44 shots, 1914 frames", SHOTS.length === 44 && SHOTS[43].b === FRAMES && FRAMES === 1914);
ok(16, "the pit is under the dock", PIT.half < 1.02 && Math.hypot(TIGER_FEET[0], TIGER_FEET[2]) < PIT.half);
{ const f: string[] = []; for (const v of [1, 2] as const) for (let F = 0; F < 84; F++) { const t = everyone(F, v).find((p) => p.id === "tamu")!, q = boyPose(F, v), th = (doorDeg(F) * Math.PI) / 180; for (const k of [q.footR, q.footL]) { const x = t.x + k.p[0] * 0.5, y = t.y + k.p[1] * 0.5 - 0.012; if (y < 0) f.push(`${F} below hinge`); if (F >= 35) for (const s of [-1, 1]) { const dx = s < 0 ? x + PIT.half : PIT.half - x; if (dx > 0 && Math.hypot(dx, y) < PIT.half + 0.03 && Math.atan2(y, dx) < th) f.push(`${F}`); } } } ok(43, "his feet stay above the closing doors, both versions", !f.length, f.slice(0, 5).join()); }
ok(43, "the lever shuts the doors: open until it moves, shut on 84", leverPull(0) === 0 && leverPull(84) === 1 && doorDeg(83) > 5 && doorDeg(84) === 0 && SLEEVE_SLIPS < 84);
ok(44, "Haru is nowhere to be seen before 92 (only his sleeve)", all.filter((F) => F < 92).every((F) => !who(F, "haru")));
ok(45, "sack: face readable 24+ frames, black 2-3 frames", all.filter((F) => F >= 1321 && F < 1363 && mouthR(F) > 600).length >= 24 && all.filter((F) => F >= SACK.shut && F < SACK.open && mouthR(F) < 1).length <= 3 && all.filter((F) => F >= SACK.shut && F < SACK.open && mouthR(F) < 1).length >= 2, `readable ${all.filter((F) => F >= 1321 && F < 1363 && mouthR(F) > 600).length}, black ${all.filter((F) => F >= SACK.shut && F < SACK.open && mouthR(F) < 1).length}`);
console.log(`RULES: ${bad ? "FAIL (" + bad + ")" : "PASS"}`); process.exit(bad ? 1 : 0);
