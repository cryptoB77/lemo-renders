# C6 colour targets (reviewer condition from C4 round 2 + set_spec section 6). Usage: python3 -I c6_colour.py frame1.png [frame2.png ...]
# lower 60 % of the frame: orange-brown <= 80 %, green >= 8 %.
# METRIC OF RECORD (C6 round 1 reviewer, must-fix 2): references/look_and_light.md section 1 -- of the pixels WITH COLOUR (C* > 12),
# the share in four hue families of the CIELAB hue: orange-brown 30-110, green 110-200, blue-violet 200-320, pink-red 320-30 deg.
# The old hue-only split (all pixels, 20-100 / 100-180 / 180-330) is printed as information only.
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
    def fam(m,bands): n=m.sum(); return [(m&(h>=a)&(h<b)).sum()/n*100 for a,b in bands]
    G=((30,110),(110,200),(200,320)); ob,gr,bv=fam(low&(C>12),G); pr=100-ob-gr-bv
    hob,hgr,hbv=fam(low,((20,100),(100,180),(180,330))); fob,fgr,fbv=fam(C>12,G)
    ok=ob<=80 and gr>=8; allok&=ok
    rows.append(f"{p.split('/')[-1]:28s} lower60 (C*>12) OB {ob:5.1f}% G {gr:5.1f}% BV {bv:5.1f}% PR {pr:4.1f}% coloured {(low&(C>12)).sum()/low.sum()*100:4.1f}% | info hue-only OB {hob:5.1f}% G {hgr:5.1f}% | full frame OB {fob:5.1f}% BV {fbv:5.1f}% L50 {np.percentile(L,50):4.1f} C90 {np.percentile(C,90):4.1f} -> {'PASS' if ok else 'FAIL'}")
print("\n".join(rows)); print("C6 COLOUR (every frame given):", "PASS" if allok else "FAIL")
