---
name: story-toolkit
description: Catalogue of the Stick Story Remotion components (core, rig2, fx, fx2, thumb) with props, and recipes for common tech-news beats. Use while planning and coding scenes.
---
# core.tsx
`useSec()` {f,s,fps,fr} · `prog(s,t,d)` · `Cam keys={K[]} shake={[{t,amp}]}` (world camera + speed blur; K={t,x,y,z,r}) ·
`Depth d` parallax layer (d>1 far, <1 foreground, `blur`) · `Shot id a b inTr outTr dir` ("cut" only since 2026-12-27; films are built with `CalmFilm` from `calm.tsx`) ·
`Flash t` · `FreezeLook t t2` · `Finish` vignette · tokens `S`.
# rig2.tsx
`Character id x y R L pose impact expr talk sweat clipY rim prop` · `Look2` {hair spiky|side|swoop|bob|bald, hairColor, hairLight,
glasses none|round|rect|sun, hoodie [main,shadow,highlight], outfit hoodie|jacket|suit|tshirt, shirt, tie, print, skin[3], brow,
mustache, beard, wrinkles, earrings, lips} · `P2` poses: idle, deskRest, mouse, leanIn, recoil, headGrab, shrug, holdLook, slump,
point (add more: angles s/e per arm in degrees, lean, dx, dy, tilt, lookX/lookY, hand shapes) · `usePose2([{t,p,stiff}])` →
{pose, impact} · `useExpr2([{t,e}])`.
# fx.tsx
`Tag x y text sub t cps color size` typed lower third · `HandText` word-by-word handwritten caption · `Ring` (legacy; prefer RingBox) ·
`HandArrow` · `Pop` spring pop-in · `Sparkle` · `Shock` shockwave · `Particles` · `Beam` (SVG pillar) · `Counter` · icons
`RamStick` (legacy), `HbmStack`, `GpuChip`, `ChipFly`.
# fx2.tsx
`RamStick2 w id float rgb tone` realistic module with subtle shine · `RingBox x y w h t pad` exact enclosing ring ·
`Standee x y` upright element on a CSS-3D plane · `Box3D w dpt h front side top glow` 3D bar.
# thumb.tsx
`ThumbTitle parts pos size tilt depth` · `ThumbBackdrop base smoke bokeh rays` · `ThumbSparks` · `neon(color)` rim-glow style.

# Recipes
- **Price shock**: product page on a monitor (live HTML) → push to price → freeze + RingBox(measureText bbox) + "LAST YEAR" label →
  glide back → counter rolls to the new price in red, card shakes → character recoil (headGrab, shock, sweat) + punch-in.
- **Who makes it**: cross-fade to a tilted night map → beams rise at fabs (tags typed in screen space) → glide in → icon flips (RAM→HBM)
  → freeze + ring → routes with moving chips to the destination (GPU billboard grows brighter per arrival) → flash.
- **CEO story**: boardroom/stage plate, CEO caricature (from photos) presenting; on-screen stock ticker; reaction cut-ins; a
  freeze on the detail (ring box, contract, jacket zipper) with a handwritten label.
- **Market crash**: 3D bars/line on glossy floor; the hero bar collapses (height spring down) with debris particles; red counter "-$400B".
- **Two-character drama**: two-shot at a table → singles with name tags (`Tag` + sub) → reaction swaps on each line → wide shot.
