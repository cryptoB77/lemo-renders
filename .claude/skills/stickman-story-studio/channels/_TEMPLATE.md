# Channel profile: <Channel name>
Fill this in, show it to the owner and get his OK before the first video for a new channel. Save it as `channels/<slug>.md`.

## Role of this skill on the channel
Choose one:
- **(a) Main look:** a whole-film spine, as on Gesmak. This needs its own re-skin (below), because no two channels may share a signature look (lemo-opuscar register rule).
- **(b) Inserts only:** stickman scenes cut into the channel's own look. The channel's own style skill keeps the main picture.

Once it's chosen, add or update the channel's row in the lemo-opuscar channel-looks register in the same turn.

## Re-skin (for role a; everything is done in story.js and audio.py, never in the engine)
- **Palette:** 4-6 hex colours, used for outfits, sets, sky and boards. It must clearly differ from every other channel using this skill: compare against `channels/*.md`.
- **Board font:** open licence only.
- **Light moods:** which of day / lamp / golden / night the channel uses, and what each one means.
- **Music:**
  - numpy (audio.py: change key, tempo, instrument), or
  - Suno via kie.ai (measure it with the `listen` skill), saved as work/music.wav.
- **Recurring character:** optional, with a fixed outfit in the `O` table.

Show the owner a 6-frame contact sheet of the re-skin and get his OK before the first full render.

## Voice
The channel's ElevenLabs voice and model, plus the tempo: Shorts 1.25, longs 1.0.

## Formats
Shorts (9:16) and/or longs (16:9), with their lengths. Add the series name if any.

## Packaging
- Title pattern, from vidIQ outliers for this niche.
- Thumbnail rule.
- Hashtags.
- Words never to use.

## Channel safety
Run channel-safety-audit before the first video, and originality-opinion-procedure before the first script.
