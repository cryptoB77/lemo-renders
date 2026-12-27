import sys,re
print('Measured with work/tools/measure.py, every view. Day: L50 51-76, contrast (L90-L50) >= 20, no colour family > 80 %, L<5 <= 3 %. Night interior: L50 8-22. A miss is marked.')
for l in sys.stdin:
    n=l.split(':')[0]; v=dict(re.findall(r'(L50|L90-L50|L<5|orange-brown|green|blue-violet|pink-red) ([\d.]+)',l)); m=[]
    a=float(v['L50']); night=n.startswith('store')
    if night and not 8<=a<=22: m.append('L50')
    if not night and not 51<=a<=76: m.append('L50')
    if float(v['L90-L50'])<20: m.append('contrast')
    if float(v['L<5'])>3: m.append('black')
    m+=[k for k in ('orange-brown','green','blue-violet','pink-red') if float(v[k])>80]
    print(l.strip(),'| MISS: '+', '.join(m) if m else '| ok')
