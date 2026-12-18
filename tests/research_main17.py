"""DEC-MECHANISCHERNACHWEIS-17. Exclusive serial execution."""
import time
start = time.perf_counter()
import sys
import traceback
import hashlib
from pathlib import Path
from collections import Counter
import numpy as np
from tests import research_compare16 as c

import json
import math
import statistics as st




def critical(df):
    # Integrate the symmetric Student density from 0 to t by Simpson quadrature.
    scale = math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    lo,hi = 0.,6.
    for _ in range(48):
        x = (lo+hi)/2
        h = x/512
        area = scale*h/3*math.fsum((1 if i in (0,512) else 2+2*(i%2))*
                                  (1+(i*h)**2/df)**(-(df+1)/2) for i in range(513))
        if area<(1-.05/12)/2:
            lo=x
        else:
            hi=x
    return (lo+hi)/2


def paired(rows,mode):
    groups = [[100*r['diff'][mode] for r in rows if r['mirror']==flag]
              for flag in (False,True)]
    mean = sum(map(st.mean,groups))/2
    v = [st.variance(g)/len(g) for g in groups]
    se = math.sqrt(sum(v))/2
    result = dict(mean=mean,sd=st.stdev(sum(groups,[])),stratum_sd=list(map(st.stdev,groups)),
                  se=se,decision='open',equivalent=False)
    if se:
        df = sum(v)**2/sum(a*a/(len(g)-1) for a,g in zip(v,groups))
        t = critical(df)
        low,high = mean-t*se,mean+t*se
        result.update(df=df,t=t,low=low,high=high,equivalent=low>-.5 and high<.5,
                      decision='better' if low>0 else 'worse' if high<0 else 'open')
    return result



ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'docs/main17'
ID = 'DEC-MECHANISCHERNACHWEIS-17 c214db0a-725c-43f9-86d4-ba0e246ece4a'
CELLS = ((.75,0),(.75,.25),(.9,0),(.9,.25))
SEED = 'e71d0620405d4102b217b731f82e03a6'
KEYS = [(16,j,k) for j in range(4) for k in range(256)]
LIMIT = 1638400
c.start = start


def guard():
    c.check(time.perf_counter()-start < 3590 and c.peak_working_set()<256*1024**2)


def save(name,data):
    with (OUT/name).open('x') as stream:
        json.dump(data,stream,allow_nan=False,default=float)


def hashes():
    return {str(p.relative_to(ROOT)):c.digest(p) for p in paths}


def trial(key,seen):
    _,j,k = key
    p,e = CELLS[j]
    seed = np.random.SeedSequence(int(SEED,16),spawn_key=key)
    u = np.random.Generator(np.random.PCG64(seed)).random((320,8))
    raw = hashlib.sha256(u.tobytes()).hexdigest()
    c.check(raw not in seen and np.isfinite(u).all() and u.min()>=0 and u.max()<1)
    seen.add(raw)
    events = []
    for x in u.tolist():
        i = 0 if x[0]<.5 else 2
        target = 1 if ((i==0) ^ (k>=128) ^ (x[1]>=p)) else 3
        h = c.H[int(4*x[4])]*(-1 if x[6]<.5 else 1)
        d = c.D[int(3*x[5])]*(-1 if x[7]<.5 else 1)
        events.append((i,h,target,int(2*x[3]),0 if x[2]<e else d))
    events = tuple(events)
    row = dict(cell=j,index=k,mirror=k>=128,raw=raw,times={})
    for m in c.MODES:
        t = time.perf_counter()
        block = list(c.history(events,m,bool(e)))
        row['times'][m] = time.perf_counter()-t
        guard()
        c.check(len(block)==320 and all(r['present']==bool(ev[4]) and
                math.isfinite(sum(r['values'])) for r,ev in zip(block,events)))
        if m=='last':
            last = block
        if m=='infer' and e:
            c.check(block==last)
        row[m] = dict(early=c.totals(block[:64]),main=c.totals(block[64:]))
    row['diff'] = {m:(row['both']['main']['hit']-row[m]['main']['hit'])/256
                   for m in ('sym','last','infer')}
    return row


def describe(rows,w,m):
    totals = Counter()
    for r in rows:
        totals.update(r[m][w])
    n = len(rows)*(64 if w=='early' else 256)
    return dict(totals,n=n,total=totals['hit']/n,
                conditional=totals['hit']/totals['present'] if totals['present'] else None)


def analyze():
    with (OUT/'rows.jsonl').open() as stream:
        rows = [json.loads(line) for line in stream]
    c.check([(r['cell'],r['index'],r['mirror']) for r in rows]==[(j,k,k>=128) for _,j,k in KEYS])
    cells = []
    for j in range(4):
        group = rows[j*256:(j+1)*256]
        out = {name:{w:{m:describe(g,w,m) for m in c.MODES} for w in ('early','main')}
               for name,g in [('all',group),('direct',group[:128]),('mirror',group[128:])]}
        out['primary'] = {m:paired(group,m) for m in ('sym','last','infer')}
        cells.append(out)
        guard()
    times = {m:sum(r['times'][m] for r in rows) for m in c.MODES}
    hits = {m:sum(r[m][w]['hit'] for r in rows for w in ('early','main')) for m in c.MODES}
    save('analysis.json',dict(cells=cells,times=times,hits=hits,
         hits_per_second={m:hits[m]/times[m] for m in c.MODES}))
    return sum(times.values())


def run():
    c.setup(LIMIT,3590)
    c.check(c.digest(Path(c.__file__))=='b13d20656f21180646539ff9be28d7b4678ffb7664a477710772e9b8444161a6')
    original = hashes()
    save('manifest.json',dict(id=ID,python=sys.version,numpy=np.__version__,hashes=original,
         entropy_hex=SEED,keys=KEYS,cells=CELLS,mirror='index>=128',rng='PCG64 320x8 float64',
         limits=[LIMIT,3590,3600,256,1],modes=c.MODES))
    save('consumed.json',dict(id=ID,manifest=c.digest(OUT/'manifest.json'),consumed=True))
    guard()
    init = time.perf_counter()-start
    seen = set()
    with (OUT/'rows.jsonl').open('x') as log:
        for index,key in enumerate(KEYS,1):
            c.check(original==hashes())
            row = trial(key,seen)
            c.check(c.count==1600*index)
            print(json.dumps(row,allow_nan=False,default=float),file=log,flush=True)
            guard()
            if index%128==0:
                print(index,round(time.perf_counter()-start,2),c.peak_working_set(),flush=True)
    c.check(c.count==LIMIT and original==hashes())
    running = analyze()
    digests = {name:c.digest(OUT/name) for name in ('manifest.json','consumed.json','rows.jsonl','analysis.json')}
    c.check(original==hashes())
    guard()
    elapsed = time.perf_counter()-start
    save('complete.json',dict(count=c.count,init=init,elapsed=elapsed,shared=elapsed-init-running,
         peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,hashes=digests))
    guard()
    print('complete',elapsed,c.peak_working_set())


if __name__=='__main__':
    c.check(Path.cwd()==ROOT and not OUT.exists())
    paths = {ROOT/'docs/COMPARE16_PLAN.txt',c.DLL,ROOT/'mcm_field_organism/research_ring.c',Path(__file__).resolve()}
    paths.update(Path(module.__file__).resolve() for name,module in list(sys.modules.items())
                 if name.startswith(('tests.','mcm_field_organism.')) and getattr(module,'__file__',None))
    OUT.mkdir(exist_ok=False)
    try:
        run()
    except BaseException:
        (OUT/'failed.txt').write_text('BLOCKED '+str(c.count)+'\n'+traceback.format_exc(),encoding='utf8')
        raise
