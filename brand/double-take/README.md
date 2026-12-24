# Double Take: channel branding
- `step1/`: character upgrade sheet, one row per character, silhouette test, skin options A/B, two independent reviews.
- `step1b/`: the redo in the Rick's Clips look, Tamu only: `tamu-test.png` and the review. **This is the current direction; `step1/` was rejected.**
- `step1c/`: strength B approved; four resting-eye options for Tamu and the review (`SCALE=2 engine/render.sh <working copy> <out> 4-10`, then `node src/eye_options.mjs <out> step1c/eye-options.png`).
- `engine/`: copy of the video engine's card character with the Double Take additions; `cast_dt.ts` = Tamu as data (old, A, B). Render: `engine/render.sh <engine working copy> <out folder>`, then `node src/tamu_test.mjs <out folder> step1b/tamu-test.png`.
- `src/`: (rejected step 1 style, except `tamu_test.mjs` and `render.mjs`) the drawings as code ($0, no AI images). `kit.mjs` shapes, hands, eyes, mouths, reactions; `cast.mjs` Tamu, Boss Haru, Bek; `poses.mjs` poses and reaction kit; `sheet.mjs`, `silhouette.mjs`, `skin_options.mjs` make the pictures (`node src/sheet.mjs out.png`).
- Fonts: Dela Gothic One and Lilita One (SIL Open Font License), from npm @fontsource; set `FONT_DIR` to the folder that holds them.
- `refs/old_cast.png`: the old cast, rendered from a temporary copy of the finished Short. `shorts/silly-science-1` was not changed.
