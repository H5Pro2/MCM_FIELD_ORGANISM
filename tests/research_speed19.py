"""DEC-MECHANISCHERNACHWEIS-19. Exclusive deterministic measurement."""
from time import perf_counter as clock
start = clock()
from collections import Counter
from fractions import Fraction
from pathlib import Path
import math, json, traceback
from tests import research_compare16 as c
from tests.test_research_directed_detail import BETA
from mcm_field_organism.research_shared19 import measured_loop

OUT = Path('docs/speed19')
arms = ('sym','ref','fair','both')
times = {m:Counter() for m in arms}
worst = 0.
tiny = 0
smallest = 1.
checks = 0.
hits = Counter()


def guard():
    c.check(clock()-start<298 and c.peak_working_set()<256*1024**2)


def event(b,n):
    i = 2*(n%2) if n<24 else (2 if n<112 else 2*((n-112)%7 in (1,2,5)))
    h = c.H[(n+2+b//2)%4]*(-1 if (n+b)%2 else 1)
    target = 1 if (i==0) ^ bool(b%2) ^ ((n+2*b)%13==4) else 3
    d = 0 if (n+b)%10==6 else c.D[(n+b)%3]*(-1 if n%5<2 else 1)
    return i,h,target,n%2,d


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
        c.check(c.count<=19200)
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
    return (result.state,plan.phases),(plan.phases,plan.phase,choice,values,any(values)),v


def test():
    global loops,worst,checks
    c.start=start
    c.setup(19200,298)
    loops={m:measured_loop(times[m],m in ('ref','both'),m in ('fair','both')) for m in arms}
    init=clock()-start
    with (OUT/'blocks.jsonl').open('x') as log:
        for b in range(12):
            states={m:(c.f.start,(0,)*4) for m in arms}
            for n in range(160):
                ev=event(b,n)
                rows={}
                for j in range(4):
                    m=arms[(b+n+j)%4]
                    states[m],disc,v=run_one(m,n,ev,states[m])
                    rows[m]=(disc,v)
                t=clock()
                for m in arms[2:]:
                    c.check(rows[m][0]==rows['sym' if m=='fair' else 'ref'][0])
                    diff=max(abs(a-z) for a,z in zip(rows[m][1],rows['sym' if m=='fair' else 'ref'][1],strict=True))
                    worst=max(worst,diff)
                    c.near(diff)
                checks+=clock()-t
            print(json.dumps(dict(b=b,times=times,hits=hits,worst=worst,count=c.count)),file=log,flush=True)
    guard()
    c.check(c.count==19200)
    report=dict(count=c.count,times=times,hits=hits,checks=checks,worst=worst,
                residual=c.worst,minimum=c.minimum,tiny=tiny,smallest=smallest if tiny else None,
                peak=c.peak_working_set(),init=init,elapsed=clock()-start,sha=c.digest(OUT/'blocks.jsonl'))
    (OUT/'complete.json').write_text(json.dumps(report,allow_nan=False,default=float))
    print(report)


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('DEC-MECHANISCHERNACHWEIS-19 65ceb802-368d-49e3-8b1c-b24abf0cab54 '+c.digest(Path(__file__))+' '+c.digest(Path('mcm_field_organism/research_shared19.py')))
    try:
        test()
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
