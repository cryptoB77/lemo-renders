// silly-science-1 · CHECKS WITHOUT RENDERING: the camera path and the measurable rules from RULES.md, on all 2030 frames.
//   npm run check:silly-science-1      (esbuild bundles this for node, then runs it)
// Exit 0 = all PASS, 1 = something FAILS. It only reports: fix the numbers in layout.ts and run it again.
// NOTE: imports layout.ts ONLY. desert.ts / world.ts / lights.ts paint canvas textures and need a browser.
// CONTACT CHECKS: the cast does not exist until C6, so checkContacts returns at C7 with feet, hands and air.
import { readFileSync } from "fs";
import { checkCamera } from "../../checkers/camera_check";
import { desertCam, FRAMES, HEIGHT, FPS, LOOP, STATUE, CHAR_H, FOV_BASE, CAM_H } from "./layout";

if (process.argv.includes("--help") || process.argv.includes("-h")) {
  console.log(`checks.ts: measures the silly-science-1 shot without rendering it.
  CAMERA : cuts, still frames, roll, field of view and pace of the camera path (layout.ts desertCam)
  RULES  : the measurable rules of RULES.md (script wording, duration, loop, camera height, hero scale)
Usage: npm run check:silly-science-1   (exit 0 = all PASS, 1 = something FAILS)`);
  process.exit(0);
}

// RULE K11: at most 12 cuts, roll <= 2 deg/frame, still frames <= 8 %
const CUTS: number[] = [];
const cam = checkCamera({ frames: FRAMES, height: HEIGHT, shot: desertCam, cuts: CUTS,
  limits: { maxCuts: 12, maxRollStep: 2, maxStillPct: 8 } });

// ---------------- RULES (RULES.md) ----------------
const RL: string[] = []; let rpass = true;
const rline = (name: string, ok: boolean, detail: string) => {
  RL.push(`${ok ? "PASS" : "FAIL"}  ${name}: ${detail}`); if (!ok) rpass = false; };

const here = "shorts/silly-science-1/";
const script = readFileSync(here + "script.txt", "utf8");
const words = script.trim().split(/\s+/).length;

// O18: the word "pyramid" never appears in the film
const pyr = (script.match(/pyramid/gi) ?? []).length;
rline("CHECK-PYRAMID (O18)", pyr === 0, `${pyr} occurrences of "pyramid" in script.txt`);

// O17: narration says "scientists found", never "the Egyptians did this"
const hasSci = /scientists found/i.test(script);
const hasEgy = /the egyptians (did|used|pulled|moved)/i.test(script);
rline("CHECK-WORDING (O17)", hasSci && !hasEgy,
  `"scientists found" ${hasSci ? "present" : "MISSING"}; "the Egyptians did..." ${hasEgy ? "PRESENT (forbidden)" : "absent"}`);

// kit G list: 205-235 words
rline("CHECK-WORDCOUNT", words >= 205 && words <= 235, `${words} words (205-235 allowed)`);

// K11: declared framings at least 16 frames apart
const gaps = CUTS.slice(1).map((c, i) => c - CUTS[i]);
const minGap = gaps.length ? Math.min(...gaps) : Infinity;
rline("CHECK-CUTGAP (K11)", minGap >= 16,
  CUTS.length < 2 ? `${CUTS.length} cuts declared, nothing to space yet` : `closest framings ${minGap} frames apart (>= 16)`);

// O8: 55-70 s, the voice decides
const secs = FRAMES / FPS;
rline("CHECK-DUR (O8)", secs >= 55 && secs <= 70, `${secs.toFixed(2)} s from ${FRAMES} frames at ${FPS} fps (55-70 s)`);

// C3: the word times are the clock - the last word must land inside the film
const wordsJson = JSON.parse(readFileSync(here + "words_en.json", "utf8")) as { w: string; a: number; b: number }[];
rline("CHECK-WORDTIMES", wordsJson.length === 211 && wordsJson[wordsJson.length - 1].b <= secs,
  `${wordsJson.length} words, last ends ${wordsJson[wordsJson.length - 1].b.toFixed(2)} s <= ${secs.toFixed(2)} s`);

// D2 / K5: no on-screen text is built - no sign geometry anywhere in the set
const setSrc = readFileSync(here + "set.ts", "utf8") + readFileSync(here + "world.ts", "utf8");
const drawsText = /fillText|strokeText|TextGeometry|troika/.test(setSrc);
rline("CHECK-NOTEXT (D2, K5)", !drawsText, drawsText ? "the set draws text (forbidden by D2)" : "no text drawn anywhere in the set");

// O6: the loop - frame 0 and the last frame share the framing
const a = desertCam(0), b = desertCam(FRAMES - 1);
const dPos = Math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1], a.pos[2] - b.pos[2]);
const dTgt = Math.hypot(a.target[0] - b.target[0], a.target[1] - b.target[1], a.target[2] - b.target[2]);
rline("CHECK-LOOP (O6)", dPos <= 0.6 && dTgt <= 0.25 && Math.abs(a.fov - b.fov) < 0.01,
  `frame 0 vs ${FRAMES - 1}: camera moved ${dPos.toFixed(2)} m (<= 0.60), target ${dTgt.toFixed(2)} m (<= 0.25), fov delta ${Math.abs(a.fov - b.fov).toFixed(2)}`);

// look_and_light 3: camera height 0.6-0.75 x character height
let hLo = Infinity, hHi = -Infinity;
for (let F = 0; F < FRAMES; F++) { const y = desertCam(F).pos[1]; hLo = Math.min(hLo, y); hHi = Math.max(hHi, y); }
rline("CHECK-CAMHEIGHT", hLo >= 0.6 * CHAR_H - 1e-6 && hHi <= 0.75 * CHAR_H + 1e-6,
  `${hLo.toFixed(2)}-${hHi.toFixed(2)} m (band ${(0.6 * CHAR_H).toFixed(2)}-${(0.75 * CHAR_H).toFixed(2)} m for a ${CHAR_H} m character)`);

// look_and_light 3: vertical fov never below 70 deg on the wide
rline("CHECK-FOV", FOV_BASE >= 70, `base fov ${FOV_BASE} deg (never < 70)`);

// set_spec 4 / rule O6: the hero must actually FILL subjectH of the frame at the loop mark, not just be big in metres
const framing = (F: number) => {
  const c = desertCam(F);
  const d = Math.hypot(c.pos[0] - STATUE.at[0], c.pos[2] - STATUE.at[1]);        // ground distance to the statue
  const visible = 2 * Math.tan((c.fov * Math.PI / 180) / 2) * d;                  // metres of frame height at that distance
  return STATUE.height / visible;                                                 // share of frame height the statue covers
};
const f0 = framing(0);
rline("CHECK-FRAMING (O6)", Math.abs(f0 - LOOP.subjectH) <= 0.10,
  `statue covers ${(f0 * 100).toFixed(1)} % of frame height at the loop mark (spec ${(LOOP.subjectH * 100).toFixed(0)} % +- 10)`);

// look_and_light 6: one hero object, 2-4 x the character in its shot
const heroX = STATUE.height / CHAR_H;
rline("CHECK-HERO", heroX >= 2 && heroX <= 4, `statue ${STATUE.height} m = ${heroX.toFixed(2)} x a ${CHAR_H} m character (2-4 x)`);

console.log(["CAMERA", ...cam.lines, "", "RULES", ...RL, "",
  "CONTACTS: deferred to C7 (no cast built yet - feet, hands and air are measured there)", "",
  `RESULT: ${cam.pass && rpass ? "PASS" : "FAIL"}`].join("\n"));
process.exit(cam.pass && rpass ? 0 : 1);
