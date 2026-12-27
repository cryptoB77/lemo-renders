#!/usr/bin/env python3
"""Lockstep gate log for the ricks-clips skill. Refuses the next gate while an earlier one is open.
Run with `python3 -I`. Standard library only.

  lockstep.py init      RUN                          start a run: writes RUN.lockstep.json in the current folder
  lockstep.py carry     RUN W8 prompt.txt | RUN C13 HANDBACK.md   gates done in an earlier chat
  lockstep.py check     RUN GATE                     exit 1 and list the open earlier gates (clear = exit 0)
  lockstep.py mark      RUN GATE --evidence TEXT     record evidence for a gate (refused while earlier gates are open)
  lockstep.py waive     RUN GATE "owner words, date" owner-approved deviation (his own words in quotes)
  lockstep.py preflight RUN                          print the next open gate and what place it belongs to
  lockstep.py table     RUN                          print the checklist table (done / waiting / waived)

Evidence rules:
  * a text that looks like a file path must exist and not be empty (a file name that does not exist is not evidence);
  * a gate marked "reviewer" needs an existing non-empty report file;
  * a gate marked "owner" needs the owner's own words in quotes ("...").
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = os.path.join(HERE, "..", "lockstep", "ricks-clips.steps.json")


def load_steps():
    with open(STEPS, encoding="utf-8") as f:
        return json.load(f)["gates"]


def path_of(run):
    return run + ".lockstep.json"


def load(run):
    p = path_of(run)
    if not os.path.exists(p):
        sys.exit("no run '%s': run init first" % run)
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save(run, d):
    with open(path_of(run), "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)


def looks_like_path(text):
    t = text.strip()
    if " " in t or len(t) > 200:
        return False
    return "/" in t or re.search(r"\.[A-Za-z0-9]{1,5}$", t) is not None


def file_ok(p):
    return os.path.isfile(p) and os.path.getsize(p) > 0


def open_before(d, gates, gate_id):
    ids = [g["id"] for g in gates]
    if gate_id not in ids:
        sys.exit("unknown gate '%s'" % gate_id)
    i = ids.index(gate_id)
    return [g for g in ids[:i] if g not in d["done"] and g not in d["waived"]]


def main(argv):
    if not argv:
        sys.exit(__doc__)
    gates = load_steps()
    by_id = {g["id"]: g for g in gates}
    cmd = argv[0]
    if cmd == "init":
        run = argv[1]
        if os.path.exists(path_of(run)) and "--force" not in argv:
            sys.exit("REFUSED: run '%s' already exists (progress would be lost). Use --force only if the owner wants a restart." % run)
        save(run, {"done": {}, "waived": {}})
        print("run started:", run)
    elif cmd == "carry":
        run, through, ev = argv[1], argv[2], argv[3]
        d = load(run)
        txt = ""
        if file_ok(ev):
            with open(ev, encoding="utf-8") as f:
                txt = f.read()
        if through == "W8":
            go = re.search(r"(?m)^OWNER GO\s*:\s*([\"“][^<>\n]{3,}[\"”])\s*$", txt)
            if "Use the ricks-clips skill, CLAUDE CODE part" not in txt or not go:
                sys.exit("REFUSED: carry W8 needs the saved hand-off prompt file with the owner's words on its OWNER GO line")
            note = "carried in: OWNER GO " + go.group(1)
        elif through == "C13":
            if os.path.basename(ev) != "HANDBACK.md" or "# HANDBACK:" not in txt or "with the ricks-clips skill" not in txt:
                sys.exit("REFUSED: carry C13 needs this skill's HANDBACK.md (written by handoff.py back)")
            note = "carried in: " + ev
        else:
            sys.exit("REFUSED: carry only through W8 or C13")
        for g in gates:
            if g["id"] not in d["done"] and g["id"] not in d["waived"]:
                d["done"][g["id"]] = note
            if g["id"] == through:
                break
        save(run, d)
        print("gates carried through", through)
    elif cmd == "check":
        d = load(argv[1])
        m = open_before(d, gates, argv[2])
        if m:
            print("BLOCKED, open gates:", ", ".join(m))
            sys.exit(1)
        print("clear to start", argv[2])
    elif cmd == "mark":
        run, gate = argv[1], argv[2]
        if "--evidence" not in argv:
            sys.exit("evidence required: --evidence TEXT")
        ev = argv[argv.index("--evidence") + 1].strip()
        d = load(run)
        m = open_before(d, gates, gate)
        if m:
            sys.exit("REFUSED: earlier gates open: " + ", ".join(m))
        g = by_id[gate]
        if not ev:
            sys.exit("REFUSED: empty evidence")
        report, said = ev, ev
        if g.get("reviewer"):
            m2 = re.match(r'^(.+?)\s+((?:owner:?\s*)?["“].*["”])$', ev) if g.get("owner") else None
            if g.get("owner") and not m2:
                sys.exit('REFUSED: %s needs both: the report file, then the owner\'s words in quotes, e.g. report.md "yes go"' % gate)
            if m2:
                report, said = m2.group(1), m2.group(2)
            if not (file_ok(report) and os.path.getsize(report) >= 150):
                sys.exit("REFUSED: %s is a reviewer gate: evidence must be an existing report file of at least 150 bytes" % gate)
        if g.get("reviewer"):
            root = os.path.realpath(os.path.join(HERE, ".."))
            if os.path.realpath(report).startswith(root + os.sep) and os.path.relpath(os.path.realpath(report), root).split(os.sep)[0] in ("SKILL.md", "MANIFEST.json", "references", "lockstep", "tools", "prompts", "templates", "channels", "assets", "scripts"):
                sys.exit("REFUSED: a skill file is not a reviewer report")
            with open(report, encoding="utf-8", errors="replace") as f:
                lines = [l.strip() for l in f if l.strip()]
            if not lines or lines[-1] != "VERDICT: PASS":
                sys.exit("REFUSED: %s: the report must end with the line VERDICT: PASS (fix the findings, have the reviewer re-check)" % gate)
        elif looks_like_path(ev) and not file_ok(ev):
            sys.exit("REFUSED: '%s' looks like a file but does not exist or is empty" % ev)
        if g.get("owner") and not re.search(r"[\"“”].{3,}[\"“”]", said):
            sys.exit("REFUSED: %s is an owner gate: put the owner's own words in quotes" % gate)
        d["done"][gate] = ev
        save(run, d)
        print(gate, "recorded")
    elif cmd == "waive":
        run, gate, words = argv[1], argv[2], argv[3]
        if gate not in by_id:
            sys.exit("unknown gate")
        if gate == "C10H":
            sys.exit("REFUSED: the half-size approval cannot be waived")
        if not re.search(r"[\"“”].{3,}[\"“”]", words):
            sys.exit("REFUSED: a waiver is the owner's words in quotes, with the date")
        d = load(run)
        d["waived"][gate] = words
        save(run, d)
        print(gate, "waived (owner's words)")
    elif cmd == "preflight":
        d = load(argv[1])
        for g in gates:
            if g["id"] not in d["done"] and g["id"] not in d["waived"]:
                print("NEXT OPEN GATE: %s [%s] %s" % (g["id"], g["place"], g["what"]))
                left = [x["id"] for x in gates if x["id"] not in d["done"] and x["id"] not in d["waived"]]
                print("open gates:", len(left), "of", len(gates))
                sys.exit(1)
        print("all gates done")
    elif cmd == "table":
        d = load(argv[1])
        print("| Gate | Where | What | Status | Evidence |\n|---|---|---|---|---|")
        for g in gates:
            gid = g["id"]
            if gid in d["done"]:
                s, ev = "done", d["done"][gid]
            elif gid in d["waived"]:
                s, ev = "WAIVED (owner)", d["waived"][gid]
            else:
                s, ev = "waiting", ""
            short = g["what"] if len(g["what"]) < 110 else g["what"][:107] + "..."
            print("| %s | %s | %s | %s | %s |" % (gid, g["place"], short, s, ev))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
