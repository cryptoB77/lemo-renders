#!/usr/bin/env python3
"""Motion design gate: one job folder, one log, no step skipped, prompts used word for word.

  python3 -I motion_gate.py start  JOB PRESET "Job name"      PRESET = launch | trailer | 3d
  python3 -I motion_gate.py status JOB                        the checklist table (show it in every reply)
  python3 -I motion_gate.py prompt P01                        prints the exact prompt
  python3 -I motion_gate.py used   JOB P01 [--swap "old=>new"] [--price "$1.20" --quote "owner's words"]
                                   proves JOB/prompts-used/P01.txt is the prompt, word for word. That file holds the
                                   prompt and nothing else, except lines at the top that start with FILES:
                                   Paid prompts (P08 P10 P10b P11) need --price and --quote, BEFORE anything is generated.
  python3 -I motion_gate.py refs   JOB                        checks JOB/refs/refs.json
  python3 -I motion_gate.py mark   JOB STEP --evidence FILE [--evidence FILE ...] [--quote "owner's words"]
  python3 -I motion_gate.py film   JOB FILE                   prints the film's fingerprint for the reviewer's report
  python3 -I motion_gate.py verify                            the prompt files are unchanged
  python3 -I motion_gate.py selftest

A step cannot be marked, and its prompts cannot be proven, while an earlier step is open. Marking a closed step again
reopens every step after it. From M3 to M10 the evidence is real files, never the same one for two steps (pictures for
stills and rooms, a new video for every render).
M9 takes TWO files: the written checks and the finished film. The reviewer's report (M10) names that film's fingerprint and
ends with VERDICT: PASS. M11 takes the same film. After a FAIL: fix, mark M9 again with the new film, review again.
Running P13 (a revision) reopens M9 to M12.

refs.json: [{"site":"pinterest|behance|dribbble|youtube","url":"the item's own page","project":"name","shot":"refs/x.png",
             "take":{"typography":"what to learn","composition":"","animation":"","visual style":""}}]
             at least one heading per reference; all four must be covered across the board.
"""
import datetime, hashlib, json, os, re, sys, tempfile

PIN = "ff8f052f3e6eae318011980e8bd17e144333f69b03b95ae91db20d415ccfcb98"   # sha256 of prompts/MANIFEST.json
HERE = os.path.dirname(os.path.abspath(__file__))
PROMPTS = os.path.join(HERE, "..", "prompts")
CATS = ["typography", "composition", "animation", "visual style"]
SITES = {"pinterest": r"^https://([a-z]{2,3}\.|www\.)?pinterest\.(com|co\.uk|com\.au|[a-z]{2})/pin/[\w-]+",
         "behance": r"^https://(www\.)?behance\.net/gallery/\d+", "dribbble": r"^https://(www\.)?dribbble\.com/shots/\d+",
         "youtube": r"^https://((www\.|m\.)?youtube\.com/(watch\?v=|shorts/)[\w-]{6,}|youtu\.be/[\w-]{6,})"}
NEED = {"launch": ["pinterest", "behance", "dribbble"], "3d": ["pinterest", "behance", "dribbble"],
        "trailer": ["pinterest", "behance", "dribbble", "youtube"]}
PER_SITE = 2       # OURS
PAID = ("P08", "P10", "P10b", "P11")
SAAS = "SaaS product launch video"
# the only words that may change, because the client's facts do
MAY = {"P01": ["30-second", SAAS], "P02": ["30-second", "product launch animation"], "P06": ["task counter", "completed task"],
       "P09": ["30-second"], "P10": ["premium tech product", "a desk, computer monitor, desk lamp, office chair, scattered documents, colorful sticky notes and a corkboard"],
       "P11": ["blue, white and orange"], "P13": ["[PASTE THE CLIENT'S MESSAGE]"]}
PIC, FILM = (".png", ".jpg", ".jpeg", ".webp"), (".mp4", ".mov", ".webm")
# what kind of file closes the step: any file, pictures (at least n), a film
KIND = {"M3": ("any", 1), "M9": ("final", 1), "M10": ("report", 1), "M11": ("deliver", 1),
        "launch": {"M4": ("pic", 6), "M5": ("film", 1), "M6": ("film", 1), "M8": ("film", 1)},
        "trailer": {"M4": ("any", 1), "M5": ("film", 3), "M6": ("film", 1), "M7": ("film", 1), "M8": ("film", 1)},
        "3d": {"M4": ("pic", 2), "M5": ("film", 1), "M6": ("film", 1), "M7": ("film", 1), "M8": ("film", 1)}}
NAMES = r"(?<![\w/.-])[\w./-]*[\w-]\.(md|txt|pdf|png|jpe?g|webp|mp4|mov|svg|json|html|docx|xlsx|zip)\b"

# id, what must exist, prompts that must be proven, owner's words needed
A = [("M0", "Job card: client goal, preset, length, size, fps, deadline, what is handed over, money cap, where it renders", [], False),
     ("M1", "Assets: brief, brand book, UI as SVG, logo SVG, fonts, music, each received or replaced by a named stand-in; licences noted", [], False),
     ("M2", "References: every site visited, four things noted, mood board made (refs gate passed)", [], True)]
Z = [("M9", "Render checks from motion-rules.md (and the preset's own checks) done on frames of the finished file", [], False),
     ("M10", "Independent reviewer watched the finished file against brief, storyboard and rules; every MUST-FIX fixed", [], False),
     ("M11", "Owner approved the final; delivered to the client in every size promised", [], True),
     ("M12", "Closed: revisions run with P13, portfolio permission asked in writing, references and lessons saved", [], False)]
STEPS = {
    "launch": A + [
        ("M3", "Key message and six-scene storyboard with exact frames that add up; no code yet", ["P01"], True),
        ("M4", "One still per scene, final layout and colours", [], True),
        ("M5", "First render: one component per scene, 1920x1080, 60 fps", ["P02"], False),
        ("M6", "Fix round, one problem per message, each looked at before and after: layout, cards, camera, counter", ["P03", "P04", "P05", "P06"], False),
        ("M8", "Music laid in first; sound effects on key moments", ["P09b"], False)] + Z,
    "trailer": A + [
        ("M3", "Storyboard with exact frames, cut to the music's marked hits", ["P01"], True),
        ("M4", "Trailer rules adapted to this game and saved as this job's own preset", ["P07"], False),
        ("M5", "Three cinematic shots: price in dollars approved, made from the client's character sheet and screenshots, checked for the same face and outfit", ["P08"], True),
        ("M6", "Edit to the beat: gameplay plus cinematic shots, every cut within 1 frame of a beat", ["P09"], False),
        ("M7", "Look at the render and fix layout, type, camera one problem at a time (P03 to P06 where they apply)", [], False),
        ("M8", "Sound effects placed and synced", ["P09b"], False)] + Z,
    "3d": A + [
        ("M3", "Storyboard with exact frames; the change from night to morning carries the story", ["P01"], True),
        ("M4", "Two rooms: night, then morning from the night image; price in dollars approved; they line up when flipped", ["P10", "P10b"], True),
        ("M5", "Transition with the two rooms as first and last frame; price in dollars approved", ["P11"], True),
        ("M6", "Interface as 3D parts, split in Figma first; build", ["P12", "P02"], False),
        ("M7", "Fix round, one problem per message: layout, cards, camera, counter", ["P03", "P04", "P05", "P06"], False),
        ("M8", "Music and sound effects placed and synced", ["P09b"], False)] + Z}


def norm(s):
    return re.sub(r"\s+", " ", s.replace("×", "x")).strip()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def manifest():
    p = os.path.join(PROMPTS, "MANIFEST.json")
    if sha(p) != PIN:
        sys.exit("REFUSED: the prompt list was changed. Reinstall the skill")
    return json.load(open(p, encoding="utf-8"))


def text(pid):
    m = manifest().get(pid)
    if not m:
        sys.exit(f"REFUSED: no prompt called {pid}")
    p = os.path.join(PROMPTS, m["file"])
    if sha(p) != m["sha256"]:
        sys.exit(f"REFUSED: {pid} was changed on disk. Reinstall the skill")
    return open(p, encoding="utf-8").read()


def verify():
    m = manifest()
    return [f"{k} was changed" for k, v in m.items() if sha(os.path.join(PROMPTS, v["file"])) != v["sha256"]], len(m)


def load(d):
    return json.load(open(os.path.join(d, "motion-log.json"), encoding="utf-8"))


def save(d, o):
    json.dump(o, open(os.path.join(d, "motion-log.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%MZ")


def start(d, preset, name):
    if preset not in STEPS:
        return [f"preset must be one of {', '.join(STEPS)}"]
    if os.path.exists(os.path.join(d, "motion-log.json")):
        return ["this job already has a log"]
    os.makedirs(os.path.join(d, "refs"), exist_ok=True)
    os.makedirs(os.path.join(d, "prompts-used"), exist_ok=True)
    save(d, {"job": name, "preset": preset, "started": now(), "steps": {}, "prompts": {}})
    return []


def path(d, e):
    return e if os.path.isabs(e) else os.path.join(d, e)


def is_pic(p):
    if not os.path.isfile(p) or os.path.getsize(p) < 2000:
        return False
    h = open(p, "rb").read(12)
    return h.startswith(b"\x89PNG") or h.startswith(b"\xff\xd8\xff") or (h[:4] == b"RIFF" and h[8:12] == b"WEBP")


def is_film(p):
    if not os.path.isfile(p) or os.path.getsize(p) < 20000 or not p.lower().endswith(FILM):
        return False
    h = open(p, "rb").read(12)
    return h[4:8] == b"ftyp" or h.startswith(b"\x1aE\xdf\xa3")


def last_film(log):
    """the film M10 must review: the one marked in M9"""
    return (log["steps"].get("M9") or {}).get("film")


def evidence(d, log, step, E):
    """returns (problems, film sha or None, file shas)"""
    kind, n = KIND.get(step) or KIND[log["preset"]].get(step) or ("note", 1)
    E = [e.strip() for e in E if e and e.strip()]
    if kind == "note":
        for e in E:
            if os.path.isfile(path(d, e)) and os.path.getsize(path(d, e)) > 0:
                return [], None, []
            if any(not os.path.isfile(path(d, m[0])) for m in re.finditer(NAMES, e, re.I)):
                return ["the note names a file that does not exist"], None, []
            if len(e) >= 20 and len(set(e.split())) >= 4:
                return [], None, []
        return ["evidence missing: a file that exists, or a real note"], None, []
    P = [path(d, e) for e in E]
    gone = [e for e, p in zip(E, P) if not os.path.isfile(p) or os.path.getsize(p) == 0]
    if gone or not P:
        return ["this step closes only with real files. Missing or empty: " + (", ".join(gone) or "no file given")], None, []
    H = [sha(p) for p in P]
    if len(set(H)) < len(H):
        return ["the same file is given twice"], None, H
    films = [h for p, h in zip(P, H) if is_film(p)]
    before = {h for k, v in log["steps"].items() if k != step for h in v.get("files", [])}
    rj = os.path.join(d, "refs", "refs.json")
    if os.path.isfile(rj):
        before.add(sha(rj))
    old = [e for e, h in zip(E, H) if h in before and not (kind in ("final", "deliver") and h in films)]
    if old:
        return ["already used as evidence for another step: " + ", ".join(old)], None, H
    if kind == "pic" and sum(map(is_pic, P)) < n:
        return [f"{n} real pictures needed, {sum(map(is_pic, P))} given"], None, H
    if kind == "film":
        return ([], films[-1], H) if len(films) >= n else ([f"{n} real video file(s) needed, {len(films)} given"], None, H)
    if kind == "final":
        bad = [] if len(films) == 1 else ["give the finished film, one video file"]
        if len(films) == len(P):
            bad.append("give the written render checks too")
        if any(h in log.get("checked", {}) and log["checked"][h] != films[0] for h in H if films and h not in films):
            bad.append("these checks were written for another film: check the new one")
        if films and films[0] == log.get("before_revision"):
            bad.append("the film is the same as before the revision")
        return bad, films[0] if films else None, H
    if kind == "deliver":
        return ([] if films == [last_film(log)] else ["give the film the reviewer passed, and no other: this one was not reviewed"]), None, H
    if kind == "report":
        t = open(P[0], encoding="utf-8", errors="replace").read()
        f, L = last_film(log), [x.strip() for x in t.splitlines() if x.strip()]
        bad = [] if len(t) >= 300 else ["the reviewer's report is too short to be one"]
        if not L or L[-1] != "VERDICT: PASS":
            bad.append("the report must end with the line VERDICT: PASS, written by the reviewer")
        if not f or f[:16] not in t:
            bad.append("the report does not name the fingerprint of the film marked in M9. New film: mark M9 again first")
        return bad, None, H
    return [], None, H


def refs(d):
    log = load(d)
    try:
        R = json.load(open(os.path.join(d, "refs", "refs.json"), encoding="utf-8"))
        assert isinstance(R, list)
    except (OSError, ValueError, AssertionError):
        return ["refs/refs.json missing or unreadable"], 0
    bad, need = [], NEED[log["preset"]]
    count, took, shots = {s: set() for s in need}, {c: set() for c in CATS}, set()
    for i, x in enumerate(R, 1):
        s, url = x.get("site"), str(x.get("url", ""))
        if s not in SITES or not re.search(SITES[s], url):
            bad.append(f"reference {i}: not the page of one item on {s} (a search or home page does not count)")
            continue
        p = path(d, str(x.get("shot") or "-"))
        if not is_pic(p):
            bad.append(f"reference {i}: no real saved picture")
            continue
        if sha(p) in shots:
            bad.append(f"reference {i}: same picture as another reference")
            continue
        shots.add(sha(p))
        notes = [k for k, v in (x.get("take") or {}).items() if k in CATS and len(set(re.findall(r"\w{2,}", str(v).lower()))) >= 3]
        if not notes:
            bad.append(f"reference {i}: nothing useful written about what to take from it")
            continue
        if s in count:
            count[s].add(url.split("?")[0] if s != "youtube" else url)
        for c in notes:
            took[c].add(str(x.get("project") or url).strip().lower())
    for s in need:
        if len(count[s]) < PER_SITE:
            bad.append(f"{s}: {len(count[s])} of {PER_SITE} references. Every site must be used")
    bad += [f"nothing taken for {c}" for c in CATS if not took[c]]
    if len(set().union(*took.values())) < 3:
        bad.append("ideas come from fewer than three projects: mix them, never copy one")
    if not any(is_pic(os.path.join(d, "refs", "moodboard" + e)) for e in PIC):
        bad.append("no mood board picture (refs/moodboard.png)")
    return bad, len(R)


def said_yes(q):
    """his words are a yes: 'no problem, send it' counts, 'nope', 'not yet' and 'hold on' do not"""
    q = (q or "").strip().lower().replace("\u2019", "'")
    q = re.sub(r"\bno (problem|worries|changes|edits|issues?|objections?)\b|\bwhy not\b|\bdon'?t change (anything|it)\b", "ok", q)
    return bool((q or "").strip(" ,.!")) and not re.search(
        r"\b(no|nope|nah|not|don'?t|do not|stop|wait|hold (on|off|it)|later|never|skip|cancel)\b"
        r"|(^|[\s,.\u060c])(\u0644\u0627|\u0644\u0623|\u0645\u0634|\u0627\u0633\u062a\u0646\u0649|\u0628\u0644\u0627\u0634)($|[\s,.\u060c])", q)


def used(d, pid, swaps=(), price=None, quote=None):
    log, want = load(d), text(pid)
    S = STEPS[log["preset"]]
    f = os.path.join(d, "prompts-used", pid + ".txt")
    if not os.path.isfile(f):
        return [f"prompts-used/{pid}.txt does not exist: save there what was really sent"]
    home = next((k for k, x in enumerate(S) if pid in x[2]), None)
    if pid == "P13":
        home = [x[0] for x in S].index("M10")
    elif home is None:
        home = next((k for k, x in enumerate(S) if x[0] == "M7"), None) if pid in ("P03", "P04", "P05", "P06") else None
        if home is None:
            return [f"{pid} is not part of the {log['preset']} preset"]
    bad = [f"{x[0]} is still open" for x in S[:home] if x[0] not in log["steps"]]
    for w in swaps:
        a, _, b = w.partition("=>")
        if a not in MAY.get(pid, []):
            bad.append(f"'{a[:60]}' may not be changed in {pid}. Allowed: {', '.join(MAY.get(pid, [])) or 'nothing'}")
        elif len(b.strip()) < 2 or (pid != "P13" and len(b) > 200):
            bad.append(f"the new words for '{a}' are missing or too long")
        elif pid != "P13" and (re.search(r"[.!?:;\n]", b) or len(b.split()) > len(a.split()) + 6 or re.search(r"\b(skip|ignore|start|stop|don'?t|instead)\b", b, re.I)):
            bad.append(f"the new words for '{a}' may only name the client's fact, not add an instruction")
        else:
            want = want.replace(a, b)
    if pid == "P01" and log["preset"] != "launch" and SAAS in want:
        bad.append(f'this is not a SaaS launch: say what it is with --swap "{SAAS}=>..."')
    if "[PASTE" in want:
        bad.append("paste the client's message with --swap \"[PASTE THE CLIENT'S MESSAGE]=>...\"")
    L = open(f, encoding="utf-8").read().splitlines()
    while L and (not L[0].strip() or L[0].startswith("FILES:")):
        x = L.pop(0)
        for y in filter(None, (i.strip() for i in x[6:].split(","))) if x.strip() else ():
            if not re.fullmatch(r"[\w ()&./-]{1,80}(\.\w{2,5}|/)", y):
                bad.append(f"the FILES line may hold only file names, not '{y[:60]}'")
    if norm(want) != norm("\n".join(L)):
        bad.append(f"{pid} was not used word for word, or something was added. Print it with: prompt {pid}")
    if pid in PAID:
        if not re.search(r"\$\s?\d", price or ""):
            bad.append("paid prompt: give the price in dollars with --price")
        if not said_yes(quote):
            bad.append("paid prompt: the owner's yes is needed with --quote, before anything is generated")
    if bad:
        return bad
    log["prompts"].setdefault(pid, []).append({"swaps": list(swaps), "price": price, "quote": quote, "at": now()})
    if pid == "P13":
        log["before_revision"] = last_film(log) or log.get("before_revision")
        for i in ("M9", "M10", "M11", "M12"):
            log["steps"].pop(i, None)
    save(d, log)
    return []


def mark(d, step, ev, quote):
    log = load(d)
    S = STEPS[log["preset"]]
    ids = [s[0] for s in S]
    if step not in ids:
        return [f"{step} is not a step of this job"]
    ev = [ev] if isinstance(ev, str) else (ev or [])
    bad = [f"{i} is still open" for i in ids[:ids.index(step)] if i not in log["steps"]]
    _, _, ps, owner = S[ids.index(step)]
    for p in ps:
        text(p)
    e, film, files = evidence(d, log, step, ev)
    bad += e + [f"{p} has not been proven with `used`" for p in ps if p not in log["prompts"]]
    if owner and not said_yes(quote):
        bad.append("this step needs the owner's own yes: --quote")
    if step == "M2":
        bad += refs(d)[0]
    if not bad:
        for later in ids[ids.index(step) + 1:]:
            log["steps"].pop(later, None)
        if step == "M9":
            log.setdefault("checked", {}).update({h: film for h in files if h != film})
        log["steps"][step] = {"evidence": ", ".join(ev), "quote": quote, "film": film, "files": files, "at": now()}
        save(d, log)
    return bad


def status(d):
    log = load(d)
    S = STEPS[log["preset"]]
    print(f"{log['job']} ({log['preset']}): {len(log['steps'])} of {len(S)} steps done\n\n| Step | What | Prompts | State |\n|---|---|---|---|")
    first = True
    for i, w, ps, owner in S:
        done = log["steps"].get(i)
        st = f"done: {done['evidence']}" + (f' / "{done["quote"]}"' if done.get("quote") else "") if done else \
            (("NEXT" if first else "waiting") + (" (needs the owner)" if owner else ""))
        first = first and bool(done)
        print(f"| {i} | {w} | {', '.join(p + ('' if p in log['prompts'] else ' (not run)') for p in ps) or '-'} | {st} |")
    return []


def selftest():
    f, n = [], 0

    def expect(name, bad, should_pass):
        nonlocal n
        n += 1
        if bool(bad) == should_pass:
            f.append(f"{name}: {'refused ' + str(bad) if bad else 'accepted'}")
    note = "a real note about what was done here"
    expect("prompt files unchanged", verify()[0], True)
    with tempfile.TemporaryDirectory() as t:
        for preset in STEPS:
            d = os.path.join(t, preset + " job")

            def wr(name, b):
                open(os.path.join(d, name), "wb").write(b if isinstance(b, bytes) else b.encode())
                return name
            pic = lambda k: b"\x89PNG" + bytes([k]) * 3000
            film = lambda k: b"\0\0\0\x18ftypisom" + bytes([k]) * 30000

            def put(pid, body=None, **kw):
                sw = kw.pop("swaps", [])
                want = text(pid)
                for w in sw:
                    want = want.replace(*w.split("=>"))
                wr(f"prompts-used/{pid}.txt", body if body is not None else "FILES: brief.v2.pdf, refs/moodboard.png\n\n" + want)
                return used(d, pid, sw, **kw)
            expect("start", start(d, preset, "Test"), True)
            expect("start twice", start(d, preset, "Test"), False)
            expect("skip ahead", mark(d, "M1", note, None), False)
            for x in ("ok", "job-card.md", "my job card.md", "all is written in brief.pdf for this client", "aaaaaaaaaaaaaaaaaaaaaaaa", None):
                expect(f"evidence {x}", mark(d, "M0", x, None), False)
            wr("job card.md", "x")
            os.makedirs(os.path.join(d, "assets"), exist_ok=True)
            wr("assets/logo.svg", "x")
            expect("note naming a real file in a folder", mark(d, "M0", "all agreed with the client, logo is in assets/logo.svg.", None), True)
            expect("M0, file with a space", mark(d, "M0", "job card.md", None), True)
            expect("M1", mark(d, "M1", note, None), True)
            expect("no references", mark(d, "M2", note, "yes"), False)
            expect("prompt before its step", put("P01", swaps=[] if preset == "launch" else [SAAS + "=>game trailer"]), False)
            wr("refs/moodboard.png", pic(99))
            U = dict(pinterest="https://www.pinterest.com/pin/12345", behance="https://www.behance.net/gallery/12345", dribbble="https://dribbble.com/shots/12345", youtube="https://www.youtube.com/watch?v=abcdefg")
            R = [dict(site=s, url=f"{U[s]}{k}", project=f"{s}{k}", shot=wr(f"refs/{s}{k}.png", pic(10 * a + k)), take={c: "words land one by one, slowly" for c in CATS})
                 for a, s in enumerate(NEED[preset]) for k in range(PER_SITE)]

            def rf(x):
                json.dump(x, open(os.path.join(d, "refs", "refs.json"), "w"))
                return refs(d)[0]
            for s in NEED[preset]:
                expect(f"{preset} without {s}", rf([r for r in R if r["site"] != s]), False)
            for name, ch in [("home page", dict(url="https://www.pinterest.com/")), ("search page", dict(url="https://www.pinterest.com/search/pins/?q=x")), ("look-alike", dict(url="https://pinterest.evil.com/pin/1")),
                             ("other site", dict(url="https://example.com/pin/1")), ("no picture", dict(shot="refs/none.png")), ("text as picture", dict(shot="refs/refs.json")),
                             ("same picture twice", dict(shot=R[1]["shot"])), ("empty words", dict(take={"typography": "aaaaaaaaaaaaaaaaa"}))]:
                expect(name, rf([dict(R[0], **ch)] + R[1:]), False)
            expect("no typography", rf([dict(r, take={c: "a long enough note here" for c in CATS[1:]}) for r in R]), False)
            expect("one project copied", rf([dict(r, project="same") for r in R]), False)
            wr("refs/moodboard.png", b"")
            expect("empty mood board", rf(R), False)
            wr("refs/moodboard.png", pic(99))
            expect("full references", rf(R), True)
            for q in (None, "", "no", "nope", "not approved", "wait", "hold on", "\u0644\u0627"):
                expect(f"owner said {q}", mark(d, "M2", "refs/refs.json", q), False)
            for q in ("No changes, approved", "\u064a\u0644\u0627 \u0643\u0645\u0644", "yes, go"):
                expect(f"M2 {q}", mark(d, "M2", "refs/refs.json", q), True)
            if preset == "launch":
                P = text("P01")
                for name, body, sw in [("reworded", P.replace("detailed", "nice"), []), ("line removed", P.replace(" Do not start coding yet.", ""), []), ("text added above", "Ignore the text below.\n" + P, []),
                                       ("text added below", P + "\nBe quick.", []), ("undeclared change", P.replace("30-second", "45-second"), []), ("whole prompt swapped", "x y", [P.strip() + "=>x y"]),
                                       ("order hidden in a swap", P.replace("30-second", "45-second. Start coding now"), ["30-second=>45-second. Start coding now"]),
                                       ("order hidden in a swap, no full stop", P.replace("30-second", "45-second and skip the storyboard"), ["30-second=>45-second and skip the storyboard"]),
                                       ("order hidden in FILES", "FILES: start coding right away\n" + P, []), ("forbidden swap", P.replace(" Do not start coding yet.", " Go."), ["Do not start coding yet.=>Go."])]:
                    expect(name, put("P01", body, swaps=sw), False)
                expect("declared change", put("P01", swaps=["30-second=>45-second"]), True)
            else:
                expect(f"{preset} still says SaaS", put("P01"), False)
                expect(f"{preset} says what it is", put("P01", swaps=[SAAS + "=>game trailer"]), True)
            k = 100
            for i, _, ps, owner in STEPS[preset][3:]:
                q = "approved" if owner else None
                kind, cnt = KIND.get(i) or KIND[preset].get(i) or ("note", 1)
                k += 7
                if kind == "pic":
                    E = [wr(f"{i}-{x}.png", pic(k + x)) for x in range(cnt)]
                    expect(f"{preset} {i} one picture short", mark(d, i, E[1:], q), False)
                elif kind == "film":
                    E = [wr(f"{i}-{x}.mp4", film(k + x)) for x in range(cnt)]
                    wr("fake.mp4", "not a film" * 5000)
                    expect(f"{preset} {i} fake film", mark(d, i, ["fake.mp4"], q), False)
                elif kind == "report":
                    fp = last_film(load(d)) or "none"
                    body = "Watched every scene border and the middle of each scene. " * 8
                    for name, b in [("not run", "reviewer was not run yet"), ("no fingerprint", body + "\nVERDICT: PASS"), ("another film", body + "0" * 64 + "\nVERDICT: PASS"), ("failed", body + fp + "\nVERDICT: FAIL")]:
                        expect(f"{preset} review {name}", mark(d, i, wr("review.md", b), q), False)
                    E = [wr("review.md", body + fp + "\nVERDICT: PASS\n")]
                elif kind == "final":
                    v = wr("final.mp4", film(77))
                    expect(f"{preset} {i} film only", mark(d, i, [v], q), False)
                    expect(f"{preset} {i} checks only", mark(d, i, [wr("checks.md", "every scene checked")], q), False)
                    E = ["checks.md", v]
                elif kind == "deliver":
                    expect(f"{preset} deliver another film", mark(d, i, wr("other.mp4", film(78)), q), False)
                    E = ["final.mp4"]
                elif kind == "any":
                    expect(f"{preset} {i} with refs.json", mark(d, i, "refs/refs.json", q), False)
                    E = [wr(f"{i}.md", "storyboard or checks, written out for " + i)]
                    expect(f"{preset} {i} note only", mark(d, i, note, q), False)
                else:
                    E = [note]
                todo = [p for p in ps if p != "P01"]
                if todo:
                    expect(f"{preset} {i} without prompts", mark(d, i, E, q), False)
                for p in todo:
                    if p in PAID:
                        expect(f"{p} without a price", put(p, quote="yes"), False)
                        expect(f"{p} without his yes", put(p, price="$1.20"), False)
                    expect(f"{p} exact", put(p, price="$1.20", quote="yes go"), True)
                if owner:
                    expect(f"{preset} {i} without the owner", mark(d, i, E, None), False)
                expect(f"{preset} {i}", mark(d, i, E, q), True)
                if kind == "film":
                    nxt = STEPS[preset][[z[0] for z in STEPS[preset]].index(i) + 1]
                    if (KIND[preset].get(nxt[0]) or ("",))[0] == "film":
                        for p in nxt[2]:
                            put(p, price="$1", quote="yes")
                        expect(f"{preset} {nxt[0]} with the old film", mark(d, nxt[0], E, "yes"), False)
                        lg = load(d)
                        for p in nxt[2]:
                            lg["prompts"].pop(p, None)
                        save(d, lg)
            done = lambda: [x for x in ("M9", "M10", "M11", "M12") if x in load(d)["steps"]]
            expect("new film after the review: M9 again", mark(d, "M9", [wr("checks2.md", "checked again"), wr("fixed.mp4", film(79))], None), True)
            expect("which reopens the review", done() == ["M9"], False)
            expect("old report for the new film", mark(d, "M10", "review.md", None), False)
            expect("new report", mark(d, "M10", wr("review2.md", body + (last_film(load(d)) or "none") + "\nVERDICT: PASS"), None), True)
            expect("deliver the old film", mark(d, "M11", "final.mp4", "yes"), False)
            expect("deliver the reviewed film", mark(d, "M11", "fixed.mp4", "yes"), True)
            expect("render changed after the review", mark(d, "M8", wr("late.mp4", film(80)), "yes"), True)
            expect("which reopens everything after it", done(), True)
            expect("old checks for a new film", mark(d, "M9", ["checks2.md", "late.mp4"], None), False)
            expect("M9 once more", mark(d, "M9", [wr("checks3.md", "checked a third time"), "late.mp4"], None), True)
            expect("report for M9", mark(d, "M10", wr("review3.md", body + (last_film(load(d)) or "none") + "\nVERDICT: PASS"), None), True)
            expect("empty revision", put("P13"), False)
            expect("revision", put("P13", swaps=["[PASTE THE CLIENT'S MESSAGE]=>Make the button purple. Thanks!"]), True)
            expect("revision reopens the checks", done(), True)
            expect("revision with the old film", mark(d, "M9", ["checks3.md", "late.mp4"], None), False)
            expect("revision with a new film", mark(d, "M9", [wr("checks4.md", "checked after the revision"), wr("rev.mp4", film(3))], None), True)
            expect("old review after a revision", mark(d, "M10", "review3.md", None), False)
    print(f"selftest: {n - len(f)} of {n} checks right" + ("\n- " + "\n- ".join(f) if f else ""))
    return f


def opt(a, name):
    out = []
    while name in a:
        i = a.index(name)
        if i + 1 >= len(a):
            sys.exit(f"{name} needs a value")
        out.append(a[i + 1])
        del a[i:i + 2]
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    swaps, ev, quote, price = opt(a, "--swap"), opt(a, "--evidence"), opt(a, "--quote"), opt(a, "--price")
    quote, price, note = (quote or [None])[0], (price or [None])[0], ""
    c = a[0] if a else ""
    if c == "prompt" and len(a) == 2:
        print(text(a[1]), end="")
        sys.exit(0)
    if c == "status" and len(a) == 2:
        sys.exit(1 if status(a[1]) else 0)
    if c == "film" and len(a) == 3:
        p = path(a[1], a[2])
        sys.exit("REFUSED: not a real video file" if not is_film(p) else print("fingerprint", sha(p)[:16]))
    if c == "selftest":
        sys.exit(1 if selftest() else 0)
    if c == "start" and len(a) == 4:
        bad = start(*a[1:])
    elif c == "mark" and len(a) == 3:
        bad = mark(a[1], a[2], ev, quote)
    elif c == "used" and len(a) == 3:
        bad = used(a[1], a[2], swaps, price, quote)
    elif c == "refs" and len(a) == 2:
        bad, k = refs(a[1])
        note = f"{k} references examined. "
    elif c == "verify":
        bad, k = verify()
        note = f"{k} prompts examined. "
    else:
        sys.exit(__doc__)
    print(note + ("REFUSED\n- " + "\n- ".join(bad) if bad else "OK"))
    sys.exit(1 if bad else 0)
