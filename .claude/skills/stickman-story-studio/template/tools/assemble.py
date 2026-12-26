#!/usr/bin/env python3
"""Splice tools/mkstory.py's output into web/story.js between `export const SHOTS = [` and its `];`.

The v2 round spliced the block by hand, which is why nobody could re-generate it after a fix. Run:
    python3 -I tools/assemble.py            # rewrites web/story.js in place
    python3 -I tools/assemble.py --check    # prints how many shot lines would change, writes nothing
Everything outside the SHOTS block (the painter helpers, camAt, frame) is left untouched.
"""
import io, os, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORY = os.path.join(HERE, "web", "story.js")
OPEN = "export const SHOTS = ["

def main():
    src = open(STORY).read()
    i = src.index(OPEN) + len(OPEN)
    j = src.index("\n];", i)
    shots = subprocess.run([sys.executable, "-I", os.path.join(HERE, "tools", "mkstory.py")],
                           capture_output=True, text=True, cwd=HERE)
    if shots.returncode != 0:
        sys.stderr.write(shots.stderr)
        sys.exit(1)
    body = "\n" + shots.stdout.rstrip("\n")
    if "--check" in sys.argv:
        old = src[i:j].splitlines()
        new = body.splitlines()
        print("old %d lines, new %d lines" % (len(old), len(new)))
        print("changed lines: %d" % sum(1 for a, b in zip(old, new) if a != b))
        return
    out = src[:i] + body + src[j:]
    open(STORY, "w").write(out)
    n = body.count("\n  { a: ")
    print("assembled %d shots into web/story.js" % n)

main()
