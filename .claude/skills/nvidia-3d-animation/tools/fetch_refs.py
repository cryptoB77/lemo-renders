#!/usr/bin/env python3
"""fetch_refs.py: get reference photos and logos from Wikimedia Commons (free licences only), so the owner never supplies
material. Saves <name>_1.jpg ... and appends one credits line per file to <out>/photo_credits.txt.
Usage: python3 -I fetch_refs.py <out_dir> "<search words>" <name> [count=2] [--logo]
  photo: python3 -I fetch_refs.py in "Jensen Huang" p_jensen 2
  logo:  python3 -I fetch_refs.py in "NVIDIA logo" logo_nvidia 1 --logo   (original SVG or PNG; the engine draws SVG directly)
Needs commons.wikimedia.org + upload.wikimedia.org allowed. Commons rate-limits bursts (HTTP 429): it waits and retries.
Photos: min 600 px, licence CC0 / PD / CC BY / CC BY-SA / GODL only (never NC or ND). LOOK at every file before use:
search hits can be the wrong person. Photos are drawing references only; they never appear in the video."""
import json, os, re, sys, time, urllib.parse, urllib.request
args = [a for a in sys.argv[1:] if not a.startswith("--")]; LOGO = "--logo" in sys.argv
out, q, name = args[0], args[1], args[2]; n = int(args[3]) if len(args) > 3 else 2
os.makedirs(out, exist_ok=True); UA = {"User-Agent": "ReferenceFetcher/1.0 (low volume, one-off)"}
OK = ("cc0", "public domain", "pd", "cc by", "cc-by", "godl", "attribution")
def get(url, tries=5):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except Exception as e:
            if "429" in str(e) or "503" in str(e): time.sleep(60 * (i + 1)); continue
            raise
    raise SystemExit("Commons kept refusing (rate limit): wait a few minutes and run again")
api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search",
      "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 30, "prop": "imageinfo",
      "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1200 if LOGO else 1600})
pages = list(json.loads(get(api)).get("query", {}).get("pages", {}).values())
qw = [w for w in re.findall(r"[a-z0-9]+", q.lower()) if w != "logo"]
def rank(p):   # closest title first: all query words, then fewest extra words, then search order
    tw = re.findall(r"[a-z0-9]+", p["title"].lower().replace("file:", ""))[:-1]
    return (-sum(w in tw for w in qw), len([w for w in tw if w not in qw and w != "logo"]), p.get("index", 99))
pages.sort(key=rank)
got = 0; cred = open(os.path.join(out, "photo_credits.txt"), "a")
for p in pages:
    ii = (p.get("imageinfo") or [{}])[0]; m = ii.get("extmetadata", {})
    lic = (m.get("LicenseShortName", {}).get("value") or "").lower(); mime = ii.get("mime", "")
    if LOGO:
        if mime not in ("image/svg+xml", "image/png"): continue   # trademarks: often PD-textlogo, used as news reference only
    else:
        if re.search(r"\bnc\b|\bnd\b|fair use", lic) or not any(o in lic for o in OK): continue
        if mime not in ("image/jpeg", "image/png") or min(ii.get("width", 0), ii.get("height", 0)) < 600: continue
    if LOGO:   # originals only: SVG thumbnails come from thumb.wikimedia.org, which is not allowed; the engine draws SVG
        url = ii.get("url"); ext = ".svg" if mime == "image/svg+xml" else ".png"
    else:
        url = ii.get("thumburl") or ii.get("url"); ext = ".png" if mime == "image/png" else ".jpg"
    if "upload.wikimedia.org" not in url: continue
    got += 1; fn = os.path.join(out, f"{name}_{got}{ext}" if n > 1 else f"{name}{ext}")
    data = get(url); open(fn, "wb").write(data); time.sleep(3)
    artist = re.sub("<[^>]+>", "", (m.get("Artist", {}).get("value") or "unknown")).replace("\n", " ").strip()[:120]
    line = f"{os.path.basename(fn)}: {p['title']} | {artist} | {m.get('LicenseShortName', {}).get('value')} | {ii.get('descriptionurl', '')}"
    cred.write(line + "\n"); print(line)
    if got >= n: break
if got == 0: print(f"NOTHING usable for '{q}': try other words; if still nothing, draw from a description and FLAG the skipped portrait/logo in the report")
