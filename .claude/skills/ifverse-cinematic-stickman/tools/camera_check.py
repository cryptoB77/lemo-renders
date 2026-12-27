#!/usr/bin/env python3
"""camera_check.py views.json : the measured Ifverse camera style as PASS/FAIL (python3 -I).
views.json = {"duration": 27.0, "views": [{"t": 0, "join": "cut|fade|snap|fly", "push": 1.7, "type": "wide"}, ...]}
push = zoom change in % a second (0 = locked, negative = pull-out); a snap or fly view is a travelling move."""
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); V = d["views"]; dur = d["duration"]; fails = 0
def r(ok, msg):
    global fails; fails += not ok; print(("PASS " if ok else "FAIL ") + msg)
L = [(V[i + 1]["t"] if i + 1 < len(V) else dur) - v["t"] for i, v in enumerate(V)]
joins = [v["join"] for v in V[1:]]; hard = sum(j in ("cut", "snap") for j in joins) / max(1, len(joins))
travel = [v["join"] in ("snap", "fly") for v in V]
r(hard >= .8, f"hard cuts {hard:.0%} of joins (at least 80 %)")
r(1.4 <= sum(L) / len(L) <= 3.2, f"average view {sum(L)/len(L):.2f} s (1.4-3.2)")
r(max(L) <= 6, f"longest view {max(L):.2f} s (at most 6)")
locked = sum(v["push"] == 0 for v in V) / len(V)
r(locked >= .5, f"locked views {locked:.0%} (at least half)")
r(all(abs(v["push"]) <= 4 for v in V), "every push or pull is 4 % a second or less")
r(sum(v["push"] < 0 for v in V) <= max(1, len(V) // 8), "pull-outs are rare (at most 1 in 8)")
r(sum(travel) <= max(1, round(7 * dur / 60)), f"travelling moves {sum(travel)} (at most 7 a minute, the accepted clip)")
r(not any(a and b and c for a, b, c in zip(travel, travel[1:], travel[2:])), "no three travelling moves in a row")
r(len({v.get("type") for v in V}) >= min(8, len(V)), f"shot types {len({v.get('type') for v in V})} (at least 8 where there are 8 views)")
print(f"\n{'FAIL' if fails else 'PASS'}: {fails} fail"); sys.exit(1 if fails else 0)
