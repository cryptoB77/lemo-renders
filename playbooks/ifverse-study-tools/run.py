import json, numpy as np
from cam import read, measure, measure2
ALL = []
for n in range(1, 5):
    fr, fps = read(f'v{n}.mp4'); J = json.load(open(f'm{n}.json'))['joins']
    edges = [0] + [int(round(t*fps)) for t, k, L in J if k in ('cut', 'flash-cut', 'dissolve', 'fade-black')] + [len(fr)]
    for a, b in zip(edges, edges[1:]):
        dur = (b-a)/fps; k = dict(v=n, t=a/fps, dur=dur, state='too short')
        a2, b2 = a+3, b-4
        if b2 - a2 >= 16:
            m = measure(fr, a2, b2); how = 'points'
            if not (m and m['good']): m = measure2(fr, a2, b2); how = 'dense'
            if m and m['good']:
                sec = (b2-a2)/fps; zr = (m['s']**(1/sec)-1)*100; pan = float(np.hypot(m['tx'], m['ty']))/sec*100
                k.update(state='measured', how=how, zr=zr, pan=pan, total=(m['s']-1)*100)
                # split in halves: does it ease, or snap?
                mid = (a2+b2)//2; fn = measure if how == 'points' else measure2; h1, h2 = fn(fr, a2, mid), fn(fr, mid, b2)
                if h1 and h2 and h1['good'] and h2['good']: k['h'] = [(h1['s']**(1/((mid-a2)/fps))-1)*100, (h2['s']**(1/((b2-mid)/fps))-1)*100]
            else: k['state'] = 'not measurable'
        ALL.append(k)
json.dump(ALL, open('camera.json', 'w'))
M = [k for k in ALL if k['state'] == 'measured']
import collections
print('by method', dict(collections.Counter(k['how'] for k in M)))
print(dict(collections.Counter(k.get('how') for k in M))) if False else None
print('shots', len(ALL), dict(collections.Counter(k['state'] for k in ALL)), f"time covered {sum(k['dur'] for k in M)/sum(k['dur'] for k in ALL):.0%}")
def kind(k): return 'locked' if abs(k['zr']) < .25 and k['pan'] < .25 else 'push in' if k['zr'] >= .25 else 'pull out' if k['zr'] <= -.25 else 'pan only'
for name in ('locked', 'push in', 'pull out', 'pan only'):
    g = [k for k in M if kind(k) == name]
    if not g: continue
    z = np.abs([k['zr'] for k in g]); p = [k['pan'] for k in g]
    print(f"{name:9} {len(g):3} ({len(g)/len(M):.0%})  zoom %/s median {np.median(z):.2f} (middle half {np.percentile(z,25):.2f}-{np.percentile(z,75):.2f}, 90th {np.percentile(z,90):.2f})  total zoom median {np.median([abs(k['total']) for k in g]):.1f}%  pan %w/s median {np.median(p):.2f}")
H = [k for k in M if 'h' in k and abs(k['zr']) >= .25]
r = [abs(k['h'][1]) / max(abs(k['h'][0]), .05) for k in H]
print('moving shots with both halves', len(H), 'second half / first half speed: median', round(float(np.median(r)), 2), '| slows down (<0.6):', f"{np.mean([x<.6 for x in r]):.0%}", '| speeds up (>1.6):', f"{np.mean([x>1.6 for x in r]):.0%}")
