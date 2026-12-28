"""render.py A|B stills t1 t2 ... | render.py A|B clip"""
import film_lock; film_lock.require('test-clip')   # owner 2026-12-28: a test is a film
import asyncio,base64,glob,json,subprocess,sys
from playwright.async_api import async_playwright
EXE=next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))[::-1]),None)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=EXE); pg=await b.new_page(); er=[]; pg.on("pageerror",lambda e:er.append(str(e))); await pg.set_content(open("film.html").read())
        L=await pg.evaluate("([f,c])=>init(f,c)",[base64.b64encode(open("cn.woff2","rb").read()).decode(),json.load(open(f"cut{sys.argv[1]}.json"))])
        if sys.argv[2]=="stills":
            for i,t in enumerate(sys.argv[3:]): open(f"st{sys.argv[1]}{i:02d}.jpg","wb").write(base64.b64decode((await pg.evaluate("t=>seek(t)",float(t))).split(",")[1]))
        else:
            n=round(L*30); ff=subprocess.Popen(f"ffmpeg -v error -y -f image2pipe -framerate 30 -i - -c:v libx264 -crf 16 -pix_fmt yuv420p pic{sys.argv[1]}.mp4".split(),stdin=subprocess.PIPE)
            for f in range(n): ff.stdin.write(base64.b64decode((await pg.evaluate("t=>seek(t)",f/30+1e-4)).split(",")[1]))
            ff.stdin.close(); ff.wait()
        print("length",L,"errors",er[:4]); await b.close()
asyncio.run(main())
