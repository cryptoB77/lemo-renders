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
