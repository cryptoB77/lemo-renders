<!-- Our own 4 s tests of this look, 2026-12-19. -->

# Test findings: Lockopia look (read with common-tests.md)

## Free code route (three.js primitives): NOT a match
Characters were capsules with blank skin-and-cap domes, no faces; reviewer fidelity 3/10; the owner called it "horrible". Compared with the reference (inked humanoids with faces, props, depth, soft light) it is a placeholder, not a lookalike. Better render settings do not fix this: primitives cannot reach the look. Mixamo rigs would add a body but not the ink line or faces, so they do not close the gap either.
Use the code route only for layout, timing and label tests, and label it "placeholder".

## Paid route (kie.ai stills + Seedance): the route that gives a result close to the original
Tested with an original thief (yellow jacket, red cap) and guard (navy uniform, moustache), 9:16, 4 s, silent. Reviewer fidelity 4/10 but it looks like a real 3D cartoon with expressive faces. Cost $0.88 in total.
Faults found, each with its fix for the build:
1. The style was glossy soft-shaded Pixar-like 3D with a hairline edge; the reference is flat fills with thick rough ink lines. Prompt: "flat cel colour fills, thick dark rough ink outlines, painted paper grain". Untested: test it on the stills first (cheap, $0.02 each).
2. No dollhouse top-down shot and no red label pop-ups. Make the top-down shot as its own clip or still, and add the red labels (defence names) in code over the clips: AI text can come out garbled, so never ask the video model to write the labels.
3. A character vanished between two frames (the guard popped out at about 3 s). Every exit must be visible: say where the character walks to, or cut away before the exit.
4. The room's shape drifted in the wide shot (wall height and windows changed). Keep wide shots to 2 s or less, or move only the camera, and always check the last frame against the first.
5. A 2.2 s near-static close-up hold and one cut in 4 s (reference: 0.5 to 0.9 cuts/s). Cut the hook in the first 1.5 s.
6. The thief appeared from behind the guard without an entry. Describe each entrance.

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
