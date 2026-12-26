#!/usr/bin/env python3
"""Lockstep gate log for one style skill. Refuses the next gate while an earlier one is open.
Run with `python3 -I`. Standard library only.

  lockstep.py init      RUN [--force]               start a run: writes RUN.lockstep.json in the current folder (refuses to overwrite)
  lockstep.py carry     RUN THROUGH EVIDENCE         mark every gate up to THROUGH as carried in from an earlier chat.
                                                     THROUGH=W8 (Claude Code start): EVIDENCE is the saved hand-off prompt file (its OWNER GO line is read).
                                                     THROUGH=C13 (web chat after): EVIDENCE is this skill's HANDBACK.md.
  lockstep.py check     RUN GATE                     exit 1 and list the open earlier gates (clear = exit 0)
  lockstep.py mark      RUN GATE --evidence TEXT     record evidence for a gate (refused while earlier gates are open)
  lockstep.py waive     RUN GATE "owner words, date" owner-approved deviation (his own words in quotes)
  lockstep.py preflight RUN                          print the next open gate and where it belongs
  lockstep.py table     RUN                          print the checklist table (done / waiting / waived)

Evidence rules:
  * a text that looks like a file name (ends in .ext, with or without spaces) must exist and not be empty;
  * a gate marked "reviewer" needs a report file of at least 150 bytes from a separate reviewer, ending with the line VERDICT: PASS;
  * a gate marked "owner" needs the owner's own words in quotes ("...").
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_steps():
    files = sorted(glob.glob(os.path.join(HERE, "..", "lockstep", "*.steps.json")))
    if not files:
        sys.exit("no lockstep/*.steps.json next to tools/")
    with open(files[0], encoding="utf-8") as f:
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
    if len(t) > 200 or "\n" in t:
        return False
    return re.search(r"\.[A-Za-z0-9]{1,5}$", t) is not None or (t.startswith(("/", "./", "~")) and " " not in t)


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
        if through not in ("W8", "C13"):
            sys.exit("REFUSED: carry only through W8 or C13")
        skill = os.path.basename(glob.glob(os.path.join(HERE, "..", "lockstep", "*.steps.json"))[0])[:-len(".steps.json")]
        if through == "W8":
            txt = ""
            if file_ok(ev):
                with open(ev, encoding="utf-8") as f:
                    txt = f.read()
            if "Use the %s skill, CLAUDE CODE part" % skill not in txt:
                sys.exit("REFUSED: carry W8 needs this skill's saved hand-off prompt file")
            go = re.search(r"(?m)^OWNER GO\s*:\s*([\"“].{3,}[\"”])", txt)
            ev = "OWNER GO: " + go.group(1) if go else ""
            if not re.search(r"[\"“].{3,}[\"”]", ev) or re.search(r"(?i)same words as|owner's own words|<the ", ev):
                sys.exit("REFUSED: carrying the web gates needs the owner's go: pass the saved hand-off prompt file (its OWNER GO line)")
        if through == "C13":
            txt = ""
            if os.path.basename(ev) == "HANDBACK.md" and file_ok(ev):
                with open(ev, encoding="utf-8") as f:
                    txt = f.read()
            if "# HANDBACK:" not in txt or "with the %s skill" % skill not in txt:
                sys.exit("REFUSED: carrying the code gates needs this skill's HANDBACK.md (written by handoff.py back)")
        for g in gates:
            if g["id"] not in d["done"] and g["id"] not in d["waived"]:
                d["done"][g["id"]] = "carried in: " + ev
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
        if g.get("reviewer") and not (file_ok(ev) and os.path.getsize(ev) >= 150):
            sys.exit("REFUSED: %s is a reviewer gate: evidence must be an existing report file of at least 150 bytes" % gate)
        if g.get("reviewer"):
            root = os.path.realpath(os.path.join(HERE, ".."))
            own = ["MANIFEST.json"]
            if file_ok(os.path.join(root, "MANIFEST.json")):
                with open(os.path.join(root, "MANIFEST.json"), encoding="utf-8") as f:
                    own += [x["path"] if isinstance(x, dict) else x for x in json.load(f)["files"]]
            if os.path.realpath(ev) in [os.path.realpath(os.path.join(root, x)) for x in own]:
                sys.exit("REFUSED: a skill file is not a reviewer report")
            with open(ev, encoding="utf-8", errors="replace") as f:
                verdicts = re.findall(r"(?m)^VERDICT: (PASS|FAIL)\s*$", f.read())
            if not verdicts or verdicts[-1] != "PASS":
                sys.exit("REFUSED: %s: the report must end with the line VERDICT: PASS (fix the findings, have the reviewer re-check)" % gate)
        if gate in ("C4S", "C8S") and not file_ok(ev):
            sys.exit("REFUSED: %s needs the saved file as evidence" % gate)
        if looks_like_path(ev) and not file_ok(ev):
            sys.exit("REFUSED: '%s' looks like a file but does not exist or is empty" % ev)
        if g.get("owner") and not re.search(r"[\"“”].{3,}[\"“”]", ev):
            sys.exit("REFUSED: %s is an owner gate: put the owner's own words in quotes" % gate)
        d["done"][gate] = ev
        save(run, d)
        print(gate, "recorded")
    elif cmd == "waive":
        run, gate, words = argv[1], argv[2], argv[3]
        if gate not in by_id:
            sys.exit("unknown gate")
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
    try:
        main(sys.argv[1:])
    except (IndexError, KeyError, ValueError, OSError, json.JSONDecodeError) as e:
        sys.exit("ERROR: bad arguments or unreadable file (%s: %s). Run with no arguments for usage." % (type(e).__name__, e))
