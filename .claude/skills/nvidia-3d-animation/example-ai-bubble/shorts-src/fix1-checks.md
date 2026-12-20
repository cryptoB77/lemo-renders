# Fix round 1 check sheet: shorts-ai-bubble a/b/c (2026-12-14)
Finals: 99-exports/shorts/short{A,B,C}.mp4. Lengths A 44.63 s, B 46.80 s, C 44.47 s (audio = picture on all three).
## Opening rules O1-O10 (frames 0, 0.5, 1, 1.5, 2 s and the whole file at 2 fps, full size, looked at)
O1 pass (payoff at frame 0: A +$952B boardroom, B bill -$2.0T, C calendar + $ counter) | O2 pass (motion by 0.5 s) | O3 pass (voice at frame 0 = hook line)
O4 pass (push-in from frame 0) | O5 pass (hook bar, 6 words or fewer; A/B also carry the hero number, disclosed in round 0) | O6 pass on changed scenes (8-80 %, x 940) |
O7 pass (NVIDIA / THE ELECTION / BIG TECH) | O8 pass | O9 pass (payoff on screen before the end) | O10 pass (0.3 s crossfade of the end card into frame 0)
## Fix items
1 A close re-voiced + "WHAT HIT THE STOCK?" (size 64 after an edge check); SEC note on screen 34.73 s to the card. Facts: research.md Nov 8 / Nov 12 / Nov 20, ~12 %.
2 C calendar: one page at a time (hard cut + 5 % punch), brick drops below the PLANNED / DAY label; frames 0-3 s at 10 points looked at.
3 "Not financial advice" removed (4 notes); no new empty band on the changed scenes.
4 EndCard A 38.97 / B 42.60 / C 40.10 s to the end (5.67 / 4.20 / 4.37 s), plain text, no button shapes or arrows.
4b Pointers spoken and in the .srt (A cues 24-25, B 24-25, C 23-24).
## Audio
voice_cut_check: A, B, C clean (pieces [0, splice] and [splice, end]; C new piece starts on a -73 dB breath, 58 dB under speech).
Mix: -14.2 / -14.1 / -14.2 LUFS, peak -1.2 / -1.2 / -1.4 dBFS; fade: last 2 s fall from about -15..-21 dB to -47..-50 dB in the last 0.1 s.
Forced alignment of the FINAL audio: 109 / 114 / 109 words, median drift 10 ms vs the plan; a few words off by up to 0.8 s where music and SFX confuse the aligner (on the clean voice they match).
Independent transcript (pocketsphinx free decoding, no script given): clean voice WER A 17 %, B 10 %, C 12 %; final mix 41-53 % (music); the new lines decode as "and one report about the s c c said the stock down about twelve percent in that day the full story is an ai bubble explained what really happened in november".
Beat sync (listen hits --band low on the exact music bed): hook cut A 14 ms, B 10 ms, C 12 ms (unchanged); A's SEC stamp 13 ms; end cards A 101, B 84, C 376 ms (kept on the first word of the pointer: voice is the clock).
rulecheck short: PASS 0 fail 0 warn on all three. final_file_check --shape short: 0 FAIL 0 WARN on all three. join_scan: CLEAN on all three.
