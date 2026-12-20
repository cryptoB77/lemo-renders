# Channel profile: <Channel name> (Nvidia 3D Animation)
Fill this in, show it to the owner and get his OK before the first video for a new channel. Save it as `channels/<slug>.md`.

## Role of this skill on the channel
Choose one:
- **(a) Main look:** a whole-film spine, as on Drawn to Tech. This needs its own re-skin (below), because no two channels may share a signature look (lemo-opuscar register rule).
- **(b) Inserts only:** Nvidia 3D Animation scenes (caricatures, 3D charts, night maps) cut into the channel's own look. The channel's own style skill keeps the main picture.

Once it's chosen, add or update the channel's row in the lemo-opuscar channel-looks register in the same turn.

## Re-skin (for role a; everything is done in the video folder (Kit.tsx tokens, cues.json, music plan), never in the shared engine kit)
- **Palette:** 4-6 hex colours, used for accents, chart colours, tags and title cards. It must clearly differ from every other channel using this skill: compare against `channels/*.md`.
- **Title font:** open licence only.
- **Opener and closer:** the recurring intro sting and end card for the channel.
- **Music:**
  - synthesized SFX only (the pack default), or
  - Suno via kie.ai (measure it with the `listen` skill), mixed with mix_music.sh.
- **Recurring character:** optional, with a fixed outfit and hair in rig2 props.

Show the owner a 6-frame contact sheet of the re-skin and get his OK before the first full render.

## Voice
The channel's ElevenLabs voice and model, plus the tempo: longs 1.0 (no speed-up).

## Formats
Shorts (9:16) and/or longs (16:9), with their lengths. Add the series name if any.

## Packaging
- Title pattern, from vidIQ outliers for this niche.
- Thumbnail rule.
- Hashtags.
- Words never to use.

## Channel safety
Run channel-safety-audit before the first video, and originality-opinion-procedure before the first script.
