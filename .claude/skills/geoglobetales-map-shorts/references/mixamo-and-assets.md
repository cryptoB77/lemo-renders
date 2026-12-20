# Mixamo and free assets (all styles)

Sources: Adobe Mixamo FAQ (helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) and Adobe's community licensing FAQ, read 2026-12-19. Terms can change: re-read before a paid or large project.

## What Adobe's pages state
- Mixamo is free for anyone with an Adobe ID, no Creative Cloud subscription. Not available to Enterprise or Federated IDs, nor to users with a China country code.
- Characters and animations are royalty-free for personal, commercial and non-profit projects, including films and games.
- The auto-rigger and animation library are for bipedal humanoids only. It works best on a clean mesh centred at the origin.
- Only the last used character is stored online: save rigged characters locally.
- Adobe's community licensing FAQ: the one thing you cannot do is distribute the raw character and animation files themselves (team members on the same project may share them). Rendered video is fine.

## Practical notes (from our own use and common practice; NOT stated on Adobe's FAQ page, check in the Mixamo UI)
- The workspace cannot sign in to Adobe: **the owner downloads** from mixamo.com. Usual export: FBX Binary, "With Skin" for the first file, "Without Skin" for extra animations, "In Place" ticked for walk or run cycles when the camera or script moves the figure, 30 fps.
- Blender: File > Import > FBX. Mixamo files usually arrive in centimetres: check the scale (often 0.01) and that the feet stand on the floor. Retarget extra animations onto the same armature. three.js: FBXLoader, or convert to glTF in Blender.
- Re-skin freely (white mannequin material, toon outline, blocks). Do not present a Mixamo character as a named character or as a real person; that is our channel-safety rule, not Adobe's.
- Keep the files out of any public repo (that would be distributing raw files).

## Poly Haven (polyhaven.com), CC0
Models, HDRIs and textures. Search order and licence line are in the blender-3d skill. CC0: no credit needed; still record the asset name and URL in ASSETS.md.

## Other free sources (record the licence in ASSETS.md every time)
Wikimedia Commons (check each file), NASA media (public domain unless marked), Library of Congress, Rijksmuseum open data, Openverse (filter by licence).

## What gates W7 and C4 want to see
ASSETS.md with: file, source URL, licence, who downloaded it (owner or workspace), used in which shot.
