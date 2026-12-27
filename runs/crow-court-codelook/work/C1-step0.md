# C1 Step 0, 27 Dec 2026
- INPUTS: sha256sum -c SHA256SUMS: every file OK.
- install.sh: INSTALL OK. selftest quick: VERDICT OK (logs/selftest.txt).
- Cloud preflight (logs/preflight-report.txt): hosts, ffmpeg, WebGL, install all pass. One line failed, as expected: the 10-frame cost render, refused by the render lock. Verdict LIMITED for that reason only.
- 10 stills instead (logs/ten-stills.txt): 122.5 s, about 12.2 s each at 540x960. Nearly all of that is browser start-up, so it is NOT a frame time. The real film time is measured at C9.
