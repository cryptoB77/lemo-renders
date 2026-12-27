# usage: render.py lino|shadow OUTDIR stills t t t   |  render.py lino|shadow OUT.mp4 film
import sys,base64,subprocess,pathlib,re
from playwright.sync_api import sync_playwright
look,out,mode=sys.argv[1:4];here=pathlib.Path(__file__).parent;F=pathlib.Path('/home/claude/fonts')
def font(n,d):
    f=[x for x in F.rglob('*-latin-400-normal.woff2') if d in str(x)and x.name.startswith(d+'-latin')][0]
    return f"@font-face{{font-family:'{n}';src:url(data:font/woff2;base64,{base64.b64encode(f.read_bytes()).decode()})}}"
css=font('Archivo Black','archivo-black')+font('Lilita One','lilita-one')+font('IM Fell English SC','im-fell-english-sc')
js='\n'.join((here/n).read_text() for n in ['harness.js','art.js',f'{look}-kit.js',f'{look}.js'])
html=f"<style>{css}</style><canvas id=c width=1080 height=1920></canvas><script>{js}\nconst X=document.getElementById('c').getContext('2d',{{willReadFrequently:true}});window.go=t=>{{X.setTransform(1,0,0,1,0,0);frame(X,t);return document.getElementById('c').toDataURL('image/jpeg',.94)}};window.ready=Promise.all(['Archivo Black','Lilita One','IM Fell English SC'].map(f=>document.fonts.load('60px \"'+f+'\"','Aa'))).then(()=>1)</script>"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('LOG',m.text))
    pg.set_content(html);pg.evaluate('window.ready')
    get=lambda t:base64.b64decode(pg.evaluate('t=>go(t)',t).split(',')[1])
    if mode=='stills':
        for t in sys.argv[4:]:pathlib.Path(out,f'{look}-{float(t):.2f}.jpg').write_bytes(get(float(t)))
    else:
        n=186;ff=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-bf','0','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for i in range(n):ff.stdin.write(get(i/30))
        ff.stdin.close();ff.wait()
    b.close()
