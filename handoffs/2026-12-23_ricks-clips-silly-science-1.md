# HANDOFF: Rick's Clips, "Silly Until Science, Part 1" (wet-sand sledge), web chat -> new web chat

Written 2026-12-23 (Cairo). Old web chat: the NoCodeHack-vs-Rick's-Clips comparison chat (started 2026-12-20).
Nothing in this chat's workspace is needed: every file lives in the GitHub repo below.

## FIRST STEP in the new chat (restore check)
1. `git clone https://github.com/cryptoB77/lemo-renders` (public). Fetch branch `ricks-cloud-c4fix`.
2. Confirm: branch head is `738849a` or later; `shorts/silly-science-1/PAUSED.md` and `RULES.md` exist; on main, `.github/workflows/ricks-shards.yml` exists; `story/silly-science-1/` holds `script.txt`, `voice_1.2x.mp3`, `words_en.json`.
3. Only then go on. Never say a file is lost: everything below is in the repo.

## Where things stand
- **Winner:** Rick's Clips (skill `ricks-clips`) beat the NoCodeHack animation engine on the same script and voice. The engine plateaued at about 6/10 after six review rounds; the owner called it "very mediocre" and it is parked. Its test workflows were deleted from the repo; its Mac leftovers were cleaned (~/Downloads/ae-test is in the Trash; no skill had been registered). ~/ricks-clips-old-backup was permanently deleted at the owner's request.
- **Borrowed from NoCodeHack into ricks-clips** (owner pick): the 8-beat story method (skill `story-eight-beats`, at W4), the stills-first review (before C9), and the split render on free GitHub runners (`ricks-shards.yml`). Sent as a propose_skills card on 2026-12-20. **Open:** confirm whether the owner saved that card.
- **Split render test (2026-12-20):** run 50646382563 on Rick's C6 DesertCast: 20 runners, 2030 frames, one identical check-frame hash, about 11 min, $0. Default full-render route from now on; the cloud session render is the fallback. Output branch: `ricks-film-out`.
- **Style and Spine Browser** (artifact 76a8de10-bdb8-4a0d-9dc2-39f8a0a96cd0): ricks-clips card updated (test winner, borrowed upgrades, cloud speed). The sample clip stays the reference until our own film is posted.

## The film (cloud Claude Code session)
- Session: claude.ai/code, repo cryptoB77/lemo-renders, branch `ricks-cloud-c4fix`, Opus 5.5 build, Fable 5.2 reviewers. Lockstep gates C1-C13.
- **Done:** C1-C6 closed with owner words; C7 built, round-1 fixes in, fault 7 built (5 stakes + 2 jars, commit 738849a), all checks PASS, approved C5/C6 stills byte-identical.
- **Now:** waiting on the owner's row-23 answer. Recommended and drafted: "C8 camera shows the speed. Keep the glide speed and the relaxed haulers", with a C8 check (stakes/jars at least 20 px wide while passing, at least 3 passing the lens; if not readable, show options before C9; never make the haulers jog). Then C7 reviewer round 2 (the LAST allowed), stills to the owner, STOP before C8.
- **If the cloud session is gone:** start a new one and paste the handoff block from `shorts/silly-science-1/PAUSED.md` / the last session message (commit 738849a). Setup commands are in PAUSED.md.
- **Paste-in already given to the session** (RULES O36-O38): stills-first review before C9; full renders via ricks-shards.yml; sound mixed after, never baked into the slices.

## Locked facts
- Script: `story/silly-science-1/script.txt`. Voice: ElevenLabs "Jacob L. - Documentary, Factual Narrator", voice_id wpgin8pkk1Gp5yjiIl9H, eleven_v4, 67.76 s at 1.2x, owner "1" (keep the take). File `voice_1.2x.mp3`, sha256 528774d99c106bb5b5f5b8c740de1e507e52c268a0ff9b469732d1849ce040be.
- Real fact behind the story: Phys. Rev. Lett. 112, 175502 (2014), "Sliding Friction on Wet and Dry Sand". Never say "the Egyptians did this" or "pyramid". Sources: https://physics.aps.org/articles/v7/s51 ; https://iop.uva.nl/content/news/2014/00/prl-egyptian-pyramids.html ; https://phys.org/news/2014-04-ancient-egyptians-pyramid-stones-sand.amp
- Budget: $0 spent on the film so far (cap $0 in the session; any spend needs a dollar price and the owner's yes).

## Owner's quoted words (for the lockstep record)
"W1 to W8 were done in the web chat on 2026-12-20"; W2 "yes"; W6 "yes"; D1 "1"; D2 "no on-screen text beyond the captions"; D3 keep "choose what right based on what you said"; albedos "Yes if measured"; MANIFEST "okay"; C5 "I approve the C5 set still stills/c5_set_1080x1920.png." and "I approve the key light colour change #ffd9a0 -> #fff6e4 (D4 #5)."; C6 "I approve the C6 cast and line-up." "accept L* 93-94 as is." "keep." "keep the props in the world, with a condition." "leave as is."; C7 "I approve production_sheet.md with four changes, plus the crowd (N-crowd), the rope change (N-rope), the new props and the new faces."; fault 7 "A: yes, stakes + jars."; Q2 "If the stakes and jars don't make the speed read in the stills, take '5 m inside sentence'."; Q3 "20 f on screen max"; Q4 "Approve all".

## Open items (owner)
1. Row-23 answer in the cloud session (see above).
2. Was the ricks-clips skill card (8 beats, stills-first review, split render) saved? If yes, the cloud session's skill copy on its branch still needs the same text (or rely on RULES O36-O38).
3. Channel for this Short: not decided (repurpose candidates Kelmeteen, Small Truths, Sakina). The story is English; Kelmeteen and Sakina are Egyptian Arabic channels. Post only if it fits the chosen channel's positioning.
4. Repo leftovers he may delete on GitHub by hand (the agent was not allowed): branches `stills-out` and `film-out` (old NoCodeHack outputs).
5. Mac: empty the Trash when ready (ae-test, 440 MB). uv (~105 MB) kept on purpose.
6. RunPod: $10 deposit at the start of the month; GPU test only on his go with a price.
7. At video 2: offer a Suno music sample plus side-by-side (owner decision 2026-12-19).
8. After the render: packaging (titles scored on vidIQ with the credit cost first, description with fiction label + Sources, no "AI voice", 9:16 cover, SRT, playlist, schedule at the middle hour of vidIQ's window). Nothing uploaded automatically.

## Standing rules that bite here
Lockstep, one stage per reply with a checklist table; independent reviewer before anything is shown; never send a video before the reviewer finishes; prices in dollars; Claude in Chrome only, new tab, close it after; timestamps over 60 s as m:ss; no on-screen text beyond captions; never name a channel "Rick's Clips"; public repo carries no keys.
