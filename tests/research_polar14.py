"""DEC-MECHANISCHERNACHWEIS-14. One fixed polarity experiment."""
import time
start = time.perf_counter()
import os
import json
import math
import traceback
from pathlib import Path
from mcm_field_organism.research_symmetric import symmetric
from itertools import product

from tests.test_research_detail_loop import contact
from tests.test_research_directed_detail import DirectedDetailTests,BETA,ALPHA
from tests.test_research_comparison import peak_working_set
from tests.test_neutral_local_field_substrate import distribution,activation
from mcm_field_organism.research_fast_ring import fast_loop
from tests.research_pilot09 import digest,DLL,EXPECTED

OUT = Path(__file__).resolve().parents[1]/'docs/polar14'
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
    check(count<=4608 and time.perf_counter()-start<298 and peak_working_set()<256*1024**2)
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


def pair(snapshot,n,a,i,h,d,kind,mode='flow'):
    state,phases = snapshot
    tick = n*10
    base = distribution(tick,tick+5,f"frame{tick}",tuple(h if k==i else 0. for k in range(4)))
    plan = prepare(state,phases,base,*contact(tick)[1:],policy='cut' if mode=='cut' else 'flow')
    inspect(plan.cue)
    z = activation(plan.cue.state.field)
    q = weights(state)
    def component(j,s):
        return float(sum(q[k,j]*max(0.,max(0.,s*z[k])-max(0.,s*z[j])) for k in (0,2)))
    pos,neg = ([component(j,s) for j in (1,3)] for s in (1,-1))
    for j in (1,3):
        near(plan.inflow[j//2]-pos[j//2])
        idx = next(k for k,node in enumerate(plan.cue.state.field.layer.neurons)
                   if node.neuron_id==f.ids[j])
        near(plan.cue.net[idx]-(pos[j//2]-neg[j//2]))
    scores = plan.inflow if mode=='flow' else (0.,0.)
    if mode=='sym':
        plan,scores = symmetric(state,plan,contact(tick)[2])
        for x,p,m in zip(scores,pos,neg):
            near(x-p-m)
    check(plan.phase==(n//2)%4)
    choice = f.indices[plan.selected]
    if not plan.phase%2:
        check(choice==(3 if scores[1]>scores[0] else 1))
    else:
        check(choice==plan.phase)
    target = a if i==0 else 4-a
    calls = []
    def read(key,s):
        calls.append((key,s))
        return d/255 if key==f.ids[target] and s==n//2%2 else 0.
    result,values = receive(plan,*contact(tick+5),read)
    inspect(result)
    check(calls==[(plan.selected,0),(plan.selected,1)] and any(values)==(choice==target))
    pre = plan.cue.state
    free = {f.indices[r.node_id]:r.free for r in pre.anatomy().local_ledgers()}
    before,after = weights(pre),weights(result.state)
    gains = {}
    for (k,j),v in after.items():
        gain = v-BETA*before[k,j]
        expected = 0.
        if j==choice:
            expected = ALPHA*max(0.,(abs(z[k])-abs(z[2-k]))/2)*abs(sum(values))*min(free[k],free[j])
        near(gain-expected)
        if gain>0:
            gains[str(k)+str(j)]=gain
    row = dict(kind=kind,mode=mode,a=a,n=n,i=i,h=h,d=d,phase=plan.phase,
               q=[q[k,j] for k in (0,2) for j in (1,3)],gains=gains,
               pos=plan.inflow,neg=neg,z=z.tolist(),scores=scores,gap=abs(scores[0]-scores[1]),
               choice=choice,target=target,values=values,hit=any(values))
    print(json.dumps(row,allow_nan=False,default=float),file=log)
    return result.state,plan.phases


def study(a):
    for mixed,flip,mode in product((False,True),(1,-1),('flow','sym','cut')):
        snapshot = f.start,(0,)*4
        for n in range(96):
            k,r = divmod(n,2)
            h = H[(k+k//4+r)%4]*flip
            d = D[(k+r)%3]*flip
            if mixed:
                if (k+2*r)%5 in (0,1):
                    h = -h
                if (k+r)%7<3:
                    d = -d
            snapshot = pair(snapshot,n,a,2*r,h,d,('mix' if mixed else 'uni')+str(flip),mode)


if __name__=='__main__':
    check(digest(Path(__file__).with_name("research_polar13.py"))==
          "3a6c5f31f068ac7f11b13e9354694f425edd888a391d825933ebbf29319e2a2a")
    check(digest(DLL)==EXPECTED and all(os.environ[k]=='1' for k in
          ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS')))
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('DEC-MECHANISCHERNACHWEIS-14 ee0df091-09f2-4db1-ac6a-7d083c131c7c '+digest(Path(__file__)))
    try:
        prepare,receive = fast_loop()
        f = DirectedDetailTests()
        f.setUp()
        with (OUT/'rows.jsonl').open('x') as log:
            study(1)
            study(3)
        check(count==4608)
        result = dict(count=count,seconds=time.perf_counter()-start,peak=peak_working_set(),
                      worst=worst,min_free=minimum,sha256=digest(OUT/'rows.jsonl'))
        (OUT/'complete.json').write_text(json.dumps(result,allow_nan=False,default=float))
        print(result)
    except BaseException:
        (OUT/'failed.txt').write_text(str(count)+traceback.format_exc())
        raise
