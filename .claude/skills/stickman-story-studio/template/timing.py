# python3 timing.py voice.wav script.txt --out work  -> work/words.json + work/phrases.json (frames at 30 fps)
import sys, json, re, os
from faster_whisper import WhisperModel
wav, scr = sys.argv[1], sys.argv[2]; out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "work"
os.makedirs(out, exist_ok=True)
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(wav, word_timestamps=True, language="en", beam_size=5)
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump(words, open(f"{out}/words.json", "w"), indent=0)
# split script into sentences and map onto recognised words in order (fuzzy by count of tokens)
text = open(scr).read()
sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.replace("\n", " ")) if s.strip()]
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("-", " "))
wi = 0; phrases = []
for s in sents:
    n = len(tok(s)); a = words[min(wi, len(words) - 1)]; b = words[min(wi + n - 1, len(words) - 1)]
    phrases.append({"text": s, "s": a["s"], "e": b["e"], "f0": round(a["s"] * 30), "f1": round(b["e"] * 30)}); wi += n
json.dump(phrases, open(f"{out}/phrases.json", "w"), indent=1)
print(len(words), "words;", len(phrases), "phrases")
for p in phrases: print(f'{p["f0"]:5d}-{p["f1"]:5d}  {p["text"]}')
