# C6: CB1 re-measured on CAST frames (reviewer round-2 SHOULD): lit-minus-shadow b* per surface, and the share of shade pixels
# reported as: share of shadow pixels with (lit median b* - pixel b*) > 12.
import sys, numpy as np
from PIL import Image
def lab(a):
    a=a.astype(np.float64)/255; a=np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz=a@M.T/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
d,t=sys.argv[1],sys.argv[2]
A=lab(np.array(Image.open(f"{d}/{t}_none.png").convert("RGB"))); B=lab(np.array(Image.open(f"{d}/{t}_keyoff.png").convert("RGB")))
K=np.array(Image.open(f"{d}/{t}_mask.png").convert("RGB")).astype(int)
H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; centre=(xx>0.08*W)&(xx<0.92*W)
sand=(K[...,0]>200)&(K[...,1]<60)&(K[...,2]<60)&centre&(yy>0.40*H); stat=(K[...,1]>200)&(K[...,0]<60)&(K[...,2]<60)&centre
dL=A[...,0]-B[...,0]
for name,m in (("sand+road (lower 60 %)",sand),("statue",stat)):
    lit=m&(dL>18); sh=m&(np.abs(dL)<3)&(A[...,0]>8)
    if not lit.sum() or not sh.sum(): print(f"{t} {name}: not enough lit/shadow pixels (lit {lit.sum()}, shadow {sh.sum()})"); continue
    lb=np.median(A[lit][:,2]); sb=A[sh][:,2]; sep=lb-np.median(sb); over=((lb-sb)>12).mean()*100; sa=np.median(A[sh][:,1])
    print(f"{t} {name:24s} lit b* {lb:+5.1f}  shadow b* {np.median(sb):+5.1f}  lit-shadow {sep:+5.1f} (band +2..+12) shadow a* {sa:+.1f} (>= +3)  shade px over +12: {over:4.1f} %  -> {'PASS' if 2<=sep<=12 and sa>=3 else 'FAIL'}")
