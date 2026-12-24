# QUESTIONS: Double Take branding, step 1b (Tamu test, Rick's Clips look)
Written: Thursday 24 December 2026, 23:38 Cairo time

## The owner's latest messages, word for word
In this chat, newest first:
> go

From ANSWERS.md (typed in the web chat, quoted there):
> The character sheet is out, however, it no longer looks like Reclipse anymore.

> They look so cool. However, they totally lost Rick Clip's look. And what we needed was more sophisticated design for the characters, yet still maintaining the Rick Clip's look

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
1. brand/double-take/step1b/tamu-test.png (row A = rich, row B = richer; each row: old, new, bored first look, double take)
2. brand/double-take/refs/old_cast.png (the old cast, to compare the style)
3. brand/double-take/step1b/review.md (the independent review)

## Question: how rich should Tamu be?
- A. Rich: knotted headwrap, V-neck with gold trim, wave hem, sash with a tied knot, patch, painted jug (6 details).
  For: cleanest shape, reads fastest when small. Against: closer to the simple old cast.
- B. Richer: bigger wrap with side tails, V-neck, stitched strap, buttoned pouch, diamond hem, sash, bracelets, fancier jug (9 details). **(recommended)**
  For: closest to the richness the owner liked, and the side tails give the profile picture a shape of its own. Against: a little busy at the right hip.
- C. Change something: say what.
The reviewer would pick A (8.5 against 8). I recommend B because the owner asked for the richness to stay.
The chosen strength is then used for Boss Haru and Bek too.

## What the reviewer said
First question, "Side by side with old_cast.png, is this the same drawing style?": A yes, B yes, in both rounds.
Round 1 found three must-fixes, all fixed. The worst: in the jump, the sash made a rude-looking shape. Round 2: READY TO SHOW, no must-fix left.

## Plain facts
- Built with the video engine's own card character, copied to brand/double-take/engine. "Old" is drawn from the first Short's own Tamu data. This copy still has to be put into the next Short's folder.
- The engine could not do these, so my copy was extended: the headwrap, sash ribbons, bracelets, jug, V-neck, strap, pouch, patch, hem patterns, bigger eyes and brows, white in the open eyes, a jaw-drop mouth, sweat and water drops.
- Hands: ANSWERS.md says both "dark ball hands" and "tinted to match". They are ball hands in a deep brown from the skin's family.
- Resting eyes are now black half-moons, as ANSWERS.md asks. The old Tamu had round eyes at rest, so the new one looks a little more smug.
- Tamu stays 3.2 to 3.4 heads tall, the same as the old one (the brief says about 3.3 to 3.6).
- Not started, as told: Boss Haru, Bek, mouth row, banner, profile picture.
- Spent $0. Nothing published. shorts/silly-science-1 was not changed.

## How to answer
Write brand/double-take/ANSWERS.md on this branch, then the owner types go in the Claude Code chat.
