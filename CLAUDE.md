# Standing rules for every Claude Code chat on this repo (owner, 2026-12-26)

## Questions go through the web chat: "check" / "go"
- The owner does not answer questions in Claude Code. Whenever you need a yes, a decision or an approval (a gate, a
  choice, a skill or rule update, anything you would ask him), do not ask him to press or type yes here.
- Write it in the run's QUESTIONS.md (animal-pov/QUESTIONS.md for In the Eyes Of; otherwise the skill's folder):
  Cairo time, your message word for word, the exact question, options, your recommendation, the files to look at.
- Commit, push to main, and end your reply with exactly: "Question written to <path>. Write check in the web chat."
- When he types "go": pull main, read ANSWERS.md beside it, say in one line what you read, then continue.
- Never edit a skill under .claude/skills without an approved answer: skill updates are made by the web chat, so the
  account copy and this repo stay the same. Put the change you want in QUESTIONS.md.
- A permission popup from the app itself cannot go through a file: say plainly what it will do and that it is one.

## FILM LOCK: the first action of every film job here (owner, 2026-12-28)
Why: the Monk Mode pace test was drawn and rendered with no story gate, no look approval and no log. The locks live in the
private repo cryptoB77/automated-channels, and nothing in this repo said so.
- ONE EXCEPTION, HIS TO GIVE (owner, 2026-12-28): a film made only to test a style or a technique (for example for the Style and Spine Browser)
  may skip the steps he approves. Ask him ONCE with the list from `tools/step_guard.py ask LOG`, write his answer with `step_guard.py exception LOG
  "WHAT IS TESTED" "HIS WORDS"`, then take the ticket. Claude never skips alone and never decides alone that something is a test. A film for a
  channel follows every gate of its skill.
- Before the first drawing: attach cryptoB77/automated-channels, run `tools/lockstep.py preflight style-test LOG` (or the video's
  own job type), read the style skill and storytelling in this session, record them with `tools/step_guard.py loaded LOG SKILL`,
  and show the owner the open steps in the first reply.
- No drawing or render without a live ticket: `tools/step_guard.py ticket LOG test-clip` (or render). Every render script here starts with
  `import film_lock; film_lock.require('test-clip')` (playbooks/film-lock/film_lock.py). Never write a second script to get round it.
- The independent reviewer judges THREE things, never only mistakes: is the story worth watching, does the look match the reference,
  are there faults. It writes the sha256 of the exact file it watched. `film_lock.py seal`, then `film_lock.py send`: a file changed
  after its PASS goes back to the reviewer.
- Proof for the owner: every reply that hands over a picture, clip or film shows the TICKET line and the checklist table. No table = he rejects it.
- The film-lock add-on (private repo, plugins/film-lock) stops a render without a ticket and a video without a pass by itself, in web chats too
  (seen working 28 Dec 2026). It does not cover paid picture, voice or music calls: there the visible TICKET line is the proof.
- NICHE, THEN TOPIC, THEN STORY CARD (owner, 2026-12-28): channel, niche and sub-niche are settled before any story is searched; the storytelling skill is required before the beat sheet or script. True and invented stories are equal.
- He never types a key: he answers in plain words and the lock records them.
