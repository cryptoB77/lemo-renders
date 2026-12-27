#!/usr/bin/env python3
"""Checked render for a Rick's Clips Short (2026-12-27). Run from the engine folder (my-shorts) with python3 -I.
  render.py check   SLUG                      shot checks only (shorts/SLUG/shots.ts)
  render.py render  SLUG COMP OUT --scale 0.5 [-- extra remotion flags]
  render.py approve SLUG PREVIEW --review REPORT --quote "owner's words"
  render.py record  SLUG                      after the film is final: add it to the history and the music record
Full size is refused until a half-size preview is approved (reviewer's 'VERDICT: PASS' + the owner's words) and nothing changed."""
import hashlib, json, os, subprocess, sys, glob

ROOT = os.getcwd()
HIST = os.path.join(ROOT, "ricks-shot-history.json")
MUSIC = os.path.join(ROOT, "ricks-music-ledger.json")


def die(msg):
    print("REFUSED: " + msg)
    sys.exit(2)


def load(p, d):
    try:
        with open(p) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return d


def sha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def folder(slug):
    d = os.path.join(ROOT, "shorts", slug)
    if not os.path.isfile(os.path.join(d, "shots.ts")):
        die("no shorts/%s/shots.ts (see examples/shot_demo/shots.ts)" % slug)
    return d


def fingerprint(slug):
    files = []
    for base in (folder(slug), os.path.join(ROOT, "kit")):
        for r, _, fs in os.walk(base):
            files += [os.path.join(r, f) for f in fs if not f.endswith((".mp4", ".png", ".jpg", ".log")) and f not in ("gate.json", "half-approval.json")]
    return hashlib.sha256("".join("%s:%s\n" % (os.path.relpath(f, ROOT), sha(f)) for f in sorted(files)).encode()).hexdigest()


def music_check(slug):
    mine = [sha(f) for f in glob.glob(os.path.join(folder(slug), "audio", "**", "*.mp3"), recursive=True) + glob.glob(os.path.join(folder(slug), "music", "*"))
            if os.path.isfile(f) and ("music" in f or os.path.basename(f)[:1].isdigit())]
    for film, hashes in load(MUSIC, {}).items():
        if film != slug and set(hashes) & set(mine):
            die("music already used in '%s': every film gets its own cues" % film)
    return mine


def check(slug):
    d = folder(slug)
    out = os.path.join(ROOT, "out", "shots-%s.cjs" % slug)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    b = subprocess.run(["npx", "esbuild", "checkers/run_shots.ts", "--bundle", "--platform=node", "--log-level=error",
                        "--alias:@film=./" + os.path.relpath(os.path.join(d, "shots.ts"), ROOT), "--outfile=" + out])
    if b.returncode:
        die("shots.ts does not build")
    r = subprocess.run(["node", out, slug, HIST], capture_output=True, text=True)
    print(r.stdout, end="")
    print(r.stderr, end="")
    music_check(slug)
    types = [json.loads(l[6:]) for l in r.stdout.splitlines() if l.startswith("TYPES ")]
    with open(os.path.join(d, "gate.json"), "w") as fh:
        json.dump({"pass": r.returncode == 0, "fingerprint": fingerprint(slug), "types": types[0] if types else []}, fh)
    return r.returncode == 0


def probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout
    w, h = o.strip().split(",")[:2]
    return int(w), int(h)


def opt(a, k):
    return a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else ""


def main(a):
    if len(a) < 2:
        sys.exit(__doc__)
    mode, slug = a[0], a[1]
    d = folder(slug)
    if mode == "check":
        sys.exit(0 if check(slug) else 1)
    if mode == "render":
        comp, out = a[2], a[3]
        rest = a[a.index("--") + 1:] if "--" in a else []
        if any(x.startswith("--scale") for x in rest):
            die("give the size with --scale before the --")
        scale = float(opt(a, "--scale") or 1)
        if not check(slug):
            die("the shot checks FAILED. Fix every FAIL line.")
        if scale > 0.5:
            ap = load(os.path.join(d, "half-approval.json"), None)
            if not ap:
                die("no approved half-size preview. Render with --scale 0.5, get the review and the owner's yes, then: approve")
            if ap["fingerprint"] != fingerprint(slug):
                die("the film changed since the approved preview. Render a new half-size preview.")
        env = dict(os.environ, RICKS_GATE="passed")
        sys.exit(subprocess.run(["npx", "remotion", "render", "shorts/%s/index.tsx" % slug, comp, out, "--scale=%s" % scale] + rest, env=env).returncode)
    if mode == "approve":
        video, review, quote = a[2], opt(a, "--review"), opt(a, "--quote").strip()
        gate = load(os.path.join(d, "gate.json"), {})
        if not gate.get("pass") or gate.get("fingerprint") != fingerprint(slug):
            die("the shot checks have not passed for this version")
        if not os.path.isfile(video) or probe(video)[0] > 540:
            die("the preview must be an existing half-size video")
        if not review or not os.path.isfile(review) or "VERDICT: PASS" not in open(review).read():
            die("--review needs the independent reviewer's report with a line 'VERDICT: PASS'")
        if os.path.getmtime(review) < os.path.getmtime(video):
            die("the review is older than the preview")
        if not quote:
            die("--quote needs the owner's own words")
        with open(os.path.join(d, "half-approval.json"), "w") as fh:
            json.dump({"fingerprint": fingerprint(slug), "quote": quote, "video": video}, fh)
        print("APPROVED", slug)
        return
    if mode == "record":
        gate = load(os.path.join(d, "gate.json"), {})
        if not gate.get("pass") or gate.get("fingerprint") != fingerprint(slug):
            die("record only a film that passed the checks")
        hist = [h for h in load(HIST, []) if h["film"] != slug] + [{"film": slug, "types": gate["types"]}]
        json.dump(hist, open(HIST, "w"), indent=1)
        led = load(MUSIC, {})
        led[slug] = music_check(slug)
        json.dump(led, open(MUSIC, "w"), indent=1)
        print("recorded", slug, "- commit ricks-shot-history.json and ricks-music-ledger.json")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
