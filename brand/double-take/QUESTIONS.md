# QUESTIONS: Double Take branding, step 2 (banner and profile picture)
Written: Friday 25 December 2026, 00:50 Cairo time

## The owner's latest messages, word for word
In this chat, newest first:
> go

From ANSWERS.md (typed in the web chat, quoted there):
> I'm okay with everything the way it is... I do approve them, approve the way it is.

> One with Tamu and one with the three together... in some kind of action that's happening... to emphasize a double take.

> I pick 1 and 2. However, for the action, a palm tree action can be one contender. I'd like another action that is maybe in like a city setting or something.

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
- `brand/double-take/step2/contact-sheet.png` (start here: both banners whole and as phones show them, both profile pictures large and tiny)
- `brand/double-take/step2/banner-1-desert.png` and `banner-2-city.png` (2560x1440)
- `brand/double-take/step2/profile-A-tamu.png` and `profile-B-trio.png` (800x800)
- `brand/double-take/step2/review.md` (the independent review)

## Question 1: which banner?
- **1. Desert.** Tamu pours the jug, a giant palm whips up and lifts Boss Haru by the back of his robe, Bek does the double take. It matches the first Short. In the phone strip the trunk is out of view, so the joke is weaker there.
- **2. City (recommended).** Bek whacks a hydrant, the water knocks Boss Haru off his feet, Tamu does the double take. Cause and effect is clear even in the phone strip.
- 3. Change something (say what).

## Question 2: which profile picture?
- **A. Tamu alone (recommended).** One big shocked face, clean even at 32 px.
- **B. All three with the splash.** Fun when large, busy when tiny.
- 3. Change something (say what).

## What the reviewer said
Round 1 was NOT READY (eight faults, two of them shapes that could look rude when small). All eight were fixed and round 2 said READY TO SHOW. Scores: Banner 1 7.5, Banner 2 8.5, Profile A 8.5, Profile B 7.5. The reviewer also picks Banner 2 and Profile A.

## Plain facts
- The characters are as approved: same costumes, hair and Haru's mouth. Only poses and where the eyes look are new.
- All text and all three shocked faces sit inside the centre strip of 1546x423. The desert palm's trunk and some of the water and legs are outside it, as background.
- The pale head beside the shocked one is the bored first look, a moment earlier.
- After round 2, three small touch-ups were made (Haru's legs in Banner 1, a scarf smear, the water edge in Profile B). The reviewer has not seen those.
- Not done: Bek's grin as a first look in Banner 2. There was no room beside Tamu's; Bek is shown already shocked.
- Everything is drawn by code: $0 spent. Nothing was published or uploaded, and `shorts/silly-science-1` was not touched.

## How to answer
Write `brand/double-take/ANSWERS.md` on this branch, then the owner types `go` in the Claude Code chat.
