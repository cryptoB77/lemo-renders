#!/usr/bin/env python3
"""Step 0 environment test for the ricks-clips skill. Run with `python3 -I selftest.py quick|full [--work DIR] [--skill DIR]`.

  quick   tools (node, npm, ffmpeg, python modules), the skill's own files against MANIFEST.json, and one still render
          that tries the browser routes in order and remembers the one that works in WORK/render.env
  full    quick + a 10-frame render at 540x960 that measures seconds per frame and prints an ESTIMATE for a 62 s Short

Prints a table and a verdict line: VERDICT: OK or VERDICT: LIMITED (the reasons follow). Never renders a real video.
WORK is the working copy made by install.sh (default ./ricks-work/my-shorts).
"""
import hashlib
import json
import os
_RN = os.path.expanduser("~/.ricks-node/bin")
if os.path.isdir(_RN) and _RN not in os.environ.get("PATH", ""):
    os.environ["PATH"] = _RN + os.pathsep + os.environ.get("PATH", "")
import platform
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.abspath(os.path.join(HERE, ".."))
ROWS = []


def row(name, ok, note=""):
    ROWS.append((name, "PASS" if ok else "FAIL", note))
    return ok


def run(cmd, cwd=None, timeout=600):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout + r.stderr)
    except Exception as e:  # noqa: BLE001
        return 99, str(e)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def chrome_path():
    cands = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    ]
    for c in cands:
        if os.path.exists(c):
            return c
    return shutil.which("google-chrome") or shutil.which("chromium")


def main(a):
    if not a or a[0] not in ("quick", "full"):
        sys.exit(__doc__)
    mode = a[0]
    skill = os.path.abspath(a[a.index("--skill") + 1]) if "--skill" in a else SKILL
    work = os.path.abspath(a[a.index("--work") + 1]) if "--work" in a else os.path.abspath("ricks-work/my-shorts")
    # tools
    rc, out = run(["node", "-v"])
    m = re.match(r"v(\d+)", out.strip())
    row("node 18 or newer", rc == 0 and m and int(m[1]) >= 18, out.strip()[:30])
    rc, out = run(["npm", "-v"])
    row("npm", rc == 0, out.strip()[:30])
    rc, out = run(["ffmpeg", "-version"])
    row("ffmpeg", rc == 0, out.split("\n")[0][:60])
    for mod in ("numpy", "scipy", "PIL"):
        rc, out = run([sys.executable, "-c", "import " + mod])
        row("python module " + mod, rc == 0, "" if rc == 0 else "pip install numpy scipy pillow")
    du = shutil.disk_usage(os.getcwd())
    row("free disk 5 GB or more", du.free > 5e9, "%.1f GB free" % (du.free / 1e9))
    row("platform", True, "%s %s, %s cores" % (platform.system(), platform.machine(), os.cpu_count()))
    # manifest
    mp = os.path.join(skill, "MANIFEST.json")
    if os.path.exists(mp):
        man = json.load(open(mp))
        bad = [k for k, v in man["files"].items() if not os.path.exists(os.path.join(skill, k)) or sha(os.path.join(skill, k)) != v]
        row("skill files match MANIFEST.json", not bad, ", ".join(bad[:4]))
    else:
        row("MANIFEST.json present", False, "missing")
    # still render
    ok_still = False
    if os.path.exists(os.path.join(work, "package.json")):
        os.makedirs(os.path.join(work, "out"), exist_ok=True)
        chrome = chrome_path()
        routes = [["--gl=angle"]]
        if chrome:
            routes += [["--gl=angle", "--browser-executable=" + chrome], ["--gl=swangle", "--browser-executable=" + chrome]]
        routes += [["--gl=swangle"]]
        for flags in routes:
            png = os.path.join(work, "out", "selftest.png")
            if os.path.exists(png):
                os.remove(png)
            t0 = time.time()
            rc, out = run(["npx", "remotion", "still", "examples/pirate_ship/index.ts", "PirateShip", "out/selftest.png", "--frame=120", "--scale=0.5", "--timeout=120000"] + flags, cwd=work, timeout=420)
            dt = time.time() - t0
            if rc == 0 and os.path.exists(png) and os.path.getsize(png) > 20000:
                ok_still = True
                with open(os.path.join(work, "..", "render.env"), "w") as f:
                    f.write("RENDER_FLAGS=\"%s\"\n" % " ".join('"%s"' % x if " " in x else x for x in flags))
                row("still render", True, "%.0f s with %s (saved to render.env)" % (dt, " ".join(flags)))
                break
        if not ok_still:
            row("still render", False, "no browser route worked; tail: " + out.strip().replace("\n", " ")[-160:])
    else:
        row("working copy found", False, "run install.sh first (looked in %s)" % work)
    # full: cost
    if mode == "full" and ok_still:
        flags = open(os.path.join(work, "..", "render.env")).read().split("=", 1)[1].strip().strip('"').split(" ")
        flags = [f.strip('"') for f in flags if f]
        t0 = time.time()
        rc, out = run(["npx", "remotion", "render", "examples/pirate_ship/index.ts", "PirateShip", "out/cost10.mp4", "--frames=0-9", "--scale=0.5", "--concurrency=2", "--timeout=120000"] + flags, cwd=work, timeout=560)
        dt = time.time() - t0
        if rc == 0:
            spf = dt / 10.0
            row("10-frame cost render", True, "%.1f s in all, about %.1f s per frame at 540x960 (includes start-up)" % (dt, spf))
            est = spf * 1860 * 3.5 / 60
            ROWS.append(("ESTIMATE", "NOTE", "a 62 s Short at 1080x1920 is about %.0f minutes on this machine (a guess: half-size time x 1860 frames x 3.5; measure the real one in gate C9)" % est))
        else:
            row("10-frame cost render", False, out.strip().replace("\n", " ")[-160:])
    print("| Check | Result | Note |\n|---|---|---|")
    for r in ROWS:
        print("| %s | %s | %s |" % r)
    fails = [r for r in ROWS if r[1] == "FAIL"]
    print("VERDICT: %s" % ("OK" if not fails else "LIMITED (" + "; ".join(r[0] for r in fails) + ")"))
    state = os.path.expanduser("~/.ricks-selftest")
    os.makedirs(state, exist_ok=True)
    json.dump({"mode": mode, "rows": ROWS, "time": time.time()}, open(os.path.join(state, "state.json"), "w"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
