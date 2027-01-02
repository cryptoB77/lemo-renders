#!/usr/bin/env python3
"""render_css.py page.html out.mp4 [--seconds 6] [--fps 30] [--size 1920x1080]
Frame-steps a CSS @keyframes page: pauses every animation and sets its time, one screenshot per frame."""
import argparse,os,subprocess,tempfile
from playwright.sync_api import sync_playwright
a=argparse.ArgumentParser(); a.add_argument('page'); a.add_argument('out'); a.add_argument('--seconds',type=float,default=6); a.add_argument('--fps',type=int,default=30); a.add_argument('--size',default='1920x1080'); o=a.parse_args()
w,h=map(int,o.size.split('x'))
with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':w,'height':h}); g.goto('file://'+os.path.abspath(o.page)); g.evaluate('document.fonts.ready')
    if not g.evaluate('document.getAnimations().length'): raise SystemExit('No CSS animations here: use seek_render.mjs (GSAP) or HyperFrames (multi-file).')
    for i in range(int(o.seconds*o.fps)):
        g.evaluate('t=>document.getAnimations().forEach(x=>{x.pause();x.currentTime=t})',i*1000/o.fps); g.screenshot(path=f'{d}/{i:05d}.png')
    b.close(); subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(o.fps),'-i',f'{d}/%05d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',o.out],check=True)
print('wrote',o.out)
