#!/usr/bin/env python3
"""Exact-wording tool. Run with `python3 -I`.
  prompts.py show P2
  prompts.py use P2 --run runs/ep01 [--fill "squirrel=fox cub" ...] [--vertical]
  prompts.py verify P2 --run runs/ep01
Only two changes are possible: filling a [bracket], and --vertical on P6 (1920 by 1080 -> 1080 by 1920).
"""
import hashlib, json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "prompts")
SWAP = ("1920 by 1080", "1080 by 1920")

def template(pid):
    man = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    if pid not in man:
        sys.exit("unknown prompt " + pid)
    text = open(os.path.join(ROOT, pid + ".txt"), encoding="utf-8").read()
    if hashlib.sha256(text.encode()).hexdigest() != man[pid]["sha256"]:
        sys.exit("REFUSED: %s was edited (hash differs from manifest)" % pid)
    return text

def build(pid, fills, vertical):
    text = template(pid)
    for k, v in fills.items():
        if "[%s]" % k not in text:
            sys.exit("no [%s] in %s" % (k, pid))
        if not re.fullmatch(r"[A-Za-z0-9' -]{1,40}", v) or not v.strip():
            sys.exit("REFUSED: bad fill for [%s]: one short phrase only" % k)
        text = text.replace("[%s]" % k, v)
    if pid in ("P8", "P9"):
        left = re.findall(r"\[([^\]]+)\]", text)
        # the series title "[animal]" in P8 is part of the wording and may stay
        if pid == "P9" and left or pid == "P8" and "number" in left:
            sys.exit("REFUSED: fill these brackets: %s" % left)
    elif pid == "P2":
        text = re.sub(r"\[([^\]]+)\]", r"\1", text)  # unfilled brackets keep the guide's own words
    if vertical:
        if pid != "P6":
            sys.exit("--vertical is only for P6")
        text = text.replace(*SWAP)
    return text

def paths(run, pid):
    d = os.path.join(run, "prompts")
    return os.path.join(d, pid + ".txt"), os.path.join(d, pid + ".json")

def verify(run, pid, need_vertical=False):
    out, meta = paths(run, pid)
    if not (os.path.isfile(out) and os.path.isfile(meta)):
        return "no prompt log for %s in %s" % (pid, run)
    m = json.load(open(meta, encoding="utf-8"))
    if need_vertical and not m["vertical"]:
        return "%s must be run with --vertical for a Short" % pid
    if open(out, encoding="utf-8").read() != build(pid, m["fills"], m["vertical"]):
        return "%s log does not match the exact wording" % pid
    return ""

def main(a):
    if len(a) >= 2 and a[0] == "show":
        print(template(a[1]), end=""); return
    if len(a) < 4 or "--run" not in a:
        sys.exit(__doc__)
    cmd, pid, run = a[0], a[1], a[a.index("--run") + 1]
    if cmd == "verify":
        e = verify(run, pid)
        sys.exit(e) if e else print(pid, "exact")
        return
    fills = dict(a[i + 1].split("=", 1) for i, x in enumerate(a) if x == "--fill")
    vertical = "--vertical" in a
    text = build(pid, fills, vertical)
    out, meta = paths(run, pid)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(text)
    json.dump({"fills": fills, "vertical": vertical}, open(meta, "w"))
    print("=== EXECUTE THIS NOW, EXACTLY AS WRITTEN (%s) ===" % pid)
    print(text, end="")
    if fills:
        print("\nBRACKET FILLS (show these to the owner):", fills)

if __name__ == "__main__":
    main(sys.argv[1:])
