<!-- Our own 4 s tests of this look, 2026-12-19. -->

# Test findings: DoomPerk look (read with common-tests.md)

Route tested: free three.js toon scene (ORIGINAL cast: orange-headed hero, red-headed yellow-bodied bully), 4 s, 960x540. Reviewer fidelity 4/10: the heads are plain spheres with dot eyes, the corridor is low-poly with a thin outline, there is no cutaway illustration.
- Worked: teal and lilac lighting, outlined number card ("214") on a chest, white bottom caption with a dark outline, hard cut.
- FAULTS to prevent: the number card held motionless from 3.0 s (add a slow drift or scale pulse); one cut in 4 s (reference 0.44 to 0.61/s); frames 1 to 4 nearly static; a caption written as "into locker" reads as a typo (write grammatical captions); an orange head was clipped by the left edge during a move.
- The close match needs hand-inked outlines and soft-shaded sets. The AI route WAS tested later (see below).
- The code route is a placeholder for layout, captions and number-card timing only.

## AI route test (2026-12-19): kie.ai stills + Seedance 2.0
- Cost $0.88 measured: 3 Nano Banana stills (hero, bully, hallway set) $0.06 + one 4 s 720p 16:9 silent clip $0.82 (the same settings cost $1.22 on the Miko clip, so quote $0.82 to $1.22 and report the real charge from the balance). Under the $1.28 cap.
- Reviewer fidelity 5/10, fit to show as a labelled rough test. Set, ink outlines and glossy floor 8/10, lighting 7/10, colour-block bodies 7/10; number cards, captions and cutaway illustration 0/10 (added in code later, not by the video model).
- FAULTS to prevent next time: (1) a hard vertical purple/teal seam down the ceiling and far wall: ask for a soft gradient or one key light with a coloured rim; (2) locker action: the door opened before contact and the kid vanished: write one action per shot, door closed until the shove, a slam after; (3) a yellow flash with no cause: only ask for a flash on a visible impact; (4) one detected cut, three by eye; the guide wants 0.44 to 0.61 cuts per second.
- Verdict: the AI route is the closest to the reference; the code route stays a placeholder. Original cast only (orange and red round heads, not the channel's black blobs).

## Measured on the owner's kie.ai account (2026-12-19). Price from THESE, never from third-party pages
- Nano Banana (google/nano-banana): 4 credits = $0.02 per image (1 credit is about $0.005).
- Seedance 2.0 (bytedance/seedance-2), 4 s, 720p, no audio, 3 reference images: 9:16 cost $0.82 (164 credits, about $0.205/s); 16:9 cost $1.22 (244 credits, about $0.305/s). Quote $0.82 to $1.22 per 4 s clip until the difference is confirmed, and say it is an estimate. A third-party page had quoted $0.82 for 16:9: it was wrong by 50 %.
- A 4 s look test (3 stills + 1 clip) costs about $0.88 to $1.28. Check the balance before and after each paid call and tell the owner the real cost.

## How a kie.ai test is built (worked)
1. Three stills with Nano Banana: two character sheets and one set, created with `POST https://api.kie.ai/api/v1/jobs/createTask` (model `google/nano-banana`, input `prompt`, `output_format`, `image_size`). Poll `jobs/recordInfo?taskId=`. The key is read from the owner's key file or environment, never typed into a prompt or file.
2. LOOK at the three stills before any video spend. Character sheets can add stray text (a caption "KRONOS" appeared under a giant): say "no text on the sheet" in positive wording ("a plain grey background with nothing written on it") and re-draw if it shows.
3. One Seedance clip: model `bytedance/seedance-2`, input `prompt`, `reference_image_urls` (all three stills, never together with `first_frame_url`), `resolution`, `aspect_ratio`, `duration`, `generate_audio` false for look tests. Write one action per shot and name each character the same way in every shot.
4. Contact sheet (12 to 16 frames), cut count with ffmpeg scene 0.25, then the independent reviewer, then the clip goes to the owner with an honest label.

## What 4 s tests showed on every style
- Every test had ONE cut in 4 s (0.25 cuts/s). All four references cut faster (0.44 to 1.15 cuts/s). A real build plans many short clips (about 4 to 6 s of AI footage each, cut inside to at least one change every 1.5 s) and joins them in code. A 2 s motionless close-up is a retention fault: hold a still close-up at most 1.5 s.
- No audio was generated in the tests: loudness and sound design are untested for these four skills.
- Independent reviewers scored the four tests 3 to 5 out of 10 against the references. Treat the skill's first real video as a test, not a guaranteed match.
