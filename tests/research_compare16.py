"""DEC-MECHANISCHERNACHWEIS-16. Serial comparison and deterministic check."""
import time
start = time.perf_counter()
import os
import json
import math
import traceback
from pathlib import Path
from mcm_field_organism.research_symmetric import symmetric
from mcm_field_organism.research_change import response,focus,acquire
from collections import Counter

from tests.test_research_detail_loop import contact
from tests.test_research_directed_detail import DirectedDetailTests,BETA,ALPHA
from tests.test_research_comparison import peak_working_set
from tests.test_neutral_local_field_substrate import distribution,activation
from mcm_field_organism.research_fast_ring import fast_loop
from tests.research_pilot09 import digest,DLL,EXPECTED

OUT = Path(__file__).resolve().parents[1]/'docs/compare16'
H = (.025,.05,.1,.2)
D = (1,2,4)

count = 0
worst = 0.
minimum = 1.


def check(ok):
    if not ok:
        raise ArithmeticError("Polarity contract")


def near(v):
    global worst
    check(math.isfinite(v) and abs(v)<=1e-12)
    worst = max(worst,abs(v))


def inspect(step):
    global count,minimum
    count += 1
    check(count<=limit and time.perf_counter()-start<deadline and peak_working_set()<256*1024**2)
    near(step.local_error)
    near(step.global_error)
    near(sum(step.net))
    for r in step.state.anatomy().local_ledgers():
        near(r.residual)
        check(math.isfinite(r.free) and r.free>=0)
        minimum = min(minimum,r.free)


def weights(state):
    q = {}
    for edge in state.edges:
        i,j = f.indices[edge.first],f.indices[edge.second]
        q[i,j],q[j,i] = edge.forward,edge.reverse
    return q


MODES = ('sym','both','last','infer','balanced')


def setup(max_steps, seconds):
    global f,prepare,receive,advance,limit,deadline
    limit,deadline = max_steps,seconds
    check(digest(DLL)==EXPECTED and all(os.environ[k]=='1' for k in
          ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS')))
    prepare,receive = fast_loop()
    advance = prepare.__globals__['advance_directed']
    f = DirectedDetailTests()
    f.setUp()


def history(events, mode, absence):
    check(mode in MODES)
    state,phases = f.start,(0,)*4
    local = [0]*4
    memory = [None]*4
    previous = None
    for n,event in enumerate(events):
        i,h = event[:2]
        check(i in (0,2) and abs(h) in H)
        base = tuple(h if j==i else 0. for j in range(4))
        phase = local[i]
        local[i] = (phase+1)%4
        field = mode in ('sym','both')
        gap = None
        if field:
            t = n*10
            step,cfg = contact(t)[1:]
            cue = distribution(t,t+5,f"frame{t}",base)
            plan = prepare(state,phases,cue,step,cfg)
            inspect(plan.cue)
            if mode=='both':
                passive = advance(state,*contact(t),{})
                inspect(passive)
                delta = response(plan,passive)
                plan,scores = focus(state,plan,delta,cfg)
            else:
                plan,scores = symmetric(state,plan,cfg)
            gap = abs(scores[0]-scores[1])
            phases = plan.phases
            choice = f.indices[plan.selected]
            check(plan.phase==phase and math.isfinite(gap) and
                  choice==(phase if phase%2 else 1+2*int(scores[1]>scores[0])))
        else:
            choice = phase if phase%2 else (phase+1 if mode=='balanced' else memory[i] or 1)
        address = f.ids[choice]
        target,slot,d = event[2:]
        check(target in (1,3) and slot in (0,1) and (abs(d) in D or (absence and d==0)))
        reads = []
        def read(key,s):
            check(key==address and s==len(reads) and s<2)
            reads.append(s)
            return d/255 if key==f.ids[target] and slot==s else 0.
        sources = []
        if field:
            detail = contact(t+5)
            result,values = receive(plan,*detail,read)
            if mode=='both':
                result = acquire(plan,delta,result,values,detail[1])
            inspect(result)
            state = result.state
            before = weights(plan.cue.state)
            for (k,j),q in weights(state).items():
                gain = q-BETA*before[k,j]
                check(gain>=-1e-12)
                if gain>0:
                    check(j==choice and any(values))
                    sources.append(k)
        else:
            values = tuple(read(address,s) for s in (0,1))
            if mode!='balanced':
                if any(values):
                    memory[i] = choice
                elif mode=='infer' and not absence:
                    memory[i] = 4-choice
        hit = any(values)
        check(reads==[0,1] and hit==(d!=0 and target==choice))
        yield dict(i=i,phase=phase,choice=choice,values=values,memory=memory[i],
                   present=d!=0,hit=hit,negative=sum(values)<0,repeat=i==previous,
                   tie=gap==0 and not phase%2,wrong=sum(k!=i for k in sources),
                   missed=field and hit and i not in sources)
        previous = i


def totals(rows):
    c = Counter()
    for r in rows:
        c.update({k:int(r[k]) for k in ('present','hit','negative','repeat','tie','wrong','missed')})
        kind = 'search' if r['phase']%2 else 'focus'
        c[kind]+=1
        c[kind+'_hit']+=int(r['hit'])
        c['repeat_hit']+=int(r['repeat'] and r['hit'])
    return c


def test():
    setup(1920,178)
    init = time.perf_counter()-start
    timings = Counter()
    out = {}
    with (OUT/'rows.jsonl').open('x') as log:
        for b in range(4):
            events = []
            for n in range(96):
                i = 0 if 'ACCCAACAAACCACAC'[(n+b)%16]=='A' else 2
                h = H[(n+n//5+b)%4]*(-1 if n%3 else 1)
                target = 1 if (i==0) ^ (b>=2) ^ (n%7==1) else 3
                d = 0 if b%2 and n%5==2 else D[n%3]*(1 if n%4==1 else -1)
                events.append((i,h,target,n%2,d))
            block = {}
            for m in MODES:
                then = time.perf_counter()
                rows = list(history(events,m,bool(b%2)))
                timings[m]+=time.perf_counter()-then
                block[m] = rows
                out[b,m] = totals(rows)
                check(out[b,m]['negative'] and out[b,m]['repeat'])
                print(json.dumps([b,m,rows],allow_nan=False,default=float),file=log)
                check(peak_working_set()<256*1024**2 and time.perf_counter()-start<178)
            check((block['last']==block['infer'])==bool(b%2))
            check(any(x['values']!=y['values'] for x,y in zip(block['last'],block['balanced'])))
    check(count==1920)
    elapsed = time.perf_counter()-start
    report = dict(count=count,init=init,elapsed=elapsed,shared=elapsed-init-sum(timings.values()),
                  times=timings,peak=peak_working_set(),worst=worst,minimum=minimum,
                  totals={m:sum((out[b,m] for b in range(4)),Counter()) for m in MODES},
                  sha256=digest(OUT/'rows.jsonl'))
    (OUT/'complete.json').write_text(json.dumps(report,allow_nan=False,default=float))
    print(report)


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('DEC-MECHANISCHERNACHWEIS-16 e71d0620-405d-4102-b217-b731f82e03a6 '+digest(Path(__file__)))
    try:
        test()
    except BaseException:
        (OUT/'failed.txt').write_text(str(count)+traceback.format_exc())
        raise
