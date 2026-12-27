"""prep.py LAYERS_FOLDER : cut out, clean and blur the painted layers into this folder (run inside the working folder).
Transparent layers come as .png or .webp; layers painted on flat magenta come as *_key.jpg and are cut out here."""
import cv2, numpy as np, os, sys
G=(sys.argv[1] if len(sys.argv)>1 else '../gen').rstrip('/')+'/'
def rd(n):
    for e in ('.png','.webp'):
        if os.path.exists(G+n+e): return cv2.imread(G+n+e,-1)
    sys.exit('missing layer '+n)
def key(src,K,t0,t1,out,dark=1.0):
    im=cv2.imread(G+src).astype(np.float32); im=cv2.resize(im,(1920,1097),interpolation=cv2.INTER_LANCZOS4)
    d=im[...,2]-im[...,1]; a=1-np.clip((d-t0)/(t1-t0),0,1)
    K=np.median(im[20:200,900:1200].reshape(-1,3),0); A=np.maximum(a,.02)[...,None]
    c=np.clip((im-(1-A)*K)/A,0,255); m=np.maximum(c[...,1],c[...,0]*.75)
    e=(a<.98)&(a>0); c[...,2]=np.where(e,np.minimum(c[...,2],m),c[...,2])
    cv2.imwrite(out,np.dstack([np.clip(c*dark,0,255),a*255]).astype(np.uint8))
key('sea_mid_key.jpg',None,75,140,'sea_mid.png'); key('sea_fg_key.jpg',None,75,150,'sea_fg_s.png',.62)
def blur(im,s):
    f=im.astype(np.float32)
    if im.shape[2]==4:
        a=f[...,3:]/255; f=np.dstack([f[...,:3]*a,f[...,3]]); f=cv2.GaussianBlur(f,(0,0),s); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3)
    else: f=cv2.GaussianBlur(f,(0,0),s)
    return np.clip(f,0,255).astype(np.uint8)
def rs(n): 
    i=rd(n); return cv2.resize(i,(2112,1188),interpolation=cv2.INTER_AREA)
for n,s in (('deck_bg',5),('sea_bg',3.4)): cv2.imwrite(n+'.jpg',blur(rs(n),s),[1,95])
i=rs('deck_fg'); i[...,:3]=(i[...,:3]*.8).astype(np.uint8); cv2.imwrite('deck_fg.png',blur(i,9))
cv2.imwrite('deck_mid.png',blur(rs('deck_mid'),2.3)); f=blur(cv2.imread('sea_fg_s.png',-1),10); k=f.copy(); k[:,900:,3]=0; f[:,:760,3]=0; cv2.imwrite('sea_kelp.png',k); cv2.imwrite('sea_rock.png',f)
q=cv2.imread('sea_mid.png',-1); al=q[...,3].copy(); S=(al>127).astype(np.uint8); kr=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
S=cv2.morphologyEx(S,cv2.MORPH_OPEN,kr(3)); core=cv2.erode(S,kr(25)); core=((core>0)&(q[...,1]<118)).astype(np.uint8); near=cv2.dilate(S,kr(7)); coral=np.zeros_like(S); coral[330:497,180:312]=1; coral[497:640,180:258]=1; plum=(q[...,2].astype(int)>q[...,1].astype(int)+4).astype(np.uint8); coral=coral*cv2.dilate(cv2.morphologyEx(plum,cv2.MORPH_OPEN,kr(3)),kr(3))
band=((near>0)&(core==0)&(coral==0)).astype(np.uint8); from scipy.ndimage import distance_transform_edt as E; iy,ix=E(core==0,return_distances=False,return_indices=True); nn=cv2.GaussianBlur(q[iy,ix,:3],(0,0),2.2); rgb=np.where(((core==0)&(coral==0))[...,None],nn,q[...,:3])  # paint the glowing outline away from the inside
a=cv2.GaussianBlur(cv2.erode(S*255,kr(9)),(0,0),1.1).astype(np.float32); a=np.where(coral>0,al*np.clip((cv2.GaussianBlur(al,(0,0),1)-60)/120.,0,1),a)
sh=cv2.warpAffine(a,np.float32([[1,0,0],[0,1,3]]),(a.shape[1],a.shape[0]),borderValue=255); rim=np.clip(a-sh,0,255)/255*.3*(coral==0)
c=rgb.astype(np.float32); c=c*(1-rim[...,None])+np.float32([222,206,150])*rim[...,None]; q=np.clip(np.dstack([c,a]),0,255).astype(np.uint8)
cv2.imwrite('sea_mid.png',blur(q,2.0))
 
an=rd('anchor'); ys,xs=np.where(an[...,3]>20); print('anchor box',xs.min(),ys.min(),xs.max(),ys.max()); cv2.imwrite('anchor.png',an)
m=cv2.imread('deck_mid.png',-1); print('deck ground top', np.argmax(m[:,1050,3]>128)/1188); m=cv2.imread('sea_mid.png',-1); print('sea ground top',np.argmax(m[:,960,3]>128)/1097)
