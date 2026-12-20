# C6 colour targets (reviewer condition from C4 round 2 + set_spec section 6). Usage: python3 -I c6_colour.py frame1.png [frame2.png ...]
# lower 60 % of the frame: orange-brown <= 80 %, green >= 8 %  (hue families as hue_540.json: orange-brown 20-100, green 100-180,
# blue-violet 180-330 deg of CIELAB hue). PASS is scored on the HUE-ONLY split, the metric of record (the C4 round-2 reviewer's
# table and hue_540.json used it). The chroma-gated split (C* > 8, near-grey pixels dropped) is printed as a stricter second view.
import sys, numpy as np
from PIL import Image
def lab(a):
    a=a.astype(np.float64)/255; a=np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz=a@M.T/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
allok=True; rows=[]
for p in sys.argv[1:]:
    A=lab(np.array(Image.open(p).convert("RGB"))); H,W=A.shape[:2]; yy=np.mgrid[0:H,0:W][0]
    L=A[...,0]; C=np.hypot(A[...,1],A[...,2]); h=np.degrees(np.arctan2(A[...,2],A[...,1]))%360
    low=yy>=0.40*H
    def fam(m): n=m.sum(); return [(m&(h>=a)&(h<b)).sum()/n*100 for a,b in ((20,100),(100,180),(180,330))]
    ob,gr,bv=fam(low); gob,ggr,gbv=fam(low&(C>8)); fob,fgr,fbv=fam(np.ones_like(low))
    ok=ob<=80 and gr>=8; allok&=ok
    rows.append(f"{p.split('/')[-1]:28s} lower60 hue-only OB {ob:5.1f}% G {gr:5.1f}% BV {bv:5.1f}% | (C*>8 view: OB {gob:5.1f}% G {ggr:5.1f}%) | full OB {fob:5.1f}% BV {fbv:5.1f}% (>=18) L50 {np.percentile(L,50):4.1f} C90 {np.percentile(C,90):4.1f} -> {'PASS' if ok else 'FAIL'}")
print("\n".join(rows)); print("C6 COLOUR (every frame given):", "PASS" if allok else "FAIL")
