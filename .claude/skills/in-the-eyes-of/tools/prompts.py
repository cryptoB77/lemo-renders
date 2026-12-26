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
# Hashes live in the code too, so editing a prompt file plus manifest.json is not enough.
HASHES = {
 "P1": "bd5e20b36adad39eea30c3cbcfe971124d4683d9f64b88200e546f26101aeb3e",
 "P2": "f588c291aedbabfc0eb6f63ab39df544e071a793346dfb254491c86899d70f47",
 "P3": "fc300a44d429ddae8068cecfcc690095d019adcf1a9de18d32b9d2c4333cd464",
 "P4": "c41b7e7d69e1faffd44999bdb2517b077699514e1cd6549fada93e881a0cee88",
 "P5": "3b673f7d54af403a3120ea30e30e3aa5270cc87b01f990275251fa89a5f5b4cb",
 "P6": "f89575cc0a3f4eb528c7da49365d61233f0b9dafd97de291ed0eeb8e43226064",
 "P7": "907896565306bbf54c22472f0112016f7b5e6d3fe439f0d365fb4644d46940f0",
 "P8": "b21765548ac7009d8fb64d93de6197c6ed92bbedc157a85ce6459317e5724d13",
 "P9": "af561169fb83faa6aa2cca128af9f53b3a715ee3a03e4bce43ca31ce9b463fad"
}

def template(pid):
    if pid not in HASHES:
        sys.exit("unknown prompt " + pid)
    text = open(os.path.join(ROOT, pid + ".txt"), encoding="utf-8").read()
    if hashlib.sha256(text.encode()).hexdigest() != HASHES[pid]:
        sys.exit("REFUSED: %s was edited (hash differs)" % pid)
    return text

def build(pid, fills, vertical):
    text = template(pid)
    for k, v in fills.items():
        if pid == "P8" and k != "number":
            sys.exit("REFUSED: only [number] is filled in P8")
        if len(v.split()) > 6:
            sys.exit("REFUSED: a fill is a short name, at most 6 words")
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
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lockstep
    g = lockstep.next_gate(run)
    if not g or g.get("prompt") != pid:
        sys.exit("REFUSED: %s can only be used when its own gate is the next open one (next: %s)" % (pid, g["id"] if g else "none"))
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
