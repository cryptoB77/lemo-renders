#!/usr/bin/env python3
"""Gate log for in-the-eyes-of. Run with `python3 -I`.
  lockstep.py KIND init|table|next RUN            KIND = setup | episode
  lockstep.py KIND mark RUN GATE --evidence TEXT
  lockstep.py KIND waive RUN GATE '"owner words", date'
RUN is a folder, for example animal-pov/runs/ep01. An episode run needs the setup run beside it (runs/setup)
to be complete before gate C1.
"""
import json, os, re, sys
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

def main(a):
    if len(a) < 3 or a[0] not in ("setup", "episode"):
        sys.exit(__doc__)
    kind, cmd, run = a[:3]
    gates = steps(kind)
    if cmd == "init":
        os.makedirs(run, exist_ok=True)
        if os.path.exists(os.path.join(run, "lockstep.json")):
            sys.exit("REFUSED: run already exists")
        d = {"kind": kind, "done": {}, "waived": {}}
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
    if cmd == "mark":
        before = [x["id"] for x in gates[:ids.index(g["id"])] if is_open(d, x)]
        if before:
            sys.exit("REFUSED: earlier gates open: " + ", ".join(before))
        if kind == "episode" and g["id"] == "C1":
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
        if g.get("reviewer"):
            lines = [l.strip() for l in open(first, encoding="utf-8").read().splitlines() if l.strip()] if isfile else []
            if not lines or lines[-1] != "VERDICT: PASS":
                sys.exit("REFUSED: reviewer report must END with the line VERDICT: PASS")
            if any(v.split()[0] == first for k, v in d["done"].items() if k != g["id"]):
                sys.exit("REFUSED: this report already closed another gate; each gate needs its own")
        if g.get("owner") and not re.search(r'["“”].{2,}["“”]', ev):
            sys.exit("REFUSED: owner gate needs the owner's own words in quotes")
        if g.get("prompt"):
            e = prompts.verify(run, g["prompt"], g.get("vertical", False))
            if e:
                sys.exit("REFUSED: " + e)
        d["done"][g["id"]] = ev
    elif cmd == "waive":
        if kind == "setup" or g.get("reviewer") or g.get("owner") or g["id"] == "C1":
            sys.exit("REFUSED: setup, preflight, reviewer and owner gates cannot be waived")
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
