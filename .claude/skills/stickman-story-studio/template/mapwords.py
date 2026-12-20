import json, re
src = json.load(open("work/words_src.json")); src = src.get("words", src) if isinstance(src, dict) else src
src = [w for w in src if w.get("type", "word") == "word"]
tm = json.load(open("work/timemap.json")); M = tm["map"]; T = tm["tempo"]
def mp(t):
    for i in range(0, len(M), 2):
        a, oa = M[i]; b, ob = M[i + 1]
        if t <= b: return (oa + max(0, t - a)) / T
    return M[-1][1] / T
W = [{"w": w["text"], "s": round(mp(w["start"]), 3), "e": round(mp(w["end"]), 3), "f": round(mp(w["start"]) * 30)} for w in src]
json.dump(W, open("work/words.json", "w"), indent=0)
text = open("script.txt").read()
sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.replace("\n", " ")) if s.strip()]
wi = 0; P = []
for s in sents:
    n = len(s.split()); a, b = W[wi], W[wi + n - 1]
    P.append({"text": s, "f0": round(a["s"] * 30), "f1": round(b["e"] * 30)}); wi += n
json.dump(P, open("work/phrases.json", "w"), indent=1)
print("words", len(W), "end", W[-1]["e"])
for p in P: print(f'{p["f0"]:5d}-{p["f1"]:5d}  {p["text"]}')
