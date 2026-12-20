import sys, numpy as np
from PIL import Image
def lab(a):
    a=a.astype(np.float64)/255; a=np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz=a@M.T/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
d=sys.argv[1]; t=sys.argv[2]
A=lab(np.array(Image.open(f"{d}/{t}_none.png").convert("RGB"))); B=lab(np.array(Image.open(f"{d}/{t}_keyoff.png").convert("RGB")))
K=np.array(Image.open(f"{d}/{t}_mask.png").convert("RGB")).astype(int)
H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; centre=(xx>0.08*W)&(xx<0.92*W)
sand=(K[...,0]>200)&(K[...,1]<60)&(K[...,2]<60)&centre&(yy>0.40*H)
stat=(K[...,1]>200)&(K[...,0]<60)&(K[...,2]<60)&centre
dL=A[...,0]-B[...,0]
out=[]
for name,m in (("sand+road (lower 60 %)",sand),("statue",stat)):
    lit=m&(dL>18); sh=m&(np.abs(dL)<3)&(A[...,0]>8)
    def med(x,k): return float(np.median(A[x][:,k])) if x.sum() else float('nan')
    ml=[med(lit,k) for k in range(3)]; ms=[med(sh,k) for k in range(3)]
    pair=float(np.median(A[lit][:,2]-B[lit][:,2])) if lit.sum() else float('nan')
    sep=ml[2]-ms[2]; ok=2<=sep<=12 and ms[1]>=3
    out.append(f"{name:24s} lit n={lit.sum():6d} L*{ml[0]:5.1f} a*{ml[1]:+5.1f} b*{ml[2]:+5.1f} | shadow n={sh.sum():6d} L*{ms[0]:5.1f} a*{ms[1]:+5.1f} b*{ms[2]:+5.1f} | lit-shadow b* {sep:+5.1f} (band +2..+12)  paired {pair:+5.1f}  shadow a* {ms[1]:+.1f} (need >= +3)  -> {'PASS' if ok else 'FAIL'}")
# spec section 6 targets on the whole lit frame
L=A[...,0]; C=np.hypot(A[...,1],A[...,2]); h=(np.degrees(np.arctan2(A[...,2],A[...,1]))%360)
ch=C>8   # chroma gate: near-grey pixels (C* <= 8) have no real hue
def shares(r):
    n=r.sum(); ob=(r&(h>=20)&(h<100)).sum()/n; gr=(r&(h>=100)&(h<180)).sum()/n; bv=(r&(h>=180)&(h<330)).sum()/n; return ob,gr,bv   # 4 families partition the hue circle (as hue_540.json); pink-red = the rest
full=np.ones_like(L,bool); low=yy>=0.40*H
ob,gr,bv=shares(full); lob,lgr,lbv=shares(low)
out.append(f"frame: L50 {np.percentile(L,50):.1f} (51-76)  L90-L50 {np.percentile(L,90)-np.percentile(L,50):.1f} (>=20)  C90 {np.percentile(C,90):.1f} (25-41)  orange-brown {ob*100:.1f}% (<=70)  green {gr*100:.1f}%  blue-violet {bv*100:.1f}% (>=18)  L*<5 {(L<5).mean()*100:.2f}% (<=3)")
out.append(f"lower 60 %: orange-brown {lob*100:.1f}% (C6 target <=80)  green {lgr*100:.1f}% (C6 target >=8)  blue-violet {lbv*100:.1f}%  [hue only, as hue_540.json]")
g=low&ch; n=g.sum()
out.append(f"lower 60 %, chroma-gated (C*>8): orange-brown {(g&(h>=20)&(h<100)).sum()/n*100:.1f}%  green {(g&(h>=100)&(h<180)).sum()/n*100:.1f}%  blue-violet {(g&(h>=180)&(h<330)).sum()/n*100:.1f}%")
print("\n".join(out))
