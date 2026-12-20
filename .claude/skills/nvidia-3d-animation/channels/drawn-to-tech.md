# Channel profile: Drawn to Tech (@DrawnToTech-77), tech-news documentary channel
Status: owner decision 2026-12-11; named and branded 2026-12-12. The former Hagat Betetkalem slot is repurposed to carry this skill (Nvidia 3D Animation) as its main look (role a). The old Arabic "talking objects" content does not fit, so all old videos and data are deleted before relaunch (channel-system path A rule).

## Name and brand (decided 2026-12-12)
- **Name:** Drawn to Tech. **Handle:** @DrawnToTech-77. **Channel ID:** UCJFq2dvZpjIWVhXs20pq20w.
- **Tagline:** "The tech story behind the headline." (alternate "Tech news, drawn.").
- **Logo:** Max (the viewer stand-in, hoodie, neutral face) in a circle with a green ring. **Banner:** dark dotted world map, small green location pins on San Francisco, Taipei and Tokyo, wordmark DRAWN TO TECH with "TO" in cyan, tagline with "headline." in gold. **Watermark:** a small transparent copy of the Max badge. Files: private repo `cryptoB77/automated-channels`, `channel-profiles/assets/drawn-to-tech/branding/`.
- The full channel run (description, About, translations, relaunch plan) is in the repo file `channel-profiles/drawn-to-tech.md`, which is the source of truth; this file is the skill's copy of the look and film log.
- The skill's own name (Nvidia 3D Animation, `nvidia-3d-animation`) never changes.

## Positioning (draft, confirmed at rebrand)
- **Niche:** tech and digital news documentaries in English: NVIDIA, AI updates, chips and the chip war, RAM and memory prices, Big Tech, CEO life stories.
- **Promise:** "The tech story behind the headline, explained in 8 minutes, drawn as a cartoon."
- **Pillars:** market moves (crashes, bubbles, prices) · company and boardroom sagas (governance facts only) · chips and supply chain · AI product shifts · CEO biographies.
- **Formats:**
  - **Longs, 16:9, 8:00-8:30 by default** (length menu at Stage 4).
  - **Shorts:** each long's best 45-60 s, re-cut at 9:16 later. Not built yet.
- **Ideal viewer:** 20-45, invests a little or follows tech, wants the why in plain words without a finance-bro tone.

## Look (signature: role a; never give this exact look to another channel)
- **Engine look:** StickStory cartoon documentary with 3D depth (`references/story-style.md`).
- **Palette:** ink #17110d base; accents green #76ff3a (NVIDIA-adjacent, use for "up"), red #ff3b30 ("down"), cyan #47d7ff (data), gold #ffc23d (money), violet #9b6bff (AI).
- **Fonts:** Kalam 700 for tags, Montserrat 800/900 for numbers, Anton for thumbnails.
- **Recurring character:** **Max**, the viewer stand-in (teal hoodie, brown swoop hair, worried-to-curious arc); also the channel logo.
- **Opener and closer:**
  - opener: cold open on a concrete moment, frozen with a counter, within the first 8 s;
  - closer: a centred end card (subscribe, a comment question, "Not financial advice · Facts as of <date>").
- **Music:** optional Suno bed (4 cues on the acts), ducked, -14 LUFS.
- **Voice:** ElevenLabs eleven_v4, "Christian - Warm Documentary Narrator" (`KMLpM4tgKxYUlv81Ue0p`) on video 1. It is kept as the channel voice unless he changes it at the rebrand.
- **lemo:** this skill is the spine. Per-section supporting styles come from the whole index, never the same combination in two films in a row (film log below).

## Packaging
- **Title pattern** (from video 1's vidIQ research): "<Main keyword> Explained: <the concrete hook>" or "How <actor> <did X>".
  - The main keyword goes early.
  - The title never repeats the thumbnail text.
- **Thumbnail:** 3 options (number / conflict / question), 2-4 words, readable at 160 px. Use YouTube Test & Compare.
- **Words never to use:** spy, affair, fraud, criminal about a real person (unless a court has ruled; then attribute it).

## Channel safety
- Run `channel-safety-audit` and `originality-opinion-procedure` at the rebrand, before upload 1.
- Real people appear as neutral caricatures only. Every claim is attributed. Disclaimers go on screen.

## Film log (never repeat a topic or a style combination)
| # | Slug | Title | Style combination | Status |
|---|---|---|---|---|
| 1 | ai-bubble-nov-2026 | AI Bubble Explained: What Really Happened in November (8:04) | spine only (no lemo pick logged; made before the plug-in) | Delivered 2026-12-11. Planned as the relaunch's first upload (assumption: confirm at the rebrand) |

## Rename and rebrand: DONE 2026-12-12
Steps 1-6 of the rename run are finished (G1 safety screen, name and handle, description and About, profile, branding, skills update). Step 7 (relaunch plan) is tracked in the repo profile.
