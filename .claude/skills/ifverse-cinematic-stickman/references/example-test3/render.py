import json, sys, base64, subprocess, asyncio
from playwright.async_api import async_playwright
T = json.load(open("timing.json"))
font = base64.b64encode(open("nunito.woff2", "rb").read()).decode()
async def main(stills):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
        pg = await b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.set_content(open("film.html").read())
        await pg.evaluate("async f=>{const x=new FontFace('Nu','url(data:font/woff2;base64,'+f+')',{weight:'900'});await x.load();document.fonts.add(x)}", font)
        V = await pg.evaluate("t=>init(t)", T)
        types = [v[1] for v in V]; lens = [round(b_[3] - a[3], 2) for a, b_ in zip(V, V[1:] + [[0, 0, 0, T["dur"]]])]
        print("views", len(V), "shot types", len(set(types)), sorted(set(types)))
        print("view length s: min", min(lens), "max", max(lens), "avg", round(sum(lens) / len(lens), 2))
        print("joins:", {j: sum(v[2] == j for v in V) for j in ("cut", "fly", "snap")}, "| locked", sum(v[4] == 0 for v in V), "push", sum(v[4] > 0 for v in V), "pull", sum(v[4] < 0 for v in V))
        N = int(T["dur"] * 30)
        async def frame(f):
            d = await pg.evaluate("f=>seek(f)", f); return base64.b64decode(d.split(",")[1])
        if stills:
            for i, v in enumerate(V):
                end = V[i + 1][3] if i + 1 < len(V) else T["dur"]
                open(f"st{i:02d}.jpg", "wb").write(await frame(int((v[3] + (end - v[3]) * .7) * 30)))
        else:
            ff = subprocess.Popen("ffmpeg -v error -y -f image2pipe -framerate 30 -i - -i mix.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out.tmp.mp4".split(), stdin=subprocess.PIPE)
            for f in range(N): ff.stdin.write(await frame(f))
            ff.stdin.close(); ff.wait()
        print("errors", errs[:3]); await b.close()
asyncio.run(main(len(sys.argv) > 1))
