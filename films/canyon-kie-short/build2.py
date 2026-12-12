import cv2, numpy as np, subprocess, wave, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
cap=cv2.VideoCapture('clip2.mp4'); src=[]
while True:
    ok,f=cap.read()
    if not ok: break
    src.append(f)
SFPS=24; DUR=(len(src)-1)/SFPS; N=int(DUR*FPS)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ft=ImageFont.truetype(FB,84); fh=ImageFont.truetype(FB,40); fl=ImageFont.truetype(FB,32); fn=ImageFont.truetype(FB,116); fs=ImageFont.truetype(FB,30)
ease=lambda x: x*x*(3-2*x)
def zoom(u): return 1+0.45*(u**1.2)          # starts gently, speeds up
def counter(u):
    x=min(1,u/0.9)
    return 0 if u<=0 else 1411*(1-(1-x)**2.2)   # exactly 0 at frame 0, moves at once, holds 1,411 from 4.5 s, never decreases
os.makedirs('out',exist_ok=True)
def panel(d,box,a):
    d.rounded_rectangle(box,radius=26,fill=(10,14,20,int(a*255)))
for i in range(N):
    t=i/FPS; u=t/DUR
    sf=t*SFPS; a=int(sf); b=min(a+1,len(src)-1); w=sf-a
    fr=cv2.addWeighted(src[a],1-w,src[b],w,0)
    fr=cv2.resize(fr,(W,int(fr.shape[0]*W/fr.shape[1])),interpolation=cv2.INTER_CUBIC)
    h0=fr.shape[0]; z=zoom(u)
    # zoom about a point slightly below centre (toward the river); keep crop inside frame
    cx,cy=W*0.52,h0*0.60
    M=np.float32([[z,0,cx-z*cx],[0,z,cy-z*cy-(h0-H)/2*0]])
    fr=cv2.warpAffine(fr,M,(W,h0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    top=(h0-H)//2; fr=fr[top:top+H]
    im=Image.fromarray(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)).convert('RGBA')
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    panel(d,(60,250,940,500),0.78)
    d.text((90,272),'GRAND CANYON',font=ft,fill=(255,244,222,255))
    d.text((90,392),'HOW FAR DOWN IS THE RIVER?',font=fh,fill=(255,184,102,255))
    panel(d,(60,1270,940,1530),0.70)
    d.text((90,1292),'ELEVATION DROP, SOUTH RIM TO RIVER',font=fl,fill=(255,184,102,255))
    v=counter(u); pulse=1.0
    col=(255,244,222,255) if u<0.9 else (255,210,122,255)
    d.text((90,1332),f'{int(round(v)):,} m',font=fn,fill=col)
    d.text((90,1484),'AI-generated picture · real data: NASA SRTM',font=fs,fill=(200,196,188,255))
    Image.alpha_composite(im,ov).convert('RGB').save(f'out/f{i:04d}.jpg',quality=95)
N=150;print(N,'frames')
# whoosh: noise swell + low rumble, peak -1 dB
DUR=5.0; sr=44100; n=int(DUR*sr); x=np.random.RandomState(3).randn(n); tt=np.arange(n)/sr
from scipy.signal import butter,lfilter
env=(0.8+0.2*np.minimum(1,tt/0.08))*np.exp(-tt/1.8)+0.25*np.minimum(1,tt/DUR)
b,a_=butter(2,[200/(sr/2),5500/(sr/2)],'band'); y=lfilter(b,a_,x)*env
rum=np.sin(2*np.pi*(55+25*tt/DUR)*tt)*0.35*np.minimum(1,tt/0.4)
y=y/np.abs(y).max()*0.7+rum; y=np.append(y,[0]*0)
fade=np.minimum(1,(DUR-tt)/0.4); y*=fade; y=y/np.abs(y).max()*0.89
with wave.open('aud.wav','wb') as wv:
    wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(sr);wv.writeframes((y*32767).astype(np.int16).tobytes())
