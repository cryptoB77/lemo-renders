# Channel profile: Gesmak (rename pending)
Status: signature look of this channel (lemo-opuscar register row "Gesmak"), set 2026-12-11. First film: The Man With a Window in His Stomach (Short).

## Name
Gesmak is being renamed. The new name isn't decided yet; Oddly True is the front-runner, with Wait, That Happened? and The Odd Archive as alternatives.
- **While pending:** start every Gesmak video with one line: "Reminder: Gesmak's new name isn't set yet."
- **The moment the owner names it, in any chat:** stop and ask: "Gesmak is now <name>. Shall I update the skills to match?"
- **On yes, in the same turn:**
  - rename this file to `channels/<new-slug>.md` and replace "Gesmak" in it;
  - lemo-opuscar: register row name, plus the `channels` field of the stickman-story-studio entry in `references/style-index.json` and `STYLE-INDEX.md`;
  - shotcraft: the channel-fit row and the `examples/gesmak-200-slam` folder;
  - the preference line (give him the new wording);
  - then regenerate MANIFEST.json, run `selftest.py files`, and send the changed zips.
- The skill's own name (stickman-story-studio) never changes: it serves every channel.

## Positioning
- **Tagline:** "True stories too strange to make up, acted out by stickmen."
- **Pillars:**
  - medical and body
  - crimes and cons
  - war and military absurdities
  - science accidents
  - odd jobs and laws
- **Every video:** one true story, a bizarre act in the first line, a proof beat, and a twist in the last 20%.
- **Formats:**
  - **Shorts, 9:16, 45-62 s:** the main output, tested.
  - **Longs, 16:9, 4-8 min:** a "5 stories too strange…" compilation, or one deep story in chapters. Not made yet.

## Look (signature: never give this exact look to another channel)
- **Palette:**
  - chalk slate #2E3538, chalk #F4F1E8
  - red #D2402F, gold #E8C45A
  - plank wood #8A5A3A, ink #241726
- **Boards:** DejaVu Sans Bold, white text with an ink outline.
- **Light moods:** day / lamp / golden / night, as in the first film.
- **Music:** numpy pizzicato, minor key, 100 BPM; it cuts dead at the twist.
- **Lemo inserts so far:** shotcraft score-slam for the big number.

## Voice
ElevenLabs on eleven_v4. Channel voice (set 2026-12-19, owner): Christian - Warm Documentary Narrator, voice_id KMLpM4tgKxYUlv81Ue0p, the voice of the first Short (takeA). Same voice for every Oddly True Stories film. Shorts at TEMPO 1.25, longs at TEMPO 1.0.

## Packaging
- **Title pattern (vidIQ 2026-12-11):** "The <Person> Who <Bizarre act>" or "He <did X> Through <Y>".
  - Examples: The Captain Who Sank His Own Ship on Purpose (8x); The Jar That Hid Two Nobel Prizes (6.4M).
  - Never use "Weird History" (an existing big brand).
- **Thumbnail:** the hook act from frame 0-60. Never the twist.
- **Hashtags:** #shorts #history plus 1 topic tag.

## Competition note
Zack D. Films (30M subs) makes 3D weird true stories. We differ with acted stickman stories and a real twist ending.
