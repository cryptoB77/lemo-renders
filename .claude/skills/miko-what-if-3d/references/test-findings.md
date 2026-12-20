<!-- Our own 4 s tests of this look, 2026-12-19. -->

# Test findings: Miko look (read with common-tests.md)

Route tested: kie.ai stills + one Seedance 2.0 clip, 16:9, 4 s, silent. Result: the owner said it "looks okay"; reviewer fidelity 5/10, the best of the four tests.
- Worked: round white head with backwards cap, full eyes with irises, sweat drops, an extreme close-up with a push-in as the hook, a painted stadium with a glowing in-world "21 DAYS" board, speed lines and a ground burst on the step.
- FAULT to prevent: in a low-angle shot the giant's head was cropped off the top for 3.5 s of 4, so he read as headless. Shot lists must say "the giant's head and face stay in frame" and use a medium-low angle, not a hard low angle at the knees.
- FAULT: the clip held one sunset grade and one number ("21 DAYS"). The reference escalates numbers (days, kg, G) and changes the light grade per story beat. Plan a number per shot and a light change per beat.
- Cost: $1.28 in total for the 4 s test (16:9).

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
