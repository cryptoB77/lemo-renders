#!/usr/bin/env python3
"""Gate log for in-the-eyes-of. Run with `python3 -I`.
  lockstep.py KIND init|table|next RUN            KIND = setup | test | episode     (episode init RUN --long for a 16:9 long)
  lockstep.py KIND mark RUN GATE --evidence TEXT
  lockstep.py KIND waive RUN GATE '"owner words", date'
RUN is a folder, for example animal-pov/runs/ep01. An episode run needs the setup run beside it (runs/setup)
to be complete before gate C1.
"""
import hashlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import prompts

def steps(kind):
    return json.load(open(os.path.join(HERE, "..", "lockstep", kind + ".steps.json"), encoding="utf-8"))["gates"]

def load(run):
    p = os.path.join(run, "lockstep.json")
    if not os.path.exists(p):
        sys.exit("no run at %s: init first" % run)
    return json.load(open(p, encoding="utf-8"))

def is_open(d, g):
    return g["id"] not in d["done"] and g["id"] not in d["waived"]

def next_gate(run):
    d = load(run)
    for g in steps(d["kind"]):
        if is_open(d, g):
            return g
    return None

def digest(run, pid):
    out, meta = prompts.paths(run, pid)
    return hashlib.sha256(open(out, "rb").read() + open(meta, "rb").read()).hexdigest()

def video_size(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return r.stdout.strip()

def video_frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_frames", "-of", "csv=p=0", path], capture_output=True, text=True)
    return int(r.stdout.strip()) if r.stdout.strip().isdigit() else 0

def main(a):
    if len(a) < 3 or a[0] not in ("setup", "test", "episode"):
        sys.exit(__doc__)
    kind, cmd, run = a[:3]
    gates = steps(kind)
    if cmd == "init":
        os.makedirs(run, exist_ok=True)
        if os.path.exists(os.path.join(run, "lockstep.json")):
            sys.exit("REFUSED: run already exists")
        d = {"kind": kind, "done": {}, "waived": {}, "long": "--long" in a, "logs": {}}
    else:
        d = load(run)
        if d.get("kind") != kind:
            sys.exit("REFUSED: this run is not a %s run" % kind)
    if cmd in ("mark", "waive"):
        if len(a) < (5 if cmd == "waive" else 4):
            sys.exit(__doc__)
        ids = [g["id"] for g in gates]
        if a[3] not in ids:
            sys.exit("unknown gate " + a[3])
        g = gates[ids.index(a[3])]
    if cmd in ("mark", "waive") and not is_open(d, g):
        sys.exit("REFUSED: gate already closed; it cannot be overwritten")
    if cmd == "mark":
        for pid, h in d.get("logs", {}).items():
            if not os.path.isfile(prompts.paths(run, pid)[0]) or digest(run, pid) != h:
                sys.exit("REFUSED: the log of %s changed after its gate closed" % pid)
        before = [x["id"] for x in gates[:ids.index(g["id"])] if is_open(d, x)]
        if before:
            sys.exit("REFUSED: earlier gates open: " + ", ".join(before))
        if g["id"] in ("C1", "T1"):
            s = load(os.path.join(os.path.dirname(os.path.abspath(run)), "setup"))
            left = [x["id"] for x in steps("setup") if is_open(s, x)]
            if left:
                sys.exit("REFUSED: setup gates open: " + ", ".join(left))
        ev = a[a.index("--evidence") + 1].strip() if "--evidence" in a else ""
        if not ev:
            sys.exit("REFUSED: evidence required")
        first = ev.split()[0]
        isfile = os.path.isfile(first) and os.path.getsize(first) > 0
        if ("/" in first and "://" not in first) and not isfile:
            sys.exit("REFUSED: evidence file missing or empty: " + first)
        if g.get("prompt") or g.get("file") or g.get("size"):
            if not isfile:
                sys.exit("REFUSED: this gate needs the output file itself as evidence (still, list or film)")
            if any(os.path.realpath(v.split()[0]) == os.path.realpath(first) for k, v in d["done"].items()):
                sys.exit("REFUSED: that file already closed another gate")
        if g.get("size"):
            w, h = (540, 960) if g["size"] == "half" else (1080, 1920)
            if d.get("long"):
                w, h = h, w
            got = video_size(first)
            if got != "%d,%d" % (w, h):
                sys.exit("REFUSED: needs a %dx%d video, this file is %s" % (w, h, got or "not a video"))
        if g.get("frames") and video_frames(first) < g["frames"]:
            sys.exit("REFUSED: the WHOLE film needs at least %d frames" % g["frames"])
        note = os.path.join(run, "animal-note.md")
        if g.get("owner") and os.path.isfile(note):
            bad = [l for l in open(note, encoding="utf-8").read().splitlines()
                   if l.strip() and not re.fullmatch(r"[A-Za-z' -]{1,40} = [A-Za-z' -]{1,40}", l.strip())]
            if bad:
                sys.exit("REFUSED: animal-note.md holds only 'word = word' lines: %s" % bad[0])
        if g.get("reviewer"):
            lines = [l.strip() for l in open(first, encoding="utf-8").read().splitlines() if l.strip()] if isfile else []
            if not lines or lines[-1] != "VERDICT: PASS":
                sys.exit("REFUSED: reviewer report must END with the line VERDICT: PASS")
            if os.path.getsize(first) < 150:
                sys.exit("REFUSED: a reviewer report is at least 150 bytes: what was checked and what was found")
            if os.path.realpath(first).startswith(os.path.realpath(os.path.join(HERE, "..")) + os.sep):
                sys.exit("REFUSED: a skill file is not a reviewer report")
            if any(v.split()[0] == first for k, v in d["done"].items() if k != g["id"]):
                sys.exit("REFUSED: this report already closed another gate; each gate needs its own")
        if g.get("owner") and not re.search(r'["“”].{2,}["“”]', ev):
            sys.exit("REFUSED: owner gate needs the owner's own words in quotes")
        if g.get("prompt"):
            e = prompts.verify(run, g["prompt"], g.get("vertical", False) and not d.get("long"))
            if e:
                sys.exit("REFUSED: " + e)
            d.setdefault("logs", {})[g["prompt"]] = digest(run, g["prompt"])
        d["done"][g["id"]] = ev
    elif cmd == "waive":
        if kind != "episode" or g["id"] == "C1" or any(g.get(k) for k in ("reviewer", "owner", "prompt", "noskip", "size", "file")):
            sys.exit("REFUSED: setup, test, preflight, prompt, render, reviewer and owner gates cannot be waived")
        if not (re.search(r'["“”].{2,}["“”]', a[4]) and re.search(r"\d{4}-\d{2}-\d{2}", a[4])):
            sys.exit("REFUSED: a waiver is the owner's words in quotes, with the date YYYY-MM-DD")
        d["waived"][g["id"]] = a[4]
    json.dump(d, open(os.path.join(run, "lockstep.json"), "w"), indent=1, ensure_ascii=False)
    if cmd == "next":
        for x in gates:
            if is_open(d, x):
                print("NEXT: %s [%s] %s" % (x["id"], x["place"], x["what"])); return
        print("all gates done")
    elif cmd == "table":
        print("| Gate | Status | What |\n|---|---|---|")
        for x in gates:
            s = "done" if x["id"] in d["done"] else "WAIVED" if x["id"] in d["waived"] else "waiting"
            print("| %s | %s | %s |" % (x["id"], s, x["what"][:90]))
    else:
        print(cmd, "ok")

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    main(sys.argv[1:])
