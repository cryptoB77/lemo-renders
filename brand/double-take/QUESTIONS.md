# QUESTIONS: Double Take branding, step 2c (final logo and the two splashes)
Written: Friday 25 December 2026, 01:18 Cairo time

## The owner's latest messages, word for word
In this chat, newest first:
> go

From ANSWERS.md (typed in the web chat, quoted there):
> I want the L3 logo, but with the L1 background. As for the banner, yes, it's okay, but the buildings are too soft. So I'd like them a bit more clearer or in focus... just a little bit more clear. I'm fine with the water the way it looks like. However, I'd like to see the option you're suggesting to compare.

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
- `brand/double-take/step2c/contact-sheet.png` (start here: both banners whole, as computers and phones crop them, and the logo large and tiny)
- `brand/double-take/step2c/banner-W1-round.png` and `banner-W2-pointed.png` (2560x1440)
- `brand/double-take/step2c/logo-final.png` (800x800)
- `brand/double-take/step2c/review.md` (the independent review)

## Question 1: which splash?
- **W2. Pointed splash (recommended).** The water looks like it hits him, so the joke is clearer. Biggest risk: at very small size the fan sits a little like wings.
- **W1. Round splash.** The one the owner already said is fine. Calmer, but it can look like a cloud he sits on.

## Question 2: is the logo final?
- **Yes (recommended).** The L3 face on the L1 sun rays, nothing cut.
- Or change something (say what).

## What the reviewer said
Logo 8.5, W1 8.5, W2 8.5. The first W2 was NOT READY: one spike sat at hip height and could look rude when small. It was redrawn and passed. The reviewer picks W2, narrowly.

## Plain facts
- The buildings are clearer than in the soft version: window panes and roof lines can be read. They are still pale, with no dark outlines.
- The two banners differ only in the splash and its drops. On phones only a small part of the splash shows, so the two look nearly the same there.
- At 32 px the logo's head and headwrap are clear, but the raised brow is lost.
- Drawn by code: $0 spent. Nothing was published or uploaded, and `shorts/silly-science-1` was not touched.

## How to answer
Write `brand/double-take/ANSWERS.md` on this branch, then the owner types `go` in the Claude Code chat.
