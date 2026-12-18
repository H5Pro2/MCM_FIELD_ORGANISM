"""DEC-MECHANISCHERNACHWEIS-25. Independent turnover study."""
from time import perf_counter as clock
start = clock()
from collections import Counter
from tests.research_turn25_analysis import analyze
from pathlib import Path
import math, json, traceback
from tests import research_compare16 as c
from tests.test_research_directed_detail import BETA
from mcm_field_organism.research_shared19 import measured_loop

OUT = Path('docs/turn25')
from mcm_field_organism.research_turn24 import turnover
import gzip
fields=('base','Z','G')
limits=1474560
times={m:Counter() for m in fields}


def guard():
    c.check(c.count<=limits and clock()-start<3590 and c.peak_working_set()<256*1024**2)


def inspect(step):
    c.inspect(step)
    c.check(all(map(math.isfinite,[*step.net,*step.positive_in,
            *(n.activation for n in step.state.field.layer.neurons)])))


def observe(arm,n,state,phases,ev):
    i,h=ev[:2]
    tick=n*10
    prepare,receive,passive,acquire=loops[arm]
    base=c.distribution(tick,tick+5,f'frame{tick}',tuple(h if j==i else 0. for j in range(4)))
    _,step,cfg=c.contact(tick)
    plan=prepare(state,phases,base,step,cfg)
    inspect(plan.cue)
    delta,old,local,glob=passive(state,plan)
    c.count+=1
    guard()
    c.near(local)
    c.near(glob)
    c.check(all(map(math.isfinite,[*delta.values(),*old.values()])))
    plan,scores=c.focus(state,plan,delta,cfg)
    p=plan.phase
    choice=c.f.indices[plan.selected]
    c.check(all(map(math.isfinite,scores)) and choice==(p if p%2 else 1+2*int(scores[1]>scores[0])))
    target,slot,d=ev[2:]
    calls=[]
    def read(key,s):
        c.check(key==plan.selected and s==len(calls) and s<2)
        calls.append(s)
        return d/255 if choice==target and s==slot else 0.
    detail=c.contact(tick+5)
    result,values=receive(plan,*detail,read)
    result=acquire(plan,delta,result,values,detail[1])
    inspect(result)
    c.check(calls==[0,1] and any(values)==(choice==target and d!=0))
    regular=result.state
    state,x,g=turnover(arm,state,plan.cue.state,regular,delta,plan.selected,values,BETA)
    c.check(state.field is regular.field)
    if not any(x.values()): c.check(state.edges==regular.edges)
    residual=[]
    for e,f in zip(state.edges,regular.edges,strict=True):
        diff=e.forward+e.reverse+e.refractory-(f.forward+f.reverse+f.refractory)
        c.near(diff)
        residual.append(diff)
    c.near(sum(residual))
    free=[]
    for u,v in zip(state.anatomy().local_ledgers(),regular.anatomy().local_ledgers(),strict=True):
        c.near(u.free-v.free)
        c.near(u.residual)
        c.check(u.free>=0)
        free.append(u.free)
    def sparse(mapping):
        return {str(c.f.indices[r])+str(c.f.indices[j]):v for (r,j),v in mapping.items() if v}
    q=c.weights(state)
    for (r,j),v in x.items():
        if v and arm=='G':
            c.check(any(t==r and k!=j and w>=v for (t,k),w in g.items()))
        if v and arm=='Z':
            c.check(tuple(values)==(0.,0.) and j==plan.selected)
    data=dict(q=[q[key] for key in order],R=[e.refractory for e in state.edges],
              free=free,x=sparse(x),g=sparse(g),scores=scores,choice=choice)
    return (state,plan.phases),p,data


order=[(i,j) for i in range(4) for j in range(4) if (i+j)%2]
import hashlib,sys
import numpy as np

ID='DEC-MECHANISCHERNACHWEIS-25 cf107f20-aa34-4ea8-894a-72920d9f4d62'
seed=ID.split()[1].replace('-','')
cells=[(0,0),(0,.25),(.05,0),(.05,.25)]
keys=[(25,j,k) for j in range(4) for k in range(128)]


def save(name,obj):
    with (OUT/name).open('x') as out:
        json.dump(obj,out,allow_nan=False,default=float)


def trial(key,seen,log):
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
        flip=i==2 and x[8]<cells[j][0]
        if flip:
            pref=4-pref
        preferred=a if i==0 else pref
        target=preferred if x[1]<.9 else 4-preferred
        h=c.H[int(4*x[4])]*(-1 if x[6]<.5 else 1)
        d=c.D[int(3*x[5])]*(-1 if x[7]<.5 else 1)
        events.append((i,h,target,int(2*x[3]),0 if x[2]<cells[j][1] else d))
        truth.append((preferred,flip))
    events=tuple(events)
    states={m:(c.f.start,(0,)*4) for m in fields}
    memories=[c.history(events,m,bool(cells[j][1])) for m in ('last','infer')]
    for n,ev in enumerate(events):
        controls=[next(g) for g in memories]
        if cells[j][1]:
            c.check(controls[0]==controls[1])
        p=controls[0]['phase']
        data={}
        for m in fields:
            states[m],phase,data[m]=observe(m,n,*states[m],ev)
            c.check(phase==p==controls[1]['phase'])
        row=dict(key=key,n=n,event=ev,truth=truth[n],phase=p,fields=data,
                 memories=[v['choice'] for v in controls])
        line=json.dumps(row,allow_nan=False,default=float,separators=(',',':'))
        parsed=json.loads(line)
        for m in fields:
            weights=c.weights(states[m][0])
            c.check(parsed['fields'][m]['q']==[weights[ij] for ij in order])
        print(line,file=log)
    return dict(key=key,raw=raw,mirror=k>=64)


def streamhash(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def run():
    global loops
    c.start=start
    c.setup(1474560,3590)
    loops={m:measured_loop(times[m],True,True) for m in fields}
    paths={Path('tests/research_turn25_analysis.py').resolve(),Path(__file__).resolve(),c.DLL,Path('docs/TURN25_PLAN.txt').resolve(),
           Path('docs/COMPARE16_PLAN.txt').resolve(),Path('tests/research_turn24.py').resolve(),
           Path('mcm_field_organism/research_ring.c').resolve()}
    paths.update(Path(v.__file__).resolve() for k,v in list(sys.modules.items())
                 if k.startswith(('tests.','mcm_field_organism.')) and getattr(v,'__file__',None))
    def hashes():
        return {str(p.relative_to(Path.cwd())):c.digest(p) for p in paths}
    original=hashes()
    save('manifest.json',dict(id=ID,seed=seed,order=order,keys=keys,cells=cells,hashes=original,
         numpy=np.__version__,python=sys.version,limits=[1474560,3590,3600,256,1]))
    save('consumed.json',dict(id=ID,consumed=True,manifest=c.digest(OUT/'manifest.json')))
    guard()
    init=clock()-start
    seen=set()
    with gzip.open(OUT/'rows.jsonl.gz','xt',compresslevel=1) as log, (OUT/'index.jsonl').open('x') as idx:
        for index,key in enumerate(keys,1):
            c.check(hashes()==original)
            row=trial(key,seen,log)
            c.check(c.count==2880*index)
            print(json.dumps(row,allow_nan=False,default=float),file=idx,flush=True)
            guard()
            if index%64==0:
                print(index,clock()-start,c.peak_working_set(),flush=True)
    c.check(c.count==1474560 and hashes()==original)
    guard()
    save('result.json',analyze(OUT,json.loads((OUT/'manifest.json').read_text()),guard))
    guard()
    save('complete.json',dict(count=c.count,elapsed=clock()-start,init=init,
         peak=c.peak_working_set(),minimum=c.minimum,worst=c.worst,
         hashes={n:streamhash(OUT/n) for n in ('result.json','rows.jsonl.gz','index.jsonl','manifest.json','consumed.json')}))
    guard()


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        run()
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
