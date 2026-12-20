# OWNER-ACCEPTED DEVIATION - C3 voice bands (silly-science-1)

Recorded 2026-12-20, Claude Code, gate C3.

## The deviation
`rulecheck.py voice` on voice_en.wav reports exactly one FAIL:

    PASS voice length 67.7 s (55-70)
    FAIL words per second 3.12 (3.4-4.0), 211 words
    PASS voice loudness -70.0 LUFS (voice_prep targets -18)
    RESULT: FAIL (1 FAIL, 0 WARN)

211 words over 67.67 s = 3.12 words/s, under the 3.4-4.0 band. The owner's own target
of 55-65 s is also exceeded, though rulecheck's wider 55-70 s band passes.

## The owner's words (web chat, 2026-12-20)
He said "1" (keep the take as is).

Quoted from the handoff: "the voice is 67.76 s for 211 words, about 3.1 words per second.
That is under the 3.4-4.0 band and over the 55-65 s target. I knew this when I approved it
and said "1" (keep the take as is) in the web chat on 2026-12-20. If rulecheck.py voice
reports FAIL or WARN on those two bands only, record it as an owner-accepted deviation with
those words in quotes. Do not regenerate the voice and do not speed it up."

## What was NOT done, per his rules O1/O2
- No new take was generated (voice downloaded, sha256 528774d9...040be verified, $0 spent).
- No atempo was applied again: voice_prep ran with --speed 1.0, reported tempo 1.000.
- Pause trimming was disabled (--cut 999, 0 pauses cut) so the approved 67.76 s timing
  survives the prep. The default prep had cut 29 pauses and shortened the voice to 59.75 s,
  which would have changed the audio the other engine in the comparison also uses (rule O2).
- The source mp3 is untouched and still byte-identical.

## Scope
This deviation covers the words-per-second band ONLY. Every other check stands unchanged.
The pause-trimmed variant is kept at voice_en_pausetrimmed.wav for comparison.
