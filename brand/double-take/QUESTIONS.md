# QUESTIONS: Double Take branding, step 1 (character upgrade)
Written: Thursday 24 December 2026, 23:05 Cairo time

## The owner's latest messages, word for word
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
1. brand/double-take/step1/double-take-cast-upgrade-sheet.png (the whole sheet)
2. brand/double-take/step1/skin-options-A-B.png (needed for question 2)
3. Bigger views: brand/double-take/step1/row-tamu.png, row-haru.png, row-bek.png
4. brand/double-take/step1/silhouette-test.png (the three as black shapes)
5. Reviews: brand/double-take/step1/review-round1.md and review-round2.md

## Question 1: are the new characters approved?
- A. Approve all three. **(recommended)**
- B. Approve with changes: name the character and what to change.
- C. Redesign one or more: say which and why.

## Question 2: which skin?
- A. The same cream skin as the first Short.
  For: matches the finished Short. Against: the faces are pale and the hands look like white gloves.
- B. Three warm skin tones, a different one for each. **(recommended, the reviewer also picked B)**
  For: eyes and teeth stand out more, clearer in a tiny profile picture, fits a desert story. Against: the skin will not match the first Short.
- Everything else is identical in A and B. The big sheet shows A.

## What the reviewer found
Independent reviewer (Fable 5.2), 2 rounds. Every benchmark character rule passes for all three. Final scores: Tamu 9, Boss Haru 8.5, Bek 8. Verdict: ready to show, no must-fix left.
Round 1 found four must-fixes, all fixed: two hands that read as a rude finger gesture, Tamu's jug tangled in the headwrap, Tamu's brows lost in the hair.
After round 2 only two small things changed and were not reviewed again: Tamu's sweat drops moved, and Haru's option B skin went one step lighter.
Small leftovers, not blocking: four of Haru's quiet mouths are thin; tiny shading slivers beside Tamu's cuffs in the glance pose.

## Plain facts
- Biggest risk: the new cast looks different from the first Short, so a viewer coming from that Short sees older versions. The next Short should use the new cast.
- These are still drawings made by code. They are not yet connected to the video engine: that is work for the next Short, not done here.
- Tamu is the best face for the profile picture (reviewer's 32 px test).
- Preflight: every needed host opened. remotion.media was refused; the skill's own notes say that is expected and never needed.
- Self-test said LIMITED, not OK, for one reason: the skill's checksum list (MANIFEST.json) holds the fingerprint of an empty file for install.sh. The script itself is unchanged from the earlier version. With that one line corrected in a scratch copy, the result is VERDICT: OK. The skill in the repo was not edited; the web chat should fix that line.
- Model: this session is set to Opus 5.6, not Opus 5.5. The reviewer ran on Fable 5.2.
- Spent: $0. Nothing published. shorts/silly-science-1 was not changed.

## How to answer
Write brand/double-take/ANSWERS.md on this branch, then the owner types go in the Claude Code chat.
