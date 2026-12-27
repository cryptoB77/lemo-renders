---
name: story-pipeline
description: Stage 8 build of a Stick Story tech-news video after the viewer says "start" - voice, word timing, scene planning, plates, characters, maps, charts, SFX mix, QA and chunked final render.
---
# Stick Story pipeline (Stage 8). Paths from the pack root. V=02-videos/<slug>, E=00-setup/engine, PUB=$E/public/<slug>, SRC=$E/src/videos/<slug>.

## 1 Voice
- Viewer file(s) → join in order → `python3 00-setup/tools/voice/trim.py $V/in/vo.* $V/vo` (shortens only long pauses).
- Or self-voice: `python3 00-setup/tools/voice/tts_kokoro.py 01-assets/tts $V/script_spoken.txt $V/vo/tts am_michael 1.08`
  (pick the voice the viewer chose; check duration ≈ words/150 min).
- `cp` the trimmed wav to `$PUB/vo.wav`.
## 2 Word timing
`ffmpeg -i $PUB/vo.wav -ar 16000 -ac 1 $V/vo/vo16.wav` → `python3 00-setup/tools/voice/align.py $V/vo/vo16.wav $V/vo/script.txt $V/vo/words.json`
(script.txt = spoken words; unknown words → `spoken.json` next to it, e.g. {"NVIDIA":"en vidia","HBM":"h b m"}). Sanity-check vs silences.
## 3 Plan (`$V/plan.md`, short)
- Split into **scenes of 4-12 s**, grouped into **locations** (a room, a boardroom, a map, a chart stage, a street…). Reuse a
  location's plates across its scenes; change camera angle/position instead of rebuilding.
- Per beat: `word → acting (pose/expression/prop) → camera → graphic → SFX`. Signature moves to sprinkle: freeze+ring+label on a
  detail, cross-fade to a map, black caption card, 3D chart slam, character reaction punch-in.
- Ledger check (`_ledger.md`): never reuse a location layout, camera path or chart type from the last 2 videos; vary character
  outfits/colours, map regions, chart forms (bars, line, stacked chips, money pile, timeline).
## 4 Characters
- Generic characters: build `Look2` (hair, colours, outfit). Real people: LOOK at the viewer's photos and map: hair style + colour,
  glasses type, face features (mustache/beard/wrinkles), skin tone (skin triple), signature outfit (e.g. black leather jacket =
  outfit "jacket"), accessories. Keep it recognisable but cartoon. Record the Look in `$V/cast.md` for reuse.
- Acting: use `usePose2([{t,p,stiff}])` with P2 poses (extend P2 with new poses when the script needs an action: pocket reach,
  hold-up, point, typing, clapping…). Expressions via `useExpr2`. Props in hand via `prop`.
- Seated behind a desk: `clipY` = desk top so the torso hides behind it while hands stay visible.
## 5 Environments (plates)
- Write `$SRC/Plates.tsx` with plate components (2400x1400 canvas, world = px - 240/160), register them as 1-frame compositions,
  then `cd $E && bash ../tools/render_plates.sh <slug> PlateA PlateB …`. Use SVG gradients, `feTurbulence` textures (wood, plaster,
  fabric), `feDiffuseLighting`, blur for depth, light pools, reflections. Layers: far (d≈2.4), wall/back (d=1), mid props, desk, fg (d≈0.7 + blur).
- Live layers over plates: screens (HTML), LEDs, fans, steam, flicker, light spill (`mixBlendMode: screen`).
## 6 Maps
`bash 00-setup/tools/fetch_basemap.sh 2010 01-assets/maps` → `python3 00-setup/tools/make_map.py 01-assets/maps/world_2010.geojson $PUB/world.json --lon0 .. --lon1 .. --lat-top .. --lat-c 0 [--wrap]`
→ a map plate component like `_example-ram/MapPlate.tsx` (night style) rendered once to JPEG at 1.6x → scene uses CSS-3D tilt
(`perspective`, `rotateX`), `Standee` beams/icons, routes in an SVG on the plane, clouds at translateZ.
## 7 Assemble
`$SRC/Video.tsx` with `<CalmFilm scenes end>` (styles/stickstory/calm.tsx: per scene `a`, `C` picture, `O` fixed labels, optional `keys` and `show`), plus `<Audio src={staticFile("<slug>/mix.wav")} />` as its child.
Register in `$E/src/Root.tsx`. `npx tsc -p .` must pass.
## 8 SFX + mix
Write `$SRC/cues.json` (`{"duration", "cues":[{t,name,gain,pan?,loop?}], "ticks":[{t,t2,n,gain}]}`): roomtone/ambience bed
-34 dB, whoosh on glides -17..-22, pop on UI -22..-25, freeze + marker on freezes -15/-19, sparkle -21,
beam -19..-21, boom on big reveals -11, boing/thud on shocks -16, womp on sad beats -20, blip for flying items -24, ticks under
counters -24. Then `bash 00-setup/tools/finalize_mix.sh $SRC/cues.json $PUB/vo.wav $PUB/mix.wav`.
## 9 QA
Stills at every ring/freeze/label/reaction (`npx remotion still <Comp> /tmp/x.jpg --frame=N --scale=0.5`) - LOOK; then a
quarter-res draft of the riskiest scene + `contact_sheets.py --fps 3`. Fix: ring enclosure, overlaps, clipping, clutter, weak acting.
## 10 Final render + delivery
`cd $E && bash ../tools/render_long.sh <Comp> ../../99-exports/<slug>.mp4 public/<slug>/mix.wav 60` (background; resumable).
Contact sheet of the final every 2 s → LOOK. Copy `voiceover-trimmed.mp3`, write credits. Update STATUS.md + `_ledger.md`.
