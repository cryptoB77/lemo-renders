# how long written lines stay: bright near-white thin text in the caption bands
import cv2,numpy as np
for n in range(1,5):
    c=cv2.VideoCapture(f'v{n}.mp4');s=[]
    while True:
        ok,f=c.read()
        if not ok:break
        r=[]
        for a,b in ((46,100),(268,322)):
            z=f[a:b,170:470]; w=(z.min(2)>215).astype(np.uint8); k,_,st,_=cv2.connectedComponentsWithStats(w); r.append(int(((st[1:,4]>4)&(st[1:,4]<90)&(st[1:,3]<16)).sum()))
        s.append(max(r))
    s=np.array(s); on=s>=9; ev=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j+1<len(on) and on[j+1:j+7].any(): j+=1
            if j-i>=20: ev.append((round(i/30,1),round((j-i)/30,1),int(np.median(s[i:j+1]))))
            i=j+1
        else:i+=1
    print(n,'caption lines',len(ev),'hold median',np.median([e[1] for e in ev]),'share of film',round(sum(e[1] for e in ev)/(len(s)/30),2),ev[:12])
