# Double Take: channel branding
- `step1/`: character upgrade sheet, one row per character, silhouette test, skin options A/B, two independent reviews.
- `src/`: the drawings as code ($0, no AI images). `kit.mjs` shapes, hands, eyes, mouths, reactions; `cast.mjs` Tamu, Boss Haru, Bek; `poses.mjs` poses and reaction kit; `sheet.mjs`, `silhouette.mjs`, `skin_options.mjs` make the pictures (`node src/sheet.mjs out.png`).
- Fonts: Dela Gothic One and Lilita One (SIL Open Font License), from npm @fontsource; set `FONT_DIR` to the folder that holds them.
- `refs/old_cast.png`: the old cast, rendered from a temporary copy of the finished Short. `shorts/silly-science-1` was not changed.
