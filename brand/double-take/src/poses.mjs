// the approved-candidate poses: hero stand, bored glance (take 1), shock (take 2), and the reaction kit faces
import { drop, star, steam, line, g, INK, hand } from "./kit.mjs";
import { jug, splash, scroll, mallet } from "./cast.mjs";
const RED = "#F0503C";
export const POSES = {
  tamu: {
    hero: { face: { mouth: "smile", eye: { py: .05, pr: .62 }, brow: { ang: -6, y: -6 }, turn: .15 }, armL: [[-122, -300], [-92, -232]], armR: [[128, -296], [112, -206]], armRo: { hand: "grip", hs: .86 }, mid: jug(136, -176, 6, .9), },
    glance: { tilt: -3, hr: -5, hx: -6, face: { mouth: "bored", turn: .55, eye: { lid: .5, px: .85, py: .28, pr: .6, la: 4 }, brow: { ang: 2, y: 12 }, cheek: .35, wind: 0 }, armL: [[-104, -278], [-20, -244]], armLo: { hand: "grip", rot: 70 }, armR: [[104, -278], [26, -226]], armRo: { hand: "grip", rot: -70, }, mid: jug(0, -232, 0, 1.02) },
    shock: { jump: 46, tilt: 4, hy: -30, hs: 1.12, hr: -4, toe: -18, legs: [[-46, -120, -92, -34], [46, -120, 96, -22]], face: { mouth: "scream", ms: 1.02, my: 12, jaw: 58, lift: 62, browTop: true, wrapRot: 7, wind: 1.25, es: 1.36, esy: 1.1, eyDy: -14, eye: { pr: .3 }, brow: { ang: -14, y: -46 }, cheek: .7 }, armL: [[-150, -330], [-196, -452]], armLo: { hand: "open", hs: 1.05 }, armR: [[150, -330], [196, -440]], armRo: { hand: "open", hs: 1.05 },
      front: jug(-262, -600, -24, .84, splash(0, -92, .84)) + drop(290, -440, .9, 40) + drop(318, -380, .65, 60) },
  },
  haru: {
    hero: { face: { mouth: "grin", eye: { lid: .3, la: 10, px: .1, py: .15, pr: .55 }, brow: { ang: 12, y: 8 }, turn: .1, my: 4, jaw: 6 }, armL: [[-300, -470], [-214, -372]], armLo: { hand: "fist", sl: .84 }, armR: [[290, -500], [330, -610]], armRo: { hand: "grip", rot: 8, sl: .86 }, front: "", mid: "", scroll: true },
    glance: { tilt: 2, hr: 5, hx: 6, face: { mouth: "bored", turn: -.6, eye: { lid: .54, px: -.85, py: .3, pr: .56 }, brow: { angL: 2, angR: -10, yL: 14, yR: -8 }, my: 8, cheek: .35 }, armL: [[-300, -480], [-190, -376]], armLo: { hand: "fist", sl: .84 }, handsOver: true, armR: [[330, -580], [216, -704]], armRo: { hand: "pinch", rot: -72, hs: 1.25, sl: .8 } },
    shock: { jump: 34, tilt: -3, hy: -64, hs: 1.1, hr: 3, handsOver: true, legs: [[-84, -120, -130, -28], [84, -120, 132, -16]], face: { mouth: "scream", ms: .78, my: 14, jaw: 62, hairLift: 74, must: .75, mustY: -4, es: 1.34, esy: 1.12, eyDy: -14, eye: { pr: .28 }, brow: { ang: -14, y: -50 }, cheek: .9, flush: [RED, .3] }, armL: [[-330, -600], [-208, -700]], armLo: { hand: "open", hs: 1.4, rot: 14, sl: .84 }, armR: [[330, -600], [208, -700]], armRo: { hand: "open", hs: 1.4, rot: -14, sl: .84 },
      front: drop(-250, -960, 1.2, -40) + drop(-286, -880, .8, -60) + drop(256, -900, .8, 50) + scrollFly(300, -1010) },
  },
  bek: {
    hero: { hr: 4, face: { mouth: "smirk", turn: .2, eyeL: { lid: .42, la: 6 }, eyeR: { lid: .22, la: 4 }, eye: { px: .15, py: .1, pr: .58 }, brow: { angL: 8, angR: -14, yL: 6, yR: -14 } }, armL: [[-138, -536], [-70, -404]], armLo: { hand: "fist" }, armR: [[164, -596], [150, -722]], armRo: { hand: "pinch", rot: -52, sl: .72 } },
    glance: { tilt: 3, hr: 7, hx: 8, hy: 6, face: { mouth: "bored", turn: -.6, eye: { lid: .52, px: -.85, py: .28, pr: .58 }, brow: { angL: 0, angR: 4, y: 12 }, reedR: 24 }, armL: [[-146, -512], [44, -482]], armLo: { hand: "fist", rot: 74, sl: .96 }, armR: [[146, -500], [-46, -510]], armRo: { hand: "flat", rot: -58, sl: .93 } },
    shock: { jump: 40, tilt: -6, hy: -66, hs: 1.36, hr: 5, wind: 1, noMallet: true, legs: [["M-30 -350Q-120 -260 -86 -120", -86, -26, -14], ["M30 -350Q130 -270 104 -100", 104, -8, -20]], face: { mouth: "scream", ms: 1.06, my: 14, jaw: 74, lift: 46, hairS: 1.3, browTop: true, es: 1.36, esy: 1.14, eyDy: -10, eye: { pr: .28 }, brow: { ang: -14, y: -34 }, reed: false, cheek: .7 }, armL: [[-190, -640], [-236, -790]], armLo: { hand: "open", hs: 1.15, sl: .6, rot: -10 }, armR: [[150, -640], [252, -716]], armRo: { hand: "point", hs: 1.2, sl: .55, rot: 66 },
      front: drop(-206, -1070, 1.1, -40) + drop(-242, -1000, .75, -60) + reedFly(216, -900) + mallet(-206, -500, -52, .85) },
  },
};
function scrollFly(x, y) { return scroll(x, y, 32, .95); }
function reedFly(x, y) { return g(`translate(${x} ${y}) rotate(-30) scale(1.1)`, line("M0 0Q34 -4 74 -26", 13) + line("M0 0Q34 -4 74 -26", 6, "#8CCB3F") + `<path d="M70 -24Q82 -56 112 -58Q104 -26 74 -22Z" fill="#6DB23A" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>`); }
POSES.haru.hero.behind = "";
POSES.haru.hero.mid = scroll(346, -650, 8, 1.1);

// reaction kit: [label, face, extras drawn over the head]
export const REACT = {
  tamu: [
    ["Blush", { mouth: "smile", flush: [RED, .85], cheek: 1, eye: { px: -.7, py: .3, pr: .6 }, brow: { ang: -14, y: -6 } }, ""],
    ["Sweat", { mouth: "wavy", eye: { pr: .34, px: .4 }, brow: { ang: -14, y: -14 } }, drop(-120, -58, 1, -24) + drop(134, -10, .8, 20) + drop(-140, 30, .7, -20)],
    ["Steam", { mouth: "frown", flush: [RED, .95], eye: { lid: .34, la: 16, pr: .5 }, brow: { ang: 18, y: 16 } }, steam(136, 0, 1, .8) + steam(-136, 0, -1, .8)],
    ["Sparkle", { mouth: "laugh", es: 1.12, eye: { pr: .82 }, brow: { ang: -8, y: -16 } }, star(-134, -104, 1.1) + star(144, -140, .8) + star(-156, 34, .7) + star(140, 70, 1)],
    ["Prop: jug hat", { mouth: "blep", eye: { px: 0, py: -.7, pr: .55 }, brow: { ang: -8, y: -12 }, jugHat: true }, ""],
  ],
  haru: [
    ["Fury flush", { mouth: "grit", flush: [RED, 1.0], eye: { lid: .32, la: 18, pr: .45 }, brow: { ang: 20, y: 18 }, my: 10 }, ""],
    ["Sweat", { mouth: "wavy", eye: { px: -.6, pr: .36 }, brow: { ang: -14, y: -14 }, my: 8 }, drop(-138, -80, 1.2, -24) + drop(146, -70, 1, 24) + drop(-190, 20, .8, -30)],
    ["Steam", { mouth: "frown", flush: [RED, .9], eye: { lid: .4, la: 16, pr: .5 }, brow: { ang: 20, y: 20 }, my: 10 }, steam(180, -10, 1, .95) + steam(-180, -10, -1, .95)],
    ["Sparkle", { mouth: "grin", eye: { shut: "happy" }, brow: { ang: -4, y: -8 }, my: 6 }, star(-152, -120, 1.3) + star(170, -140, 1) + star(-190, 90, .8) + star(194, 80, 1.1)],
    ["Prop: scroll spyglass", { mouth: "oh", scope: true, eyeL: { shut: "happy" }, brow: { angL: 8, angR: -10, yL: 4, yR: -34 } }, ""],
  ],
  bek: [
    ["Blush", { mouth: "smile", flush: [RED, .85], cheek: 1, eye: { px: .7, py: .3, pr: .6 }, brow: { ang: -14, y: -4 } }, ""],
    ["Sweat", { mouth: "wavy", eye: { pr: .34, px: -.4 }, brow: { ang: -14, y: -12 }, reed: false }, drop(-112, -60, 1, -24) + drop(122, -40, .8, 24) + drop(118, 40, .7, 20)],
    ["Steam", { mouth: "frown", flush: [RED, .95], eye: { lid: .36, la: 16, pr: .5 }, brow: { ang: 18, y: 14 }, reed: false }, steam(122, -20, 1, .8) + steam(-122, -20, -1, .8)],
    ["Sparkle laugh", { mouth: "laugh", eye: { shut: "tight" }, brow: { ang: -6, y: -8 }, reed: false }, drop(-104, -20, .7, 60) + drop(108, -20, .7, -60) + star(140, 90, .9) + star(-140, 90, .8)],
    ["Swap: sand specs", { mouth: "smirk", shades: true, brow: { angL: 0, angR: -10, yR: -10 } }, star(120, -80, .9)],
  ],
};
