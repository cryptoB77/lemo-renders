#!/usr/bin/env python3
"""FILM LOCK (owner 2026-12-28). No film is drawn or sent outside the process, and a TEST IS A FILM.
Why: the Monk Mode pace test was rendered with no story gate, no look approval and no log, because nothing in this repo asked for one.

  film_lock.py open LOG            tie this folder to its lockstep log (writes film-lock.json here)
  film_lock.py check ACTION        exit 0 only with a live ticket (test-clip | render) for that log
  film_lock.py seal VIDEO REVIEW   after an independent PASS: ties the PASS to this exact file
                                   the review needs one line each: STORY: ... PASS, LOOK: ... PASS, FAULTS: ... PASS
  film_lock.py waive VIDEO "WORDS" only when the owner asked to see it before review: his own words
  film_lock.py send VIDEO          exit 0 only if the file is still the one that passed

Render scripts start with:  import film_lock; film_lock.require('test-clip')
The tickets live in the private repo cryptoB77/automated-channels (tools/step_guard.py). If it is not here, attach it first; there is no way round."""
import datetime, hashlib, json, os, sys
HOMES = [os.environ.get('AC_REPO', ''), '/home/claude/automated-channels', os.path.expanduser('~/automated-channels')]

def stop(why): sys.exit('FILM LOCK: STOP. ' + why)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def require(action, folder='.'):
    if not any(h and os.path.isfile(os.path.join(h, 'tools', 'step_guard.py')) for h in HOMES): stop('the ticket system is not here: attach cryptoB77/automated-channels first.')
    f = os.path.join(folder, 'film-lock.json')
    if not os.path.isfile(f): stop('this folder has no log. A test is a film too: run lockstep.py preflight style-test LOG, then film_lock.py open LOG.')
    log = json.load(open(f))['log']
    if not os.path.isfile(log): stop('the log is missing: ' + log)
    t = os.path.join(os.path.dirname(os.path.abspath(log)), 'guard', 'ticket-%s.json' % action)
    if not os.path.isfile(t): stop('no ticket for "%s". Run step_guard.py ticket LOG %s and finish the open steps it lists.' % (action, action))
    if datetime.datetime.fromisoformat(json.load(open(t))['until']) < datetime.datetime.now(datetime.timezone.utc): stop('the ticket for "%s" has run out: ask for a new one.' % action)
    print('FILM LOCK: ticket ok for', action)

def main(a):
    if len(a) < 2: sys.exit(__doc__)
    if a[0] == 'open': json.dump({'log': os.path.abspath(a[1])}, open('film-lock.json', 'w')); print('tied to', a[1])
    elif a[0] == 'check': require(a[1])
    elif a[0] == 'seal':
        L = [l.strip() for l in open(a[2], encoding='utf-8') if l.strip()]
        if not L or L[-1] != 'VERDICT: PASS': stop('the review does not end with VERDICT: PASS.')
        for k in ('STORY', 'LOOK', 'FAULTS'):
            if not any(l.upper().startswith(k + ':') and l.upper().rstrip('. ').endswith('PASS') for l in L): stop('the review has no line "%s: ... PASS". The reviewer judges three things: is the story worth watching, is the look right, are there faults.' % k)
        s = sha(a[1])
        if s not in ' '.join(L): stop('the reviewer did not write the sha256 of this file in the report, so it may have checked another version. sha256: ' + s)
        json.dump({'sha256': s, 'review': os.path.abspath(a[2])}, open(a[1] + '.sealed.json', 'w')); print('SEALED', a[1])
    elif a[0] == 'waive':
        if len(a) < 3 or len(a[2].strip()) < 4: stop('his own words are needed.')
        json.dump({'sha256': sha(a[1]), 'before_review': a[2]}, open(a[1] + '.sealed.json', 'w')); print('BEFORE REVIEW, on his words:', a[2])
    elif a[0] == 'send':
        p = a[1] + '.sealed.json'
        if not os.path.isfile(p): stop('no independent PASS for this file.')
        if json.load(open(p))['sha256'] != sha(a[1]): stop('the file changed after it was reviewed: send it to the reviewer again.')
        print('FILM LOCK: ok to send', a[1])
    else: sys.exit(__doc__)
if __name__ == '__main__': main(sys.argv[1:])
