import cv2, numpy as np, json, sys
n = int(sys.argv[1]); J = json.load(open(f'm{n}.json'))['joins']
c = cv2.VideoCapture(f'v{n}.mp4'); fr = []
while True:
    ok, f = c.read()
    if not ok: break
    fr.append(cv2.resize(f, (128, 72)))
    if len(fr) > 24*75: break
rows = []
for t, k, L in [j for j in J if j[0] < 72][:30]:
    i = int(round(t*24)); h = 6
    row = np.hstack([fr[min(len(fr)-1, max(0, i+o))] for o in range(-8, 9, 2)]).copy()
    cv2.putText(row, f'{t:.1f} {k} {L}', (2, 10), 0, .35, (0,0,0), 3); cv2.putText(row, f'{t:.1f} {k} {L}', (2, 10), 0, .35, (0,255,255), 1)
    rows.append(cv2.copyMakeBorder(row, 2, 2, 0, 0, 0, value=(0,0,255)))
cv2.imwrite(f'j{n}.jpg', np.vstack(rows))
