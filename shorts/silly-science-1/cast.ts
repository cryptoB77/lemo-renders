// silly-science-1 · THE CAST: data only (styles and resting faces). The shape of every person is the kit's card character.
// Rules (references/character_sheet.md §7, RULES.md O16/O20): invented designs only, 2-4 big saturated shapes each, at most ONE
// mark on the face, clothes MORE saturated than the background. Anti-sepia (set_spec 7): every costume carries a cool colour
// (teal, blue, green) so the lower frame is not all orange-brown. Nothing here is a real person, a real name or another series.
// NEVER: whips, chains, bound figures, religious symbols. The crew are cheerful workers, not prisoners.
import type { Style3 } from "./kitc/build";
import type { Face } from "./kitc/skeleton";

/** skin warmed by the late-afternoon light (the site light tints the whole character); lilac shade, never grey (sheet §8) */
const SKIN = "#FFFBF5", SHADE: [number, number, number] = [0.86, 0.8, 0.93];
const BASE = { stripeA: "#0E857F", stripeB: "#F5ECE8", bandana: "#D9962B", dots: "#D9962B", skin: SKIN, skinShade: SHADE };   // dots = band colour: plain headbands
const KILT = "#F3EBDD";          // (was) the white linen kilt; fix round 2026-12-24 F6 (owner): every body's lower part is now a coloured garment (GARMENT below)
/** fix round F6: the coloured lower garment of each design, picked to sit with its top and keep the cast apart (no white) */
const GARMENT: Record<string, string> = { tamu: "#8A5A2B", haru: "#A8322B", bek: "#2E5E35", crew1: "#9C4A2C", crew2: "#3E2F6E", crew3: "#1E4F8A",
  crew4: "#6B4A2E", crew5: "#A85A26", crew6: "#7A2E45" };

export interface CastMember { id: string; name: string; style: Style3; face: Face; /** standing height in D at size 1 = 3.3 D = 1.65 m */ size: number }

/** TAMU: small hauler, the one who pours. Teal tunic over a white kilt, a plain OCHRE headband (the bandana with dots in the
 *  same colour reads as a plain band). Round "O" eyes and a smile: the calm one who is right. Opens and closes the loop. */
export const TAMU: CastMember = {
  id: "tamu", name: "Tamu", size: 0.92,
  style: { ...BASE, size: 0.92, width: 0.92,
    clothes: [{ t: "plain", color: "#0E857F" }, { t: "band", s0: 0.0, s1: 0.3, color: GARMENT.tamu }, { t: "band", s0: 0.3, s1: 0.37, color: "#D9962B" }] },
  face: { eyes: "O", mouth: "smile", eyesY: 0.02, brows: { ang: 0.05, height: 0.02 } },
};

/** BOSS HARU: huge overseer. Royal-blue robe, a GOLD collar (a wide painted band at the shoulders),
 *  bald with three loose hairs, a big mustache (his one face mark). Half-lidded eyes and teeth: smug. */
export const HARU: CastMember = {
  id: "haru", name: "Boss Haru", size: 1.3,
  style: { ...BASE, size: 1.3, width: 1.32, hat: null, hairs: 3, mark: { t: "mustache" },
    clothes: [{ t: "plain", color: "#2F62C9" }, { t: "band", s0: 0.0, s1: 0.22, color: GARMENT.haru }, { t: "band", s0: 0.8, s1: 1.1, color: "#F2B92E" }] },
    // C6: the kit's furCollar drew a spiky gold star at size 1.3 (line-up still 1): the collar is a painted gold band only
  face: { eyes: "moon", lid: 0.42, mouth: "teeth", mouthTilt: -0.1, mouthScale: 1.05, brows: { ang: -0.14, height: 0 }, eyesY: 0.035 },
};

/** BEK: skinny worker who jokes, the mocker. Green-and-cream striped tunic, rib lines (skinny body), spiky dark hair, no hat.
 *  Smirk with one brow up (sheet §6 "smug with one brow up"). */
export const BEK: CastMember = {
  id: "bek", name: "Bek", size: 1.02,
  style: { ...BASE, size: 1.02, width: 0.8, hat: null, hair: { color: "#2B1E1A", theta: 0.62, spikes: 5, amp: 0.16 },   // amp: without it the spikes did not render (C6 round 1)
    clothes: [{ t: "stripes", a: "#3E9B4F", b: "#F1EBDD" }, { t: "ribs", s0: 0.45, s1: 0.85, n: 3, color: "#2B6E3A" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.bek }] },   // F6
  face: { eyes: "moon", lid: 0.55, mouth: "smirk", mouthTilt: 0.12, brows: { ang: 0.22, height: 0.05 }, eyesY: 0.02 },
};

/** THE CREW: six designs, one per hauler, no twins (C6 round 1). Cool tunics on purpose (blues, violet, sea green, slate);
 *  PLAIN headbands (dots = band colour: the kit's polka-dot pirate bandana is not used, K12) or hair. None in teal + ochre:
 *  that pair is Tamu's alone. Sizes 0.96-1.08, all bigger than Tamu (0.92). */
const headband = (c: string) => ({ bandana: c, dots: c });
export const CREW: CastMember[] = [
  { id: "crew1", name: "crew (navy, red band)", size: 1.0, style: { ...BASE, ...headband("#D8452C"), clothes: [{ t: "plain", color: "#384786" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.crew1 }] },
    face: { eyes: "moon", lid: 0.5, mouth: "smile", eyesY: 0.02 } },
  { id: "crew2", name: "crew (violet, bald)", size: 1.06, style: { ...BASE, size: 1.06, hat: null, hairs: 2, clothes: [{ t: "plain", color: "#6A4FA3" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.crew2 }] },
    face: { eyes: "line", mouth: "line", eyesY: 0.02 } },
  { id: "crew3", name: "crew (blue stripes, white band)", size: 1.04, style: { ...BASE, size: 1.04, stripeA: "#2C8ADC", stripeB: "#F4F4FB", ...headband("#F4F1EA"), clothes: [{ t: "stripes", a: "#2C8ADC", b: "#F4F4FB" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.crew3 }] },   // F6
    face: { eyes: "moon", lid: 0.4, mouth: "smirk", eyesY: 0.02 } },
  { id: "crew4", name: "crew (sea green, hair)", size: 0.98, style: { ...BASE, size: 0.98, hat: null, hair: { color: "#3B2A26", theta: 0.55, tufts: 3 }, clothes: [{ t: "plain", color: "#1F8A70" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.crew4 }] },
    face: { eyes: "arc", mouth: "smile", eyesY: 0.02 } },
  { id: "crew5", name: "crew (slate, orange band)", size: 1.08, style: { ...BASE, size: 1.08, width: 1.1, ...headband("#E8892B"), clothes: [{ t: "plain", color: "#4C6A92" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.crew5 }] },
    face: { eyes: "chevron", mouth: "wavy", eyesY: 0.02 } },
  { id: "crew6", name: "crew (indigo, spiky hair)", size: 0.96, style: { ...BASE, size: 0.96, width: 0.88, hat: null, hair: { color: "#2B1E1A", theta: 0.6, spikes: 4, amp: 0.12 }, clothes: [{ t: "plain", color: "#2E3A8C" }, { t: "band", s0: 0, s1: 0.3, color: GARMENT.crew6 }, { t: "band", s0: 0.3, s1: 0.36, color: "#F2B92E" }] },
    face: { eyes: "O", mouth: "teeth", eyesY: 0.02 } },
];

/** THE DONKEY: a running gag. Not a kit character (the kit has no animals): built in donkey.ts in the same card language
 *  (ink stick legs, ball hooves, a head that always faces the camera, flat painted shapes). Grey with a cream muzzle, the
 *  striped blanket P15 (teal / vermilion, set_spec), dark mane, a tail with a tuft. */
export const DONKEY_STYLE = { body: "#9C948C", belly: "#D9D2C8", muzzle: "#EDE6DA", ear: "#8A8179", earIn: "#E6B9B4", mane: "#4A3A36",
  blanketA: "#2F6F8F", blanketB: "#D8572F" };
