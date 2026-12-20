import json, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
for k in 'abc':
    W = json.load(open(f'{D}/{k}/words.json')); toks = open(f'{D}/{k}/script.txt').read().split()
    assert len(W) == len(toks), (k, len(W), len(toks))
    cues, cur = [], []
    for w, tok in zip(W, toks):
        cur.append((w, tok)); txt = ' '.join(t for _, t in cur)
        if tok[-1] in '.?!,' and len(cur) >= 3 or len(txt) > 30 or tok[-1] in '.?!':
            cues.append(cur); cur = []
    if cur: cues.append(cur)
    out = []
    for i, c in enumerate(cues):
        a = c[0][0]['start']; b = c[-1][0]['end']
        if i + 1 < len(cues): b = min(b + 0.15, cues[i + 1][0][0]['start'])
        out.append(f"{i+1}\n{ts(a)} --> {ts(b)}\n{' '.join(t for _, t in c)}\n")
    open(f'{D}/{k}/short.srt', 'w').write('\n'.join(out)); print(k, len(cues), 'cues, words', len(toks))
