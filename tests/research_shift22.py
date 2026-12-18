"""DEC-MECHANISCHERNACHWEIS-22. Changing C preference."""
from time import perf_counter as clock
start = clock()
from collections import Counter
from fractions import Fraction
from pathlib import Path
import math, json, traceback
from tests import research_compare16 as c
from tests.test_research_directed_detail import BETA
from mcm_field_organism.research_shared19 import measured_loop

OUT = Path('docs/shift22')
arms = ('fair','both')
times = {m:Counter() for m in arms}
worst = 0.
tiny = 0
smallest = 1.
checks = 0.
hits = Counter()


def guard():
    c.check(clock()-start<895 and c.peak_working_set()<256*1024**2)


def vector(step,before):
    c.inspect(step)
    q = c.weights(step.state)
    old = c.weights(before)
    return ([n.activation for n in step.state.field.layer.neurons]+list(q.values())+
            [q[k]-BETA*old[k] for k in q]+[e.refractory for e in step.state.edges]+
            [r.free for r in step.state.anatomy().local_ledgers()]+list(step.net)+list(step.positive_in))


def run_one(m,n,ev,snapshot):
    global tiny,smallest
    state,phases = snapshot
    prepare,receive,passive,acquire = loops[m]
    i,h = ev[:2]
    tick = 10*n
    t = clock()
    base = c.distribution(tick,tick+5,f'frame{tick}',tuple(h if j==i else 0. for j in range(4)))
    _,step,cfg = c.contact(tick)
    times[m]['contact'] += clock()-t
    plan = prepare(state,phases,base,step,cfg)
    times[m]['run'] += clock()-t
    t = clock()
    v = vector(plan.cue,state)
    times[m]['control'] += clock()-t
    t = clock()
    if m in ('sym','fair'):
        plan,scores = c.symmetric(state,plan,cfg)
    else:
        twin = c.contact(tick) if m=='ref' else ()
        times[m]['contact'] += clock()-t
        delta,old,local,glob = passive(state,plan,*twin)
        times[m]['run'] += clock()-t
        t = clock()
        c.count += 1
        c.check(c.count<=368640)
        guard()
        c.near(local)
        c.near(glob)
        v.extend(old.values())
        times[m]['control'] += clock()-t
        t = clock()
        plan,scores = c.focus(state,plan,delta,cfg)
    times[m]["selection"] += clock()-t
    choice = c.f.indices[plan.selected]
    target,slot,d = ev[2:]
    calls = []
    def read(key,s):
        c.check(key==plan.selected and s==len(calls))
        calls.append(s)
        return d/255 if choice==target and s==slot else 0.
    mark = clock()
    details = c.contact(tick+5)
    times[m]["contact"] += clock()-mark
    result,values = receive(plan,*details,read)
    if m in ('ref','both'):
        result = acquire(plan,delta,result,values,details[1])
    times[m]['run'] += clock()-t
    t = clock()
    v.extend(vector(result,plan.cue.state))
    v.extend(scores)
    c.check(all(map(math.isfinite,v)) and calls==[0,1] and any(values)==(choice==target and d!=0))
    c.check(choice==(plan.phase if plan.phase%2 else 1+2*int(scores[1]>scores[0])))
    gap = abs(scores[1]-scores[0])
    if not plan.phase%2 and 0<gap<=1e-12:
        q = c.weights(state)
        source = delta if m in ('ref','both') else {node.neuron_id:node.activation for node in plan.cue.state.field.layer.neurons}
        x = [Fraction(float(source[c.f.ids[j]])) for j in range(4)]
        exact = [sum(Fraction(float(q[k,j]))*max(0,max(s*x[k],0)-max(s*x[j],0))
                     for k in (0,2) for s in (-1,1)) for j in (1,3)]
        c.check(choice==1+2*int(exact[1]>exact[0]))
        if m=='ref':
            tiny+=1
            smallest=min(smallest,gap)
    hits[m]+=int(any(values))
    times[m]['control'] += clock()-t
    return (result.state,plan.phases),plan.phase,choice,scores


import hashlib,sys
import numpy as np

ID='DEC-MECHANISCHERNACHWEIS-22 afaf0154-c727-46cd-b6a3-9657ff9c1523'
seed=ID.split()[1].replace('-','')
cells=[.01,.05,.125]
keys=[(22,j,k) for j in range(3) for k in range(128)]


def save(name,obj):
    with (OUT/name).open('x') as out:
        json.dump(obj,out,allow_nan=False,default=float)


def trial(key,seen):
    _,j,k=key
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(int(seed,16),spawn_key=key)))
    u=rng.random((320,9))
    raw=hashlib.sha256(u.tobytes()).hexdigest()
    c.check(raw not in seen and np.isfinite(u).all() and u.min()>=0 and u.max()<1)
    seen.add(raw)
    a=1 if k<64 else 3
    pref=4-a
    events=[]
    truth=[]
    for x in u.tolist():
        i=0 if x[0]<.5 else 2
        flip=i==2 and x[8]<cells[j]
        if flip:
            pref=4-pref
        preferred=a if i==0 else pref
        target=preferred if x[1]<.9 else 4-preferred
        h=c.H[int(4*x[4])]*(-1 if x[6]<.5 else 1)
        d=c.D[int(3*x[5])]*(-1 if x[7]<.5 else 1)
        events.append((i,h,target,int(2*x[3]),d))
        truth.append((preferred,flip))
    events=tuple(events)
    state=(c.f.start,(0,)*4)
    memories=[c.history(events,m,False) for m in ('last','infer')]
    rows=[]
    for n,ev in enumerate(events):
        q=c.weights(state[0])
        state,p,choice,scores=run_one('both',n,ev,state)
        controls=[next(g) for g in memories]
        c.check(all(r['phase']==p and r['i']==ev[0] for r in controls))
        preferred,flip=truth[n]
        rows.append([ev[0],preferred,int(flip),ev[2],p,choice,
                     controls[0]['choice'],controls[1]['choice'],
                     q[2,1],q[2,3],float(scores[0]),float(scores[1])])
    return dict(key=key,raw=raw,mirror=k>=64,rows=rows)


def run():
    global loops
    c.start=start
    c.setup(368640,895)
    loops={m:measured_loop(times[m],m=='both',True) for m in ("both",)}
    paths={Path('tests/research_shift22_analysis.py').resolve(),Path(__file__).resolve(),c.DLL,Path('docs/SHIFT22_PLAN.txt').resolve(),
           Path('docs/COMPARE16_PLAN.txt').resolve(),Path('tests/research_speed19.py').resolve(),
           Path('mcm_field_organism/research_ring.c').resolve()}
    paths.update(Path(v.__file__).resolve() for k,v in list(sys.modules.items())
                 if k.startswith(('tests.','mcm_field_organism.')) and getattr(v,'__file__',None))
    def hashes():
        return {str(p.relative_to(Path.cwd())):c.digest(p) for p in paths}
    original=hashes()
    save('manifest.json',dict(id=ID,seed=seed,keys=keys,cells=cells,hashes=original,
         numpy=np.__version__,python=sys.version,limits=[368640,895,900,256,1]))
    save('consumed.json',dict(id=ID,consumed=True,manifest=c.digest(OUT/'manifest.json')))
    guard()
    init=clock()-start
    seen=set()
    with (OUT/'rows.jsonl').open('x') as log:
        for index,key in enumerate(keys,1):
            c.check(hashes()==original)
            row=trial(key,seen)
            c.check(c.count==960*index)
            print(json.dumps(row,allow_nan=False,default=float),file=log,flush=True)
            guard()
            if index%64==0:
                print(index,clock()-start,c.peak_working_set(),flush=True)
    c.check(c.count==368640 and hashes()==original)
    guard()
    save('complete.json',dict(count=c.count,elapsed=clock()-start,init=init,
         peak=c.peak_working_set(),minimum=c.minimum,worst=c.worst,
         hashes={n:c.digest(OUT/n) for n in ('rows.jsonl','manifest.json','consumed.json')}))
    guard()


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        run()
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
