"""DEC-MECHANISCHERNACHWEIS-13. One fixed polarity experiment."""
import time
start = time.perf_counter()
import os
import json
import math
import traceback
from pathlib import Path
from dataclasses import replace
from itertools import product

from tests.test_research_detail_loop import contact
from tests.test_research_directed_detail import DirectedDetailTests,BETA,ALPHA
from tests.test_research_comparison import peak_working_set
from tests.test_neutral_local_field_substrate import distribution,activation
from mcm_field_organism.research_fast_ring import fast_loop
from tests.research_pilot09 import digest,DLL,EXPECTED

OUT = Path(__file__).resolve().parents[1]/'docs/polar13'
H = (.025,.05,.1,.2)
D = (1,2,4)
MATRIX = list(product(H,D,(1,-1),(1,-1)))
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
    check(count<=2816 and time.perf_counter()-start<298 and peak_working_set()<256*1024**2)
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
    choice = f.indices[plan.selected]
    if not plan.phase%2:
        check(choice==(3 if mode!='cut' and plan.inflow[1]>plan.inflow[0] else 1))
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
               pos=plan.inflow,neg=neg,gap=abs(plan.inflow[0]-plan.inflow[1]),
               choice=choice,target=target,values=values,hit=any(values))
    print(json.dumps(row,allow_nan=False,default=float),file=log)
    return result.state,plan.phases


def study(a):
    for h,d,s,t in MATRIX:
        snapshot = f.start,(0,)*4
        for n in range(8):
            snapshot = pair(snapshot,n,a,2*(n%2),s*h,t*d,'train')
        for i in (0,2):
            pair(snapshot,8,a,i,s*h,t*d,'same')
        if (h,d,s,t)==(.1,2,1,1):
            reference = snapshot
    removed = replace(reference[0],edges=tuple(replace(e,forward=0.,reverse=0.,
                      refractory=e.refractory+e.forward+e.reverse) for e in reference[0].edges))
    for h,d,s,t in MATRIX:
        for i in (0,2):
            pair(reference,8,a,i,s*h,t*d,'probe')
            if (d,t)==(2,1):
                pair(reference,8,a,i,s*h,t*d,'probe','cut')
                pair((removed,reference[1]),8,a,i,s*h,t*d,'probe','removed')
    for flip in (1,-1):
        snapshot = f.start,(0,)*4
        for n in range(48):
            k = n//2
            h = H[k%4]*(1 if k%3 else -1)*flip
            d = D[k%3]*(1 if k%5<2 else -1)*flip
            snapshot = pair(snapshot,n,a,2*(n%2),h,d,'vary'+str(flip))


if __name__=='__main__':
    check(digest(Path(__file__).with_name("research_polar12.py"))==
          "3f13e6985e4a8b0312fcabfaf36ff43580a16d1db6a72d725f2abf46fae90267")
    check(digest(DLL)==EXPECTED and all(os.environ[k]=='1' for k in
          ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS')))
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('86ae7376-5484-41ea-9f11-4387d4625fca '+digest(Path(__file__)))
    try:
        prepare,receive = fast_loop()
        f = DirectedDetailTests()
        f.setUp()
        with (OUT/'rows.jsonl').open('x') as log:
            study(1)
            study(3)
        check(count==2816)
        result = dict(count=count,seconds=time.perf_counter()-start,peak=peak_working_set(),
                      worst=worst,min_free=minimum,sha256=digest(OUT/'rows.jsonl'))
        (OUT/'complete.json').write_text(json.dumps(result,allow_nan=False,default=float))
        print(result)
    except BaseException:
        (OUT/'failed.txt').write_text(str(count)+traceback.format_exc())
        raise
