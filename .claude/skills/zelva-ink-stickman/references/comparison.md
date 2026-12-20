# Comparison: new library styles vs the skills we already own (2026-12-19)

Honest limits first. I viewed contact sheets of the library's study stills for three styles (Ink Stickman, Flat Stickmen in 3D, Collapse Documentary) and read all 13 guides plus the 8 pack prompts. I have NOT rendered a single frame in any new style, so nothing below is a quality score of output. It compares what each skill gives you to make a film, and what the look is aimed at.

## What a "library style" is, and what our skills are
| | New library skill (guide + pack prompt) | Our skill (ricks-clips, nvidia-3d-animation, ...) |
|---|---|---|
| Content | A written brief, measurements from a few reference videos (words/s, shot length, palette), study stills, sometimes a long prompt for Antigravity | A rendering engine or proven pipeline, install and selftest, measured checks, channel profiles, packaging and upload steps |
| Ready to render | No engine or assets ship with the guide (the guides say so) | Yes: installed and tested in our workspace (ricks-clips: kit v1.1 installed, typecheck clean, check PASS) |
| Process | Our wrapper adds 29 gates, independent reviewers, handoff and handback prompts | Same pattern, already used on real videos |
| Strength | Measured pacing numbers, more looks, a fresh visual target | Reliability and fewer surprises |

## Pair 1: Rick's Clips (ours) vs Flat Stickmen in 3D (new)
- The library's `02-flat-stickmen-in-3d` is the same look as Rick's Clips (flat ink stickman cards in a painted 3D world), and the pack's stickman-3d-style is a three.js engine spec for it.
- Numbers agree: library 3.4-3.75 words/s, 12-16 word hook; ours 205-245 words for 55-70 s, about 3.5 words/s.
- **Verdict: keep ricks-clips. flat-stickmen-in-3d is redundant for fables.** Reason: ours has an installed engine, selftest and 28 gates; the new one has only a brief. Use the new skill only to read its 21 stills and the pack's stickman prompt when ricks-clips needs a second opinion on camera or pacing. If you want to avoid clutter, do not add flat-stickmen-in-3d.

## Pair 2: Magnates Media look vs docucast (owner, 2026-12-19: docucast is our Magnates-style skill)
- The owner confirmed that docucast (story documentaries from painted plates and cut-outs under a moving camera; worked Wright brothers example) is the skill we built for the Magnates Media look. Its own reference study covers eight biography/company videos of two channels.
- The library's `11-collapse-documentary` (WeWork-style rise and fall: 3D figures in reconstructed scenes, documents, collage, chapter reveals; 110-199 wpm) targets the same family of channels but with 3D-looking figures instead of painted cut-outs.
- **Verdict: keep docucast; collapse-documentary is not added.** docucast is a full pipeline (facts, script, voice, shot plan, kie pictures, camera, sound, handoff). The library guide is a brief. Tested on a film: neither yet. If you want to know which LOOKS better, the fair test is a 20 s opening of the same story in each, judged by you; I run it only on your word.

## Pair 3: new styles that overlap other skills we own
| New skill | Overlaps | Verdict |
|---|---|---|
| evidence-board | evidence-board-template, open-case-evidence-board | Use ours (engines, channel rules). Take only measured pacing from the guide |
| atlas-documentary | tilt-atlas-map, complete-history-studio, entire-history-studio, map-explainer-shorts | Use ours for the engine; guide adds pacing only |
| product-launch | studio-launch-film, glass-hero-launch-film, neon-core-launch-film, launch-motion, shotcraft | Use ours; the guide is a short demo analysis |
| mannequin-documentary | blender-black-floor-documentary | Different look (white faceless figures, 2.35:1 vs black floor). Genuinely new; the Mixamo route makes it cheap to try |
| pixel-machine | pixelfx, advanced-explainer | New as a full cutaway story style |
| photoreal-3d-explainer | blender-3d, advanced-explainer | New as a human-scale-to-micro story; needs Blender (CPU render is slow, cloud GPU priced first) |
| blocky-avatar-stories | make-3d-video (3D Kaz) | Different tone (escalating comedy); genuinely new |
| ink-stickman | none (stickman-story-studio is 3D toon) | New; the best route costs money (Seedance) |
| clockwork, born-in-lore, trial-arc | none | New. Only the first 14-25 s are specified in the guides; the rest of a long is untested |
| mascot-explainer | advanced-explainer, talking-head-3d-shots-reel | New; pack only |

## What I would do
1. Keep ricks-clips and nvidia-3d-animation as they are.
2. Do not install flat-stickmen-in-3d, evidence-board, atlas-documentary or product-launch unless you want the guide's numbers on hand: they duplicate stronger skills.
3. Pilot the genuinely new looks one at a time on a free slot, each with a 15-20 s demo first: collapse-documentary, mannequin-documentary, blocky-avatar-stories, pixel-machine.
