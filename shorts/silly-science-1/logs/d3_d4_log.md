# D3 / D4 LOG - silly-science-1 (every changed spec value: old -> new -> the measurement that required it)

## D3 - owner decision 2026-12-20
KEEP all D3 changes. Owner's words: "choose what right based on what you said". Exception given: ground-bounce and
shadow colour may be re-tuned for CB1. Later, for the albedos: "Yes if measured" (2026-12-20).

## D4 - CB1 shadow colour (cloud, 2026-12-20). Measured with logs/cb1_measure.py at frame 0
Method: the same frame rendered three times - normal, sun off (the true shadow colour of every surface), flat surface mask.
Lit = pixels where the sun adds > 18 L*; shadow = on-screen pixels the sun does not reach (|dL*| < 3). Medians.

| # | Value | File | Old (D3/spec) | New | Owner OK | Measurement that required it |
|---|---|---|---|---|---|---|
| 1 | hemisphere sky colour (= colour of every up-facing shadow) | lights.ts skyCol | #86aed6 | #d0a49a | yes (shadow colour) | old: sand shadow a* -5.7, b* -2.0 (grey-blue), separation +31.5 |
| 2 | ground bounce (= statue shade faces) | lights.ts groundCol | #6e4a62 | #966660 | yes (ground-bounce) | old: statue shade a* -1.9, separation +35.1 |
| 3 | sand albedo + ripple | set.ts sandMaterial | #f4e0b8 / #dcc292 | #eee3c6 / #d3c4a0 | "Yes if measured" | test 1 (D3 albedos, only bounce/shadow colours, 3 tries): best +14.3 / +13.4, lit sand b* rose to +42 |
| 4 | statue stone albedo | set.ts buildStatue | #e0cba4 | #e4d4c2 | "Yes if measured" | as #3 for the statue: best +13.4, lit statue b* +43.7 |
| 5 | KEY LIGHT COLOUR (spec section 3, not a D3 value) | lights.ts warm | #ffd9a0 | #fff6e4 | "Approve still and key" (2026-12-20) | test 2 (less yellow albedos, key kept, 2 tries): +21.7..+29.0; the yellow key alone puts lit sand at b* +31 whatever the albedo |
Kept at D3, unchanged: fog [38, 210], key strength x4.5, fill strength x2.45, env 0.16, painted sky top #7fb2dc.

## Result (frame 0, 1080x1920, logs/cb1_measure_1080.txt; "before" = the Mac C4 code re-rendered in the cloud, logs/cb1_measure_before_540.txt)
| | before | after | band |
|---|---|---|---|
| sand lit-minus-shadow b* | +31.5 | +10.9 | +2..+12 |
| statue lit-minus-shadow b* | +35.1 | +11.5 | +2..+12 |
| sand shadow a* | -5.7 | +7.3 | >= +3 |
| statue shade a* | -1.9 | +9.6 | >= +3 |
| L90-L50 (spec 6) | 15.9 FAIL | 21.5 PASS | >= 20 |
Honest limit: the shadows are now a COLOUR (rose-brown, about L*44 a*+7 b*+10 on sand), not the literal plum #4a293b
(L*21 a*+18 b*-5). With lit sand at b* +20, the band forces shadow b* >= +8, so literal plum and the band cannot both hold.
Why "before" is a cloud re-render: the Mac PNG was not pushed. The cloud render of the same code gives L90-L50 15.9,
not the Mac's 21.9 (hue_540.json): the two renderers differ, so all numbers here are cloud numbers.
