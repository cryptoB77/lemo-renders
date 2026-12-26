// Cast for the Cadaver Synod film. GENERATED FROM web/cast.json -- the O table below IS cast.json's outfits,
// character for character. Never restyle a character here; change cast.json and regenerate.
// Builds come from cast.json too, so no two characters in a scene share build + scale + hat + colour.
import { LOOKS } from "./looks.js";
const O = {
  formosus: {"jacket": "#efe9dc", "pants": "#efe9dc", "boots": "#5a4636", "hat": "cap", "cap": "#e8c45a", "buttons": "#e8c45a", "sash": "#e8c45a", "moustache": "#d9d9d9", "build": "stout"},
  stephen: {"jacket": "#a82a35", "pants": "#7a1f29", "boots": "#2a1a1a", "hat": "cap", "cap": "#c9a24a", "buttons": "#e8c45a", "sash": "#e8c45a", "moustache": "#2a1a14", "build": "stout"},
  deacon: {"jacket": "#8a7a62", "pants": "#6a5a46", "boots": "#3a2a22", "hat": "hair", "hair": "#6a4a30", "belt": "#c9b890", "build": "kid"},
  guard: {"jacket": "#5a5f66", "pants": "#3a3f46", "boots": "#22202a", "hat": "shako", "buttons": "#bdbdbd", "belt": "#7a5a3a", "build": "adult"},
  cardinal: {"jacket": "#7a2e8a", "pants": "#5a2166", "boots": "#22202a", "hat": "cap", "cap": "#7a2e8a", "buttons": "#e8c45a", "build": "stout"},
  arnulf: {"jacket": "#2f5fa8", "pants": "#3b3f52", "boots": "#3a2a22", "hat": "cap", "cap": "#e8c45a", "buttons": "#e8c45a", "sash": "#e8c45a", "moustache": "#b8863a", "build": "stout"},
  spoletoDuke: {"jacket": "#3d7a4a", "pants": "#2a4a32", "boots": "#22202a", "hat": "cap", "cap": "#2a4a32", "buttons": "#e8c45a", "belt": "#e0a33a", "moustache": "#2a1a14", "build": "adult"},
  spoletoKid: {"jacket": "#3d7a4a", "pants": "#2a4a32", "boots": "#22202a", "hat": "cap", "cap": "#e8c45a", "build": "kid"},
  sergius: {"jacket": "#26222e", "pants": "#26222e", "boots": "#14121a", "hat": "cap", "cap": "#26222e", "buttons": "#8a8a96", "belt": "#c9a24a", "sash": "#c9a24a", "moustache": "#3a2a30", "build": "stout"},
  theodore: {"jacket": "#d9d2c0", "pants": "#d9d2c0", "boots": "#5a4636", "hat": "cap", "cap": "#3a3a46", "buttons": "#bdbdbd", "belt": "#c9a24a", "build": "adult"},
  john: {"jacket": "#e8dfc8", "pants": "#e8dfc8", "boots": "#5a4636", "hat": "hair", "hair": "#ececec", "buttons": "#e8c45a", "moustache": "#ececec", "build": "stout"},
  monk: {"jacket": "#6a4a32", "pants": "#6a4a32", "boots": "#3a2a22", "hat": "bonnet", "dress": "#6a4a32", "build": "adult"},
  fisherman: {"jacket": "#4a6a7a", "pants": "#3b3f52", "boots": "#3a2a22", "hat": "cap", "cap": "#c9b890", "moustache": "#8a6a4a", "build": "stout"},
  kingBulgaria: {"jacket": "#2a6a6a", "pants": "#4a3426", "boots": "#3a2a22", "hat": "tophat", "buttons": "#e8c45a", "sash": "#e8c45a", "moustache": "#2a1a14", "build": "stout"},
  oldPope: {"jacket": "#f4efe6", "pants": "#f4efe6", "boots": "#5a4636", "hat": "tophat", "buttons": "#bdbdbd", "moustache": "#ececec", "build": "adult"},
  boniface: {"jacket": "#5b2a86", "pants": "#efe6cf", "boots": "#3d1a5c", "hat": "cap", "cap": "#c9a24a", "buttons": "#c9a24a", "sash": "#ffffff", "belt": "#c9a24a", "moustache": "#7a7a7a", "build": "stout"},
  philip: {"jacket": "#c4691f", "pants": "#7a3f12", "boots": "#2a1a1a", "hat": "bonnet", "cap": "#d9a21b", "buttons": "#fff3c4", "sash": "#fff3c4", "belt": "#fff3c4", "moustache": "#6a4a1a", "build": "adult", "hair": "#d9a21b"},
  lawyer: {"jacket": "#4a5a6e", "pants": "#2f3a4a", "boots": "#14121a", "hat": "hair", "hair": "#9a9aaa", "buttons": "#8a8a96", "sash": "#eeeeee", "belt": "#eeeeee", "build": "adult"},
};
const S = { formosus: 1.05, stephen: 1.12, deacon: 0.82, guard: 1.15, cardinal: 0.94, arnulf: 1.18, spoletoDuke: 1.06, spoletoKid: 0.7, sergius: 0.95, theodore: 0.8, john: 0.9, monk: 0.96, fisherman: 0.98, kingBulgaria: 1.08, oldPope: 1.0, boniface: 1.15, philip: 1.1, lawyer: 0.9 };          // height scale per character (world.js supports scale per person)
const W = { formosus: 5, stephen: 3, deacon: 7, guard: 2, cardinal: 6, arnulf: 4, spoletoDuke: 1, spoletoKid: 2, sergius: 9, theodore: 8, john: 10, monk: 11, fisherman: 12, kingBulgaria: 13, oldPope: 14, boniface: 21, philip: 22, lawyer: 24 };          // seed per character (drives breathing/blink phase)

const LID = [0.5, 1, 1, 0.5];
const hh = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const blinkAt = (f, i) => {
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 900; n++) { const k = f - s; if (k >= 0 && k < 4) return LID[k]; s += Math.round(22 + 50 * hh(i * 31 + n, 13)); }
  return 0;
};
/** a character: every person breathes (bob) and blinks, and stands at exactly the cast sheet's height */
export const P = (f, id, x, z, opts = {}, extra = {}) => {
  const seed = W[id] ?? 1, y = extra.y ?? 0;
  const bob = extra.noBob ? 0 : 0.008 * Math.sin(f * 0.21 + seed * 1.7);
  const o = { mode: "stand", ...opts, blink: opts.blink ?? blinkAt(f, seed * 7) };
  // The costume pass (web/looks.js) is applied HERE so it reaches the FILM, not only the cast sheet.
  // It was first written as a sheet-only override, which meant every character in the actual picture
  // still wore the old outfit and the cardinal was still in his purple cap - the independent review
  // caught that CAST-LOOK.md claimed otherwise. O is never mutated: the look is merged over a copy,
  // so cast.json stays the single source of the base outfit and dead()'s look() still composes on top.
  return { o: { ...O[id], ...(LOOKS[id] || {}) }, okey: id, x, y: y + bob, z, seed,
           scale: S[id] ?? 1, opts: o, ...extra };
};
/** a walking character: faces the way it moves, legs driven by distance travelled (never a slide) */
export const walker = (f, id, x, z, dist, opts = {}, extra = {}) =>
  P(f, id, x, z, { mode: "march", phase: dist / 1.6, stride: 1, ...opts }, { side: true, noBob: true, ...extra });

/** A CROWD EXTRA: another instance of an existing cast entry, never a new character.
 *  Identical to P() except for the name. The name is the point: every gate matches `P(f, "` to find
 *  the shot's NAMED cast, and figure_check takes the LARGEST figure in the list as the subject size.
 *  If extras were emitted as P(), one extra near the lens would satisfy the 35% floor on a shot whose
 *  real subject is tiny -- a vacuous pass. X() keeps them out of every subject test, and the gates
 *  that SHOULD see them (card_clear, cross_check) match X() explicitly.
 *  `seed` and `scale` are overridden per extra so no two share a breathing phase or a height.
 */
export const X = (f, id, x, z, opts = {}, extra = {}) => P(f, id, x, z, opts, extra);

/** ADDITIVE LOOK OVERRIDE. A copy of a cast entry with some fields changed. cast.json is never
 *  edited and the shared entry in O is never mutated - this returns a new object for one placement.
 */
// LOOKS has to be in here too. dead() passes its own `o:` built from look(), which OVERRIDES the
// outfit P() computes - so without this the corpse kept the old cast outfit and Formosus, the title
// character, sat on the throne in the yellow cap while everyone around him wore the new costumes.
export const look = (id, over) => ({ ...O[id], ...(LOOKS[id] || {}), ...over });

/** THE CORPSE.
 *  Owner, 2026-12-25, having watched the clip: "in shots 1, 4 and 6 we only see a head and a torso
 *  behind the throne box, and the pale face reads as a live, startled man."
 *  He was right, and three of the four causes are in how we CALL the engine, not in the engine:
 *    - the face used expr "dazed", whose eye kind is "spiral". eyeKind() in toon.js only returns
 *      the closed "dash" eye when lid >= 1 AND the kind is not spiral, so the spirals never closed
 *      and read as cartoon-dizzy, i.e. alive and startled.
 *    - every P() breathes: world.js bobs the figure unless extra.noBob is set. The dead do not.
 *    - the skin was the living skin. toon.js already honours o.skin, so a corpse tone needs no
 *      engine change - only an overridden copy of the outfit.
 *  The fourth cause - that only his head and torso clear the throne box - is framing, and is fixed
 *  in the camera, not here.
 */
export const DEAD_SKIN = "#9fae98";          // grey-green, still inside the film's flat-paint look
export const dead = (f, id, x, z, opts = {}, extra = {}) =>
  P(f, id, x, z, { mode: "sit", expr: "neutral", blink: 1, ...opts },
    { o: look(id, { skin: DEAD_SKIN, moustache: "#6f6f6f" }), noBob: true, ...extra });

export { O, S, W };
