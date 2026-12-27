#!/usr/bin/env python3
"""LOCKSTEP gate (owner rule 2026-12-05). Blocks the next stage while any step of a skill has no evidence.
Usage:
  lockstep.py init SKILL.md [OUT.json]        draft a step list from a skill's numbered steps/headings (REVIEW before use)
  lockstep.py mark LOG SKILL STEP --evidence X [--waiting]   record a step (X = existing non-empty file path, or a note of 15+ chars)
  lockstep.py check LOG SKILL [--upto STEP]   print the checklist table; exit 1 if any step is not done
  lockstep.py preflight JOB LOG [--brief]     check EVERY skill of a job type (lockstep/jobs.json) at once; exit 1 if anything is open. RUN THIS FIRST in every job and before every stage, handoff, package and send.
LOG is a JSON run log kept next to the video; step lists live in lockstep/<skill>.steps.json."""
import json,os,re,sys,datetime
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
def steps_path(skill): return os.path.join(ROOT,'lockstep',skill+'.steps.json')
def load(p,d=None):
    return json.load(open(p)) if os.path.exists(p) else d
def init(skill_md,out=None):
    txt=open(skill_md,encoding='utf-8').read(); name=re.search(r'^name:\s*(\S+)',txt,re.M)
    name=name.group(1).strip('"\'') if name else os.path.basename(os.path.dirname(skill_md)); steps=[]
    for line in txt.splitlines():
        m=re.match(r'^#{2,3}\s+((?:G|V|A|S)?\d+[a-z]?\.?\s.+)$',line) or re.match(r'^(\d+)\.\s+(.{12,})$',line)
        if m: t=m.group(1) if m.lastindex==1 else m.group(2); steps.append({'id':f's{len(steps)+1}','text':t.strip()[:160]})
    out=out or steps_path(name); json.dump({'skill':name,'DRAFT':True,'steps':steps},open(out,'w'),indent=1,ensure_ascii=False); print(f'{name}: {len(steps)} draft steps -> {out}')
def ok_evidence(ev,logdir):
    if os.path.exists(os.path.join(logdir,ev)): return os.path.getsize(os.path.join(logdir,ev))>0
    if os.path.exists(ev): return os.path.getsize(ev)>0
    return len(ev.strip())>=15 and not re.match(r'^[\w./-]+\.(png|jpg|mp4|md|json|txt|py|js|wav|mp3)$',ev.strip())  # a file-looking name that does not exist is NOT evidence
def blind_read_problem(ev,logdir):
    """O11 (owner 2026-12-24): only a saved reviewer file with a PASS counts, tied to the exact frame 0 image."""
    import hashlib
    path=ev if os.path.isabs(ev) else os.path.join(logdir,ev)
    if not os.path.isfile(path): return 'evidence must be the reviewer file (see handoffs/TEMPLATE-blind-read.txt), not a note'
    f={}
    for line in open(path,encoding='utf-8',errors='replace'):
        k,sep,v=line.partition(':')
        if sep: f[k.strip().upper()]=v.strip()
    for k in ('FRAME','SHA256','REVIEWER','INTENDED','GOING ON','WHY KEEP WATCHING','VERDICT'):
        if len(f.get(k,''))<3: return 'reviewer file has no '+k+' line'
    if f['VERDICT'].upper()!='PASS': return 'blind read verdict is not PASS'
    if not f['FRAME'].lower().endswith(('.png','.jpg','.jpeg','.webp')): return 'FRAME must be an image'
    img=os.path.join(os.path.dirname(os.path.abspath(path)),f['FRAME'])
    if not os.path.isfile(img) or os.path.getsize(img)==0: return 'frame 0 image not found beside the reviewer file: '+f['FRAME']
    if hashlib.sha256(open(img,'rb').read()).hexdigest()!=f['SHA256'].lower(): return 'frame 0 changed since the blind read: review it again'
    return None
def mark(log,skill,step,ev,waiting=False):
    L=load(log,{'entries':{}}); S=load(steps_path(skill))
    if not S: sys.exit(f'FAIL: no step list lockstep/{skill}.steps.json')
    if step not in [s['id'] for s in S['steps']]: sys.exit(f'FAIL: unknown step {step}')
    if 'WAIVED' in ev.upper(): sys.exit('FAIL: skips are recorded with the waive command, never as done')
    if not waiting and not ok_evidence(ev,os.path.dirname(os.path.abspath(log))): sys.exit(f'FAIL: evidence for {step} is not an existing non-empty file or a real note')
    if not waiting and (skill,step)==('shorts-retention','O11'):
        why=blind_read_problem(ev,os.path.dirname(os.path.abspath(log)))
        if why: sys.exit('FAIL: O11: '+why)
    L['entries'].setdefault(skill,{})[step]={'status':'waiting' if waiting else 'done','evidence':ev,'date':datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat()+'Z'}
    json.dump(L,open(log,'w'),indent=1,ensure_ascii=False); print(f'{skill} {step}: {"waiting" if waiting else "done"}')
def check(log,skill,upto=None):
    L=load(log,{'entries':{}}); S=load(steps_path(skill))
    if not S: sys.exit(f'FAIL: no step list lockstep/{skill}.steps.json')
    e=L['entries'].get(skill,{}); bad=0; print(f'| Step | What | Status | Evidence |\n|---|---|---|---|')
    for s in S['steps']:
        r=e.get(s['id']); st=r['status'] if r else 'MISSING'; bad+= st not in ('done','waived')
        print(f"| {s['id']} | {s['text']} | {'✅ done' if st=='done' else 'SKIPPED' if st=='waived' else '⏳ '+st} | {(r or {}).get('evidence','')[:70]} |")
        if upto and s['id']==upto: break
    if S.get('DRAFT'): print('\nNOTE: step list is a DRAFT: review it before relying on it.')
    print(f'\nLOCKSTEP {"PASS" if not bad else "FAIL: "+str(bad)+" step(s) not done: next stage is BLOCKED"}'); sys.exit(1 if bad else 0)
def gate_steps(G,name):
    g=G[name]; need=gate_steps(G,g['_after']) if '_after' in g else {}
    for sk,ids in g.items():
        if sk.startswith('_'): continue
        S=load(steps_path(sk)); every=[x['id'] for x in S['steps']]
        need[sk]=need.get(sk,[])+(every if ids=='*' else ids)
    return need
def gate(name,log,job=None):
    G=load(os.path.join(ROOT,'lockstep','gates.json'),{}); J=load(os.path.join(ROOT,'lockstep','jobs.json'),{})
    if name not in G or name.startswith('_'): sys.exit('FAIL: unknown gate '+name)
    L=load(log,None)
    if L is None: sys.exit('FAIL: no lockstep log at '+log)
    job=job or L.get('job')
    if job not in J: sys.exit("FAIL: the log has no job type: run preflight first, or pass --job long|short|trailer-short")
    openn=[]; waived=[]
    for sk,ids in gate_steps(G,name).items():
        if sk not in J[job]: continue
        e=L['entries'].get(sk,{})
        for i in ids:
            st=e.get(i,{}).get('status')
            if st=='waived': waived.append(sk+' '+i)
            elif st!='done': openn.append(sk+' '+i)
            elif (sk,i)==('shorts-retention','O11'):
                why=blind_read_problem(e[i].get('evidence',''),os.path.dirname(os.path.abspath(log)))
                if why: openn.append(sk+' '+i+' ('+why+')')
    if waived: print('SKIPPED with the owner\'s word, this video only:',', '.join(waived))
    print(f'GATE {name} ({job}) '+('PASS' if not openn else f'FAIL, {len(openn)} open: '+', '.join(openn))); sys.exit(1 if openn else 0)
def waive(log,skill,step,quote):
    S=load(steps_path(skill))
    if not S or step not in [x['id'] for x in S['steps']]: sys.exit('FAIL: unknown step '+skill+' '+step)
    if len(quote.strip())<5: sys.exit('FAIL: a skip needs the owner\'s own words')
    L=load(log,{'entries':{}})
    L['entries'].setdefault(skill,{})[step]={'status':'waived','evidence':'SKIPPED, the owner: "'+quote+'"','date':datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat()+'Z'}
    json.dump(L,open(log,'w'),indent=1,ensure_ascii=False); print(f'{skill} {step}: skipped (this video only)')
def preflight(job,log,brief=False):
    J=load(os.path.join(ROOT,'lockstep','jobs.json'),{})
    if job not in J or job.startswith('_'): sys.exit('FAIL: unknown job type '+job+'; known: '+', '.join(k for k in J if not k.startswith('_')))
    L=load(log,{'entries':{}}); L['job']=job; json.dump(L,open(log,'w'),indent=1,ensure_ascii=False); tot=0; openn=0; print(f'PREFLIGHT {job}  log={log}\n')
    for sk in J[job]:
        S=load(steps_path(sk))
        if not S: print(f'## {sk}: NO STEP LIST (FAIL)'); openn+=1; continue
        e=L['entries'].get(sk,{}); miss=[s for s in S['steps'] if e.get(s['id'],{}).get('status') not in ('done','waived')]; tot+=len(S['steps']); openn+=len(miss)
        flag=' (DRAFT list: review it)' if S.get('DRAFT') else ''
        print(f'## {sk}: {len(S["steps"])-len(miss)}/{len(S["steps"])} done{flag}')
        for s in (miss if not brief else miss[:6]): print(f'   - {s["id"]}: {s["text"][:110]}')
        if brief and len(miss)>6: print(f'   ... {len(miss)-6} more')
    print(f'\nPREFLIGHT {"PASS" if not openn else "FAIL: "+str(openn)+" of "+str(tot)+" steps open: show this table to the owner; each open step is done, waived by him in chat (quote him) or blocks the next stage"}'); sys.exit(1 if openn else 0)
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0]=='init': init(a[1],a[2] if len(a)>2 else None)
    elif a[0]=='mark':
        ev=a[a.index('--evidence')+1] if '--evidence' in a else ''; mark(a[1],a[2],a[3],ev,'--waiting' in a)
    elif a[0]=='gate': gate(a[1],a[2],a[a.index('--job')+1] if '--job' in a else None)
    elif a[0]=='waive': waive(a[1],a[2],a[3],a[a.index('--quote')+1])
    elif a[0]=='preflight': preflight(a[1],a[2],'--brief' in a)
    elif a[0]=='check': check(a[1],a[2],a[a.index('--upto')+1] if '--upto' in a else None)
    else: sys.exit(__doc__)
