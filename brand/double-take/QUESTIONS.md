# QUESTIONS: Double Take branding, step 2b (city banner redo and logo options)
Written: Friday 25 December 2026, 01:09 Cairo time

## The owner's latest messages, word for word
In this chat, newest first:
> go

From ANSWERS.md (typed in the web chat, quoted there):
> I'd like to see one with a grin instead of a shock, since it's going to be the logo. So I don't want it to be very startling. Still, I like the one we have, but I'd like to see an option with a grin. And to get a treatment for a logo not to look cut off from a scene... not having elements that are cut... Even if you want to keep the colors of the background, the turquoise colors, they're cool... Just seeing a couple more options would be cool, but I'm fine with this in a way.

> the logo is approved. I agree. For the banner, I like the city idea better. However, what I like about the other one is that it is less cluttered, and I like the rays coming out of double take, like the sun. So the layout was cooler... I'd like the buildings to be less pronounced, out of focus kind of feeling, maybe a little bit less colorful, so that we can focus on the main characters... more of a depth of field feeling.

The first message of this chat:
> HANDOFF silly-science-1 (packaged) -> Double Take channel branding. This is a new chat: everything you need is here and in the repo.
> Use the ricks-clips skill. Job: the channel's branding with its own characters (not a video).
>
> Repo: cryptoB77/lemo-renders (PUBLIC: never keys). Start a new claude/ branch from origin/ricks-cloud-c4fix (commit e9c2d937f6be), then run: git checkout origin/main -- .claude/skills/ricks-clips (the updated skill, main c9485aaeeb). Read its SKILL.md and references/benchmark.md first.
> Model: Opus 5.5. Switch with /model to Fable 5.2 only for the independent reviews.
> Budget: $0. No paid tool, no voice, no video render. Folder for all work: brand/double-take/.
>
> Background: the channel Small Truths is now named Double Take. Its first Short, "Why He Poured Water on the Desert" (shorts/silly-science-1, series "Silly Until Science"), is finished and packaged: do not change or re-render anything in that folder. I found the character design much weaker than the benchmark, so the branding must show clearly upgraded characters.
>
> First: cloud preflight (skill install.sh, then selftest quick = VERDICT: OK; export NODE_USE_ENV_PROXY=1 before Node downloads). If a host is refused, name it and stop.
>
> STEP 1: character upgrade. Redesign Tamu, Haru and Bek from shorts/silly-science-1 to the character rules in references/benchmark.md: each with a costume of at least 4 visible details, a clearly different silhouette, no white lower body, bigger eyes and brows, a mouth set of at least 8 shapes, and a reaction kit (colour flush, sweat, steam, sparkle, prop or glasses swap). Keep them recognisably the same three people. Original designs only, never copy another channel's character.
> Deliver one still sheet: old design beside new design for each, plus each new one doing a double take (first a bored glance, then a wide-eyed shocked look).
> Have a separate reviewer check the sheet against the rules. Then STOP.
>
> STEP 2 (only after my go): the branding, built from the approved characters.
> - Banner 2560x1440: the characters doing a double take, big and expressive, in a scene with depth. All text and faces inside the centre 1546x423. Text: "DOUBLE TAKE", "Look again. It makes sense.", "Science and human behaviour, in cartoons". Fonts: Dela Gothic One and Lilita One (npm @fontsource).
> - Profile picture 800x800: one character's shocked double-take face, readable at 32 px inside a circle.
> - Two versions of each, clearly different from each other. Independent review before showing me.
>
> Questions and reports go through the file loop, no question cards: write brand/double-take/QUESTIONS.md (date and time Cairo, your latest messages word for word, the question with options and your recommendation, the file paths to look at), commit and push it with the pictures, give me the branch and commit, and tell me to type check in the web chat. When I type go, read brand/double-take/ANSWERS.md from that branch first and say in one line what you read.
> I don't code: plain words. Never publish or upload anything.

## Look at these pictures
- `brand/double-take/step2b/contact-sheet.png` (start here: both banners whole, as computers and phones crop them, and the four logos large and tiny)
- `brand/double-take/step2b/banner-city-soft.png` and `banner-city-softer.png` (2560x1440)
- `brand/double-take/step2b/logo/L0-shock.png`, `L1-friendly-grin.png`, `L2-flat-ring.png`, `L3-look-again.png` (800x800)
- `brand/double-take/step2b/review.md` (the independent review)

## Question 1: which background blur?
- **Soft.** Buildings and their windows can still be made out.
- **Softer (recommended).** The street is only a hint, so the eye goes to the characters. On phones the two look almost the same.
- Or change something (say what).

## Question 2: which logo?
- **L1. Friendly grin on the sun rays (recommended).** Warm, and it matches the banner's rays.
- **L2. Grin on flat turquoise with a ring.** The calmest one.
- **L3. Look again: grin with one brow up.** Fits the channel's idea best, but the raised brow is lost when tiny.
- **L0. The shock face, nothing cut.** The clearest when tiny, and the most startling.
- Or change something (say what).

## What the reviewer said
Round 1 was NOT READY (two small faults). Round 2 said READY TO SHOW. Scores: soft 8, softer 8.5, L1 8, L2 7.5, L0 7.5, L3 7. The reviewer picks softer and L1.

## Plain facts
- With the title in the middle, Bek stands too far from the hydrant to hit it. So he throws his mallet at it, and a dashed line shows its path.
- The water jet hits Haru from the side and the splash is behind him. No water passes between his legs.
- On phones only a small part of the splash shows; the throw, hydrant, jet and all three shocked faces do show.
- At 32 px all three grins are softer to read than the shock face.
- The lamp posts and bushes are gone. Tamu's side tail is hidden behind Bek's hair in the banner.
- The characters are as approved; only poses and expressions are new.
- Drawn by code: $0 spent. Nothing was published or uploaded, and `shorts/silly-science-1` was not touched.

## How to answer
Write `brand/double-take/ANSWERS.md` on this branch, then the owner types `go` in the Claude Code chat.
