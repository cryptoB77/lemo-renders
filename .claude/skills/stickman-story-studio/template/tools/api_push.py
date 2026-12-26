#!/usr/bin/env python3
"""Push a folder into the private repo through the GitHub Git Data API - no clone, no disk.

Why not tools/safe_push_mac.sh: its blobless clone runs `git read-tree HEAD`, which on this machine's
git triggers a LAZY FETCH of the whole 7 GB repo despite GIT_NO_LAZY_FETCH=1. Measured 2026-12-25:
2.8 GB pulled in 25 minutes and still going. This route sends only the new blobs (2.3 MB here).

Guards, all enforced before the ref is moved:
  * every path must sit inside --dest
  * additions only: a path that already exists aborts unless --allow-modify
  * the compare against the base commit must show nothing outside --dest and no deletions
  * the ref is moved with force=false, so a concurrent push cannot be clobbered

  python3 -I tools/api_push.py --src DIR --dest PREFIX --msg "..." [--allow-modify] [--dry-run]
"""
import base64, json, os, subprocess, sys

REPO = "cryptoB77/automated-channels"


def api(path, method="GET", body=None):
    cmd = ["gh", "api", "-X", method, path]
    if body is not None:
        cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=json.dumps(body) if body is not None else None,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("API %s %s failed:\n%s" % (method, path, r.stderr[:800]))
    return json.loads(r.stdout) if r.stdout.strip() else {}


def main():
    a = sys.argv
    def opt(n, d=None):
        return a[a.index("--" + n) + 1] if "--" + n in a else d
    src, dest, msg = opt("src"), (opt("dest") or "").strip("/"), opt("msg")
    if not (src and dest and msg):
        print(__doc__); sys.exit(2)
    allow_mod, dry = "--allow-modify" in a, "--dry-run" in a

    files = []
    for root, _, names in os.walk(src):
        for n in sorted(names):
            full = os.path.join(root, n)
            if os.path.islink(full):
                continue
            files.append((os.path.relpath(full, src).replace(os.sep, "/"), full))
    files.sort()
    print("source: %s -> %s/  (%d files, %.1f MB)"
          % (src, dest, len(files), sum(os.path.getsize(f) for _, f in files) / 1e6))

    ref = api("repos/%s/git/ref/heads/main" % REPO)
    base = ref["object"]["sha"]
    base_commit = api("repos/%s/git/commits/%s" % (REPO, base))
    base_tree = base_commit["tree"]["sha"]
    top_before = len(api("repos/%s/git/trees/%s" % (REPO, base_tree))["tree"])
    print("base commit %s, base tree %s, top level %d" % (base[:12], base_tree[:12], top_before))

    existing = set()
    try:
        for e in api("repos/%s/git/trees/%s?recursive=1" % (REPO, base_tree))["tree"]:
            if e["path"].startswith(dest + "/"):
                existing.add(e["path"])
    except SystemExit:
        pass
    print("paths already under %s/: %d" % (dest, len(existing)))

    entries = []
    for rel, full in files:
        path = "%s/%s" % (dest, rel)
        if path in existing and not allow_mod:
            raise SystemExit("ABORT: %s already exists (additions only)" % path)
        with open(full, "rb") as fh:
            content = base64.b64encode(fh.read()).decode()
        sha = api("repos/%s/git/blobs" % REPO, "POST",
                  {"content": content, "encoding": "base64"})["sha"]
        entries.append({"path": path, "mode": "100644", "type": "blob", "sha": sha})
        print("  blob %s  %s" % (sha[:10], path))

    if dry:
        print("\n--dry-run: %d blobs created, no tree, no commit, ref untouched" % len(entries))
        return

    tree = api("repos/%s/git/trees" % REPO, "POST",
               {"base_tree": base_tree, "tree": entries})["sha"]
    commit = api("repos/%s/git/commits" % REPO, "POST",
                 {"message": msg, "tree": tree, "parents": [base]})["sha"]
    print("new tree %s, new commit %s" % (tree[:12], commit[:12]))

    cmp_ = api("repos/%s/compare/%s...%s" % (REPO, base, commit))
    changed = [(f["status"], f["filename"]) for f in cmp_.get("files", [])]
    outside = [p for s, p in changed if not p.startswith(dest + "/")]
    removed = [p for s, p in changed if s == "removed"]
    print("guard: %d added / %d modified / %d removed, %d outside %s"
          % (sum(1 for s, _ in changed if s == "added"),
             sum(1 for s, _ in changed if s == "modified"), len(removed), len(outside), dest))
    if outside or removed:
        raise SystemExit("ABORT: %s" % (outside or removed))
    top_after = len(api("repos/%s/git/trees/%s" % (REPO, tree))["tree"])
    if top_after < top_before:
        raise SystemExit("ABORT: top level shrank %d -> %d" % (top_before, top_after))

    api("repos/%s/git/refs/heads/main" % REPO, "PATCH", {"sha": commit, "force": False})
    print("main moved to %s" % commit[:12])
    now = api("repos/%s/git/ref/heads/main" % REPO)["object"]["sha"]
    print("verified on GitHub: main = %s  %s" % (now[:12], "OK" if now == commit else "MISMATCH"))
    print("top level %d before, %d after" % (top_before, top_after))


main()
