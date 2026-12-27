# Production sheet: sentence → image → transition

Purpose: the ONLY planning document of a video, one row per script sentence; it comes after the voice and before any code, and every beat, shot, cast position, camera move and sound cue comes from it.

## 1. Columns (one row per sentence of the script)
| Column | Rule |
|---|---|
| # and function | hook, context ("You see"), mockery, turn, bet, false alarm, question, mechanism, climax, ending |
| Anchor word | the word of `words_<lang>.json` where the beat lands |
| What is seen | who does what with which object; if the voice names an action, it is seen whole on its word (±1 f); hook visible within ≤ 1.3 s |
| Images (1-3) and scale | three scales per beat (medium/full, object macro, huge view); another scale before f40; never 6 s the same |
| Camera | `fov` (74-113, base 87.7), height, move (smooth, whip, push, cut), pushes in the stretch |
| Place and hero object | 4-6 places per video; one with the object that tells the joke (2-4 × the character) |
| Join | `fade` (default, 5 f), `move` (fly-through or glide) or `cut` (punch or reply only); starts on a spoken word (within 4 f) |
| Shot type and why | one of hook_mcu, wide_reveal, two_shot, insert_cu, reaction_cu, env_move, birds_eye, low_angle, over_shoulder, chosen by the line, with its own reason in words |
| Beat and light | normal = day; drama, emotion, decline = golden; mystery, explanation, twist = night; scheming = lamp (another light needs a written reason) |
| Pose and face | per word, from those the character kit already has (`kit/character/`); anything missing → "New" column |
| Reaction and world | who reacts (+2..+6 f) and what moves in the world (−4..+8 f from the verb); ≥ 2 living things per shot |
| Sound | one effect per movement, with its frame (becomes a cue of `audio/sound.py`) |
| Plant / payoff | what is planted and where it comes back |
| New | what must be built (object, set, face, effect) |

**Last row = the loop:** the last shot ends with the same subject, centre, size and camera speed as f0.

## 2. Example rows (format only)
| # | Function | Anchor | What is seen | Images | Camera | Place / hero | Transition | Pose and face | Reaction and world | Sound | New |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hook | "tied" | he ties a kite to the mast of his small fishing boat while others row | medium → kite macro (f25) → whole harbour | 87.7° at chest, push on "kite"; 100° on the macro | harbour / kite | cut on "nobody" | smug → nervous | the fisherman next to him looks over at +3 f; a gull takes off | rope knot on f0 | kite with tail |
| 2 | context | "see" | the kite pulls the line taut; the whole harbour points and laughs | full low angle of the pier | 87.7°, camera at 0.4 × | harbour / pier | cut inside the place | he clenches; neighbours laugh in a chain | a bucket tips over | line creak | sign "FISH" |
| … | | | | | | | | | | | |
| 18 | ending + loop | "kite" | the mocker ties a kite to his own boat | medium, same as f0 | same as f0 | harbour / kite | — (dead cut) | he is shocked | the gull takes off again | knot, cut dead | — |

## 3. Lists that fall out of the sheet (no new thinking)
- **Places:** name, light type, hero object, signs, living things. One set module per place.
- **Cast:** role, look, position per shot.
- **Beats:** anchor word → beat; type and amplitude → hits; bursts.
- **Effects:** each one with its word and its frame → `cues.json` for `audio/sound.py`.
- **New:** at most 1-2 things per video besides the places, each with its estimated cost.

## 4. Sheet check (once)
- [ ] Every sentence has a row and every named action is seen on its word.
- [ ] A close-up face in the first second; f0 already moving; a sound hit on f0.
- [ ] Another scale before f40; three scales per beat; no 6 s stretch the same.
- [ ] A new view at least every 2.5 s, none over 3 s; at most 2 hard cuts a minute; camera never still outside a declared hold; 25-45 pushes per minute.
- [ ] All 9 shot types; no repeated pattern; not the order of the last film. Exactly one twist: push-in, roll, low hit, then a drone.
- [ ] 1 top-down or cross-section on the mechanism; ≥ 2 object macros; 1 shot through something.
- [ ] 4-7 emotion hits with a chain reaction; 9 or more emotion changes with something in the world.
- [ ] One big exaggeration, with the ground and the sky reacting.
- [ ] 4-8 signs in the world, in English.
- [ ] The last row joins f0.
