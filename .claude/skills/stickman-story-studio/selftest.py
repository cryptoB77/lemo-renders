# Environment self-test for stickman-story-studio. Decides: run the skill HERE (this chat) or in CLAUDE CODE.
#   python3 selftest.py quick     tools + files + 2-frame render (about 1 min). Run at the start of EVERY video.
#   python3 selftest.py full      everything below (about 12-15 min). Run once per new place (web chat, Claude Code).
#   python3 selftest.py persist   in a LATER message: checks the files from the earlier run are still on disk.
#   python3 selftest.py report    prints the verdict table again.
# Resumable: if this chat kills a long command, just run the same command again: it records how long the killed
# stage survived and carries on. Nothing here is a real video: the sample script is a throwaway test narration.
import os, sys, json, time, shutil, subprocess, glob, hashlib, re
SK = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.expanduser("~/stickman-selftest"); W = f"{BASE}/work"; ST = f"{BASE}/state.json"
os.makedirs(BASE, exist_ok=True)
S = json.load(open(ST)) if os.path.exists(ST) else {"results": {}}
def save(): json.dump(S, open(ST, "w"), indent=1)
def res(k, ok, note): S["results"][k] = {"ok": ok, "note": note}; save(); print(f"[{'PASS' if ok is True else 'WARN' if ok is None else 'FAIL'}] {k}: {note}", flush=True)
def sh(c, cwd=None, env=None, t=None):
    p = subprocess.run(c, shell=True, cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})}, timeout=t)
    return p.returncode, (p.stdout or "") + (p.stderr or "")

# Sample script (TEST ONLY, never a video): 30 words, about 10 s, so the post stage has real phrases, a music span,
# an SFX cue list, a final sting and an .srt with several lines.
SAMPLE = ["This is only a test of the stickman studio.", "If you can hear a voice, the audio works.",
          "Now count the frames, check the colours,", "and listen for the music to stop.", "Test complete."]
TOTAL = 300  # 10 s at 30 fps

def stage_tools():
    bad, notes = [], []
    rc, o = sh("node --version"); v = re.findall(r"v(\d+)", o)
    (notes if rc == 0 and v and int(v[0]) >= 20 else bad).append(f"node {o.strip() or 'MISSING'}")
    rc, o = sh("node -e \"const p=require('playwright');console.log(require('playwright/package.json').version, p.chromium.executablePath())\"", cwd=W if os.path.isdir(W) else SK)
    (notes if rc == 0 else bad).append("playwright " + (o.strip().split("\n")[-1] if rc == 0 else "MISSING (npm i playwright; npx playwright install chromium)"))
    rc, o = sh("ffmpeg -hide_banner -encoders; ffmpeg -hide_banner -filters")
    need = ["libx264", "aac", "ebur128", "alimiter", "blackdetect", "freezedetect", "amix", "loudnorm"]
    miss = [n for n in need if n not in o]
    (bad if rc != 0 or miss else notes).append("ffmpeg " + ("missing " + ",".join(miss) if miss else "ok"))
    rc, _ = sh("ffprobe -version"); (notes if rc == 0 else bad).append("ffprobe " + ("ok" if rc == 0 else "MISSING"))
    for m in ["numpy", "PIL"]:
        rc, o = sh(f"{sys.executable} -c 'import {m};print({m}.__version__)'"); (notes if rc == 0 else bad).append(f"{m} {o.strip() if rc == 0 else 'MISSING'}")
    rc, _ = sh(f"{sys.executable} -c 'import faster_whisper'")
    if rc: notes.append("faster-whisper missing (optional: only for timing.py without ElevenLabs timestamps)")
    free = shutil.disk_usage(BASE).free / 1e9
    (notes if free > 1.5 else bad).append(f"disk free {free:.1f} GB (need 1.5)")
    res("tools", not bad, "; ".join(bad + notes))

def stage_files():
    man = json.load(open(f"{SK}/MANIFEST.json")); miss, changed = [], []
    for rel, h in man.items():
        p = f"{SK}/{rel}"
        if not os.path.exists(p): miss.append(rel); continue
        b = open(p, "rb").read()
        if rel == "SKILL.md" and b.startswith(b"---"):  # saving a skill rewrites its header lines; hash the body only
            b = b.split(b"\n---", 2)[-1] if b.count(b"\n---") >= 1 else b
        if hashlib.sha256(b).hexdigest() != h: changed.append(rel)
    ok = not miss
    res("files", ok if not changed else (None if ok else False), f"{len(man) - len(miss)}/{len(man)} skill files present" + (f"; MISSING {miss[:6]}" if miss else "") + (f"; edited since packaging: {changed[:6]}" if changed else ""))
    if ok:
        # refresh the scripts every time: a stale work copy would test the previous version of the skill
        shutil.copytree(f"{SK}/template", W, dirs_exist_ok=True); shutil.copy(f"{SK}/example/story.js", f"{W}/web/story.js")
        S["marker"] = {"t": time.time(), "path": f"{W}/PERSIST_MARKER"}; open(S["marker"]["path"], "w").write(str(time.time())); save()

def frame_ok(path, ref):
    from PIL import Image, ImageChops, ImageStat
    a = Image.open(path).convert("RGB"); lum = ImageStat.Stat(a.convert("L")).mean[0]
    d = ImageStat.Stat(ImageChops.difference(a.resize((108, 192)), Image.open(ref).convert("RGB"))).mean
    return lum, sum(d) / 3

def stage_render2():
    t = time.time(); rc, o = sh('node render.mjs out/probe "0,900" --workers 1', cwd=W, t=600)
    fs = sorted(glob.glob(f"{W}/out/probe/*.jpg"))
    if rc or len(fs) != 2: return res("render2", False, f"2-frame render failed: {o.strip()[-300:]}")
    errs = [l for l in o.split("\n") if "ERR" in l]
    out = []; worst = 0
    for f, r in zip(fs, ["f_00000.png", "f_00900.png"]):
        lum, diff = frame_ok(f, f"{SK}/selftest_ref/{r}"); out.append(f"{os.path.basename(f)} lum {lum:.0f} diff {diff:.1f}"); worst = max(worst, diff)
        if lum < 25: return res("render2", False, f"black frame ({out[-1]}): WebGL not working")
    # landscape (longs): one 1920x1080 frame
    rc, o2 = sh('node render.mjs out/probe_land "60" --w 1920 --h 1080 --workers 1', cwd=W, t=600)
    lf = f"{W}/out/probe_land/f_00060.jpg"
    if rc or not os.path.exists(lf): return res("render2", False, f"16:9 render failed: {o2.strip()[-200:]}")
    from PIL import Image, ImageChops, ImageStat
    a = Image.open(lf).convert("RGB")
    if a.size != (1920, 1080): return res("render2", False, f"16:9 frame has size {a.size}")
    ld = sum(ImageStat.Stat(ImageChops.difference(a.resize((192, 108)), Image.open(f"{SK}/selftest_ref/f_00060_land.png").convert("RGB"))).mean) / 3
    out.append(f"16:9 f_00060 diff {ld:.1f}"); worst = max(worst, ld)
    ok = True if worst < 18 and not errs else None
    res("render2", ok, f"{time.time() - t:.0f} s incl. browser start; " + "; ".join(out) + ("; looks different from the reference (check by eye)" if worst >= 18 else "") + (f"; page errors: {errs[:2]}" if errs else ""))

def stage_speed():
    shutil.rmtree(f"{W}/out/frames", ignore_errors=True)
    t = time.time(); rc, o = sh('node render.mjs out/frames "0-59" --workers 2', cwd=W, t=1800); dt = time.time() - t
    n = len(glob.glob(f"{W}/out/frames/*.jpg"))
    if rc or n != 60: return res("speed", False, f"60-frame render failed ({n} frames): {o.strip()[-200:]}")
    spf = dt / 60; S["spf"] = spf; full = 1836 * spf / 60
    res("speed", True if full <= 180 else None, f"{spf:.2f} s/frame with 2 workers -> a 61 s Short renders in about {full:.0f} min, a 6-min long in about {full * 6 * 60 / 61 / 60:.1f} h" + ("" if full <= 180 else " (over 3 h: Claude Code advised)"))

def stage_long():
    L = S.setdefault("long", {})
    if L.get("started") and not L.get("finished") and not L.get("killed_after"):
        last = max([os.path.getmtime(f) for f in glob.glob(f"{W}/out/frames/*.jpg")] + [L["started"]])
        L["killed_after"] = last - L["started"]; save()
        print(f"previous long command was cut off after about {L['killed_after'] / 60:.1f} min: testing resume", flush=True)
    if L.get("finished"): return
    n_target = L.setdefault("frames", max(120, min(1500, int(8 * 60 / max(S.get("spf", 1.5), 0.2)))))
    if not L.get("started"): L["started"] = time.time(); save()
    rc, o = sh(f'RESUME=1 node render.mjs out/frames "60-{59 + n_target}" --workers 2', cwd=W, t=7200)
    have = len([f for f in glob.glob(f"{W}/out/frames/*.jpg") if 60 <= int(f[-9:-4]) < 60 + n_target])
    L["finished"] = time.time(); save()
    if have != n_target: return res("long", False, f"long render ended with {have}/{n_target} frames: {o.strip()[-200:]}")
    if L.get("killed_after"):
        res("long", None, f"commands are cut off after about {L['killed_after'] / 60:.1f} min here, but RESUME finished the chunk: render in chunks of about {int(L['killed_after'] * 0.7 / S.get('spf', 1.5))} frames")
    else:
        res("long", True, f"one command ran {(L['finished'] - L['started']) / 60:.1f} min without being cut off ({n_target} frames)")

def stage_post():
    # trim the frame set to exactly 0..TOTAL-1, rendering any missing frames
    rc, o = sh(f'RESUME=1 node render.mjs out/frames "0-{TOTAL - 1}" --workers 2', cwd=W, t=3600)
    os.makedirs(f"{W}/out/extra", exist_ok=True)
    for f in glob.glob(f"{W}/out/frames/*.jpg"):
        if int(f[-9:-4]) >= TOTAL: shutil.move(f, f"{W}/out/extra/")
    if len(glob.glob(f"{W}/out/frames/*.jpg")) != TOTAL: return res("post", False, "could not assemble 300 test frames")
    import numpy as np, wave
    # synthetic "voice": a buzzy pitched tone shaped per word (no TTS, no cost), plus words/phrases json in frames
    SR = 48000; words, phrases, t = [], [], 0.3; sig = np.zeros(int(TOTAL / 30 * SR))
    for line in SAMPLE:
        f0 = round(t * 30)
        for w in line.split():
            d = 0.09 + 0.022 * len(w); tt = np.arange(int(d * SR)) / SR; i = int(t * SR)
            x = sum(np.sin(2 * np.pi * 140 * k * tt) / k for k in range(1, 8)) * np.sin(np.pi * tt / d) * (0.6 + 0.4 * np.sin(2 * np.pi * 6 * tt))
            n = max(0, min(len(x), len(sig) - i)); sig[i:i + n] += x[:n]; words.append({"w": w, "s": round(t, 3), "e": round(t + d, 3), "f": round(t * 30)}); t += d + 0.05
        phrases.append({"text": line, "f0": f0, "f1": min(TOTAL - 1, round(t * 30))}); t += 0.2
    sig = sig / np.abs(sig).max() * 0.3
    os.makedirs(f"{W}/work", exist_ok=True)
    wv = wave.open(f"{W}/voice.wav", "wb"); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((sig * 32767).astype(np.int16).tobytes()); wv.close()
    json.dump(words, open(f"{W}/work/words.json", "w")); json.dump(phrases, open(f"{W}/work/phrases.json", "w"))
    a = open(f"{W}/audio.py").read()
    a = re.sub(r"^TOTAL = \d+", f"TOTAL = {TOTAL}", a, flags=re.M); a = re.sub(r"^MUSIC_END = \d+", "MUSIC_END = 240", a, flags=re.M)
    json.dump({"../story.js": {"events": [], "perShot": [{"a": 0, "b": TOTAL, "light": "golden", "exprs": ["shock"]}]}}, open(f"{W}/web/gate.json", "w"))
    json.dump({"slug": "selftest", "cues": [{"from": 0, "mood": "test", "era": "none", "root": 57, "scale": "minor", "bpm": 100, "prog": [0, 3, 4, 0], "lead": "pizz", "rhythm": "tick"}]}, open(f"{W}/work/cues.json", "w"))
    if os.path.exists(f"{W}/work/test-ledger.json"): os.remove(f"{W}/work/test-ledger.json")
    open(f"{W}/audio_test.py", "w").write(a)
    rc, o = sh(f"{sys.executable} audio_test.py --ledger work/test-ledger.json", cwd=W, t=600)
    if rc: return res("post", False, f"audio.py failed: {o.strip()[-300:]}")
    rc, o = sh("ffmpeg -v error -y -f lavfi -i testsrc2=size=1920x1080:rate=24 -t 1 out/test_insert.mp4 && " + f"{sys.executable} insert.py out/test_insert.mp4 120", cwd=W, t=300)
    if rc: return res("post", False, f"insert.py failed: {o.strip()[-300:]}")
    rc, o = sh(f"{sys.executable} finish.py out/selftest.mp4 --thumbs 10,150", cwd=W, t=1800)
    qa = [l for l in o.split("\n") if l.startswith("QA ")]
    srt = os.path.exists(f"{W}/out/selftest.srt") and open(f"{W}/out/selftest.srt").read().count("-->") == len(SAMPLE)
    ok = rc == 0 and qa and "QA PASS" in qa[0] and srt
    res("post", bool(ok), (qa[0] if qa else o.strip()[-300:]) + f"; srt {'ok' if srt else 'MISSING'}; insert + audio + mix + encode exercised")

def stage_afterreply():
    # Two modes. "afterreply start": launches a detached heartbeat (15 s) and a detached 120-frame render, then END YOUR REPLY.
    # "afterreply check" (in a later message or a scheduled message about 12 min later): reads how long they survived.
    A = f"{BASE}/afterreply"; mode = sys.argv[2] if len(sys.argv) > 2 else "check"
    if mode == "start":
        os.makedirs(A, exist_ok=True)
        for f in ["hb.txt", "hb.log", "render.log", "render_done.txt"]:
            if os.path.exists(f"{A}/{f}"): os.remove(f"{A}/{f}")
        open(f"{A}/hb.sh", "w").write(f"#!/bin/bash\nfor i in $(seq 1 360); do date +%s > {A}/hb.txt; date +%s >> {A}/hb.log; sleep 15; done\n"); os.chmod(f"{A}/hb.sh", 0o755)
        shutil.rmtree(f"{W}/out/bgtest", ignore_errors=True); os.makedirs(f"{W}/out/bgtest", exist_ok=True)
        S["after"] = {"start": time.time()}; save()
        subprocess.Popen(f"setsid nohup {A}/hb.sh >/dev/null 2>&1 < /dev/null &", shell=True)
        subprocess.Popen(f"cd {W} && setsid nohup bash -c 'RESUME=1 node render.mjs out/bgtest \"0-119\" --workers 2 > {A}/render.log 2>&1; date +%s > {A}/render_done.txt' >/dev/null 2>&1 < /dev/null &", shell=True)
        print("started: now END YOUR REPLY (and schedule a check about 12 min later), then run: python3 selftest.py afterreply check"); return
    a = S.get("after")
    if not a: return res("afterreply", None, "not started: run 'afterreply start', end the reply, then 'afterreply check'")
    beats = [float(x) for x in open(f"{A}/hb.log").read().split()] if os.path.exists(f"{A}/hb.log") else []
    n = len(glob.glob(f"{W}/out/bgtest/*.jpg")); done = os.path.exists(f"{A}/render_done.txt")
    alive = subprocess.run("ps aux | grep -E 'hb.sh|render.mjs' | grep -v grep | wc -l", shell=True, capture_output=True, text=True).stdout.strip()
    surv = (beats[-1] - a["start"]) / 60 if beats else 0
    if done and n >= 120: res("afterreply", True, f"detached render finished after the reply ended ({n}/120 frames): renders can run between replies")
    else: res("afterreply", False, f"detached jobs were stopped about {surv:.1f} min after they started (heartbeat last seen then; render reached {n}/120 frames; {alive} still alive). Renders do NOT continue after a reply ends: render only inside a working turn (10 min per command, RESUME=1), or in Claude Code / GitHub Actions")

def stage_persist():
    m = S.get("marker")
    if not m: return res("persist", None, "no marker yet: run quick or full first")
    ok = os.path.exists(m["path"]) and os.path.exists(f"{W}/out/frames")
    res("persist", ok, f"files from {(time.time() - m['t']) / 60:.0f} min ago {'still on disk' if ok else 'GONE: this chat loses files between messages, use Claude Code'}")

def report():
    R = S["results"]; print("\n=== stickman-story-studio self-test ===")
    for k in ["tools", "files", "render2", "speed", "long", "post", "persist", "afterreply"]:
        if k in R: print(f"{'PASS' if R[k]['ok'] is True else 'WARN' if R[k]['ok'] is None else 'FAIL':4}  {k:8} {R[k]['note']}")
    hard = [k for k in ["tools", "files", "render2", "speed", "long", "post", "persist"] if k in R and R[k]["ok"] is False]
    done = all(k in R for k in ["tools", "files", "render2", "speed", "long", "post"])
    if hard: v = "CLAUDE CODE: " + ", ".join(hard) + " failed here"
    elif not done: v = "QUICK CHECK PASSED (run 'full' once in a new place for the complete verdict)"
    elif R.get("afterreply", {}).get("ok") is False: v = "CLAUDE CODE for renders (jobs stop after a reply ends here; resume works). This chat: steps 1-3 and short in-turn renders only"
    else: v = "THIS CHAT (web chat OK)" + (" with chunked renders" if R.get("long", {}).get("ok") is None else "") + ("; run 'persist' in your next message, then 'afterreply start' + 'afterreply check'" if "persist" not in R or "afterreply" not in R else "")
    print("VERDICT:", v); S["verdict"] = v; save()

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "quick"
    if mode == "report": report(); sys.exit()
    if mode == "persist": stage_persist(); report(); sys.exit()
    if mode == "afterreply": stage_afterreply(); report(); sys.exit()
    if mode == "reset": shutil.rmtree(BASE, ignore_errors=True); print("reset"); sys.exit()
    stages = [stage_files, stage_tools, stage_render2] + ([stage_speed, stage_long, stage_post] if mode == "full" else [])
    for st in stages:
        k = st.__name__[6:]
        if S["results"].get(k, {}).get("ok") is True and mode == "full" and k in ("speed", "long", "post"): continue
        print(f"--- {k} ---", flush=True); st()
        if S["results"].get(k, {}).get("ok") is False and k in ("files", "tools", "render2"): break
    report()
