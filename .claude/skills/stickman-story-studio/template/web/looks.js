// NEW COSTUMES (r2c section 3), as per-placement look() overrides.
// cast.json is NOT edited: every entry here is merged over the cast outfit at placement time, which
// is the same additive route the corpse's grey-green skin already uses. That also settles the
// collision the reviewer found - cast.json's `cardinal` wears a PURPLE cap, and the brief wants
// cardinals in a red galero - without touching the file every other gate reads.
export const LOOKS = {
  // --- the two popes. Both wear the tiara, because a dead man dressed as a pope IS the story, so
  // they are separated by COLOUR and BUILD instead: Stephen carries a red mozzetta over the white.
  // r2d: no `belt`. o.belt is not a waist belt - it draws a crossed bandolier plus a buckle, and 17
  // of 18 roles wearing it was the single biggest thing still reading as "cheap". The clergy get the
  // engine's `dress` gown instead, which also covers the stick legs under a cassock.
  formosus:     { hat: "tiara", cap: "#f7f3ea", jacket: "#f4efe6", pants: "#f4efe6",
                  dress: "#f4efe6", pallium: "#e8c45a", buttons: "#c9a24a", boots: "#8e2f33",
                  moustache: "#8a8a8a" },
  stephen:      { hat: "tiara", cap: "#efe7d6", jacket: "#8e2f33", pants: "#f4efe6",
                  dress: "#f4efe6", pallium: "#e8c45a", buttons: "#e8c45a", boots: "#8e2f33",
                  moustache: "#3a3a3a" },
  // --- the cardinal: galero, red cape, gold buttons. Replaces the purple cap.
  cardinal:     { hat: "galero", cap: "#8e2f33", jacket: "#8e2f33", pants: "#6f2328",
                  dress: "#8e2f33", buttons: "#e8c45a", boots: "#22202a" },
  // --- bishops: mitre and crozier, purple gown under white
  theodore:     { hat: "mitre", cap: "#f2efe4", jacket: "#efe9dc", pants: "#6b4b86",
                  dress: "#6b4b86", buttons: "#c9a24a", crozier: "#c9a24a", boots: "#5a4636" },
  john:         { hat: "mitre", cap: "#efe7d6", jacket: "#e8e2d4", pants: "#7a2e8a",
                  dress: "#7a2e8a", buttons: "#c9a24a", crozier: "#d7b25c", boots: "#5a4636" },
  // --- the two judges, deliberately UNLIKE each other (review S1: they were separable only by a
  // moustache). lawyer keeps the flat cap and takes a RED band; philip has NO hat and a white bib.
  lawyer:       { hat: "coif", cap: "#2f2b38", jacket: "#2a2630", pants: "#201d26",
                  dress: "#2a2630", sash: "#9a2f2f", buttons: "#8a8a96", boots: "#14121a" },
  philip:       { hat: "hair", hair: "#3a332c", jacket: "#4a4a52", pants: "#3c3c44",
                  dress: "#4a4a52", collar: "#f2f2ee", buttons: "#9a9aa4", boots: "#14121a" },
  // --- the old pope: a WHITE SKULLCAP and a WHITE BEARD, no mitre (review S2: with a mitre he was a
  // third bishop). The beard is the one feature nobody else in the cast has.
  oldPope:      { hat: "cap", cap: "#f2efe6", jacket: "#ded6c4", pants: "#ded6c4",
                  dress: "#ded6c4", beard: "#eceae2", pallium: "#b99a46", buttons: "#b99a46",
                  boots: "#7a4b2a", moustache: "#dcdcdc" },
  // --- the rest of the named cast, kept distinct by colour, build and the six existing hats
  deacon:       { hat: "cap", cap: "#efe9dc", jacket: "#f0ebe0", pants: "#e6e0d2",
                  belt: "#c9a24a", boots: "#5a4636" },
  // `hair` takes its colour from o.HAIR (toon.js reads o.cap for a cap and o.hair for hair).
  // Without it mul() is handed undefined and the whole frame throws.
  monk:         { hat: "hair", hair: "#6b5a46", jacket: "#6b4a2f", pants: "#5d4028",
                  boots: "#3d2a1a" },
  guard:        { hat: "shako", cap: "#3a3f4a", jacket: "#4a5160", pants: "#343a45",
                  belt: "#22202a", buttons: "#b9bec8", boots: "#22202a" },
  kingBulgaria: { hat: "tophat", cap: "#5a1f5e", jacket: "#6b2470", pants: "#4a1850",
                  sash: "#e8c45a", belt: "#e8c45a", buttons: "#e8c45a", boots: "#2a2630" },
  arnulf:       { hat: "shako", cap: "#5a4636", jacket: "#7a6a4a", pants: "#5f5238",
                  sash: "#9a2f2f", belt: "#3d2a1a", buttons: "#c9a24a", boots: "#3d2a1a" },
  sergius:      { hat: "cap", cap: "#8e2f33", jacket: "#a84a3f", pants: "#7a3630",
                  sash: "#e8c45a", belt: "#e8c45a", buttons: "#e8c45a", boots: "#5a4636" },
  boniface:     { hat: "cap", cap: "#9a7f46", jacket: "#e4dbc8", pants: "#cfc4ad",
                  sash: "#b99a46", belt: "#b99a46", buttons: "#b99a46", boots: "#5a4636" },
  spoletoDuke:  { hat: "tophat", cap: "#2f4a3a", jacket: "#35563f", pants: "#28402f",
                  belt: "#c9a24a", buttons: "#c9a24a", boots: "#3d2a1a" },
  spoletoKid:   { hat: "cap", cap: "#4a6a5a", jacket: "#587a66", pants: "#3f5a4b",
                  belt: "#3d2a1a", boots: "#3d2a1a" },
  // r2d: the bonnet is no longer hard-coded straw - o.cap colours it now - so the fisherman's hat
  // stops reading as a blond pudding-bowl haircut.
  fisherman:    { hat: "bonnet", cap: "#4a6a7a", jacket: "#5d7f8f", pants: "#3a5260",
                  belt: "#3d2a1a", boots: "#3d2a1a" },
};
