"""python3 render.py stills | python3 render.py clip SECONDS  [scene ...]
-> new_deck/new_seabed .jpg or .mp4 (1920x1080 = half of 4K). About 0.27 s a frame; run one process per scene and per CPU core."""
import base64, asyncio, glob, subprocess, sys
from playwright.async_api import async_playwright
EXE = next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))[::-1]), None)  # None = playwright's own browser
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE); pg = await b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e))); await pg.set_content(open("art.html").read())
        await pg.evaluate("async f=>{const x=new FontFace('Nu','url(data:font/woff2;base64,'+f+')',{weight:'900'});await x.load();document.fonts.add(x)}", b64("nunito.woff2"))
        await pg.evaluate("u=>init(u)", {n: f"data:image/{'jpeg' if e == 'jpg' else 'png'};base64," + b64(f"{n}.{e}") for n, e in (("deck_bg", "jpg"), ("sea_bg", "jpg"), ("deck_mid", "png"), ("deck_fg", "png"), ("sea_mid", "png"), ("sea_kelp", "png"), ("sea_rock", "png"), ("anchor", "png"))})
        for s in (sys.argv[3:] or ("deck", "seabed")):
            if sys.argv[1] == "stills":
                d = await pg.evaluate("([n,t])=>seek(n,t)", [s, 1.5]); open(f"new_{s}.jpg", "wb").write(base64.b64decode(d.split(",")[1]))
            else:
                n = int(float(sys.argv[2]) * 30); ff = subprocess.Popen(f"ffmpeg -v error -y -f image2pipe -framerate 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart new_{s}.mp4".split(), stdin=subprocess.PIPE)
                for f in range(n): ff.stdin.write(base64.b64decode((await pg.evaluate("([n,t])=>seek(n,t)", [s, f / 30])).split(",")[1]))
                ff.stdin.close(); ff.wait()
        print("errors", errs[:3]); await b.close()
asyncio.run(main())
