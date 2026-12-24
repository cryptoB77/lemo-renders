"""silly-science-1 C12: timed .srt from words_en.json (the voice clock); cue starts follow caption_times.json (measured voice onsets, M1). One cue per phrase: break at . ! ? , or after 8 words."""
import json, sys
# fix round 2026-12-24 F4: optional 4th argument = speed (1.12): every time is divided by it; F2: no cue runs past the loop cut (story f2022)
SPEED = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
LOOP = 2022 / 30
W = json.load(open(sys.argv[1])); out = open(sys.argv[2], "w")
CT = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
if CT:
    for w, c in zip(W, CT): w["a"] = min(w["a"], c["f0"] / 30)
def ts(s): h, r = divmod(s, 3600); m, r = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(r):02d},{int(round((r - int(r)) * 1000)):03d}"
cues, cur = [], []
for w in W:
    cur.append(w)
    if w["w"].rstrip('"').endswith((".", "!", "?", ",")) or len(cur) >= 8: cues.append(cur); cur = []
if cur: cues.append(cur)
for i, c in enumerate(cues, 1):
    a, b = c[0]["a"], c[-1]["b"]
    if i < len(cues): b = min(b + 0.25, cues[i][0]["a"])
    b = min(b, LOOP); a, b = a / SPEED, b / SPEED
    out.write(f"{i}\n{ts(a)} --> {ts(b)}\n{' '.join(x['w'] for x in c)}\n\n")
print(len(cues), "cues")
