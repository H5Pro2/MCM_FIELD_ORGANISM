"""Single deterministic retention study. No detail reads after acquisition."""
import time
start = time.perf_counter()
import json
import math
import os
from pathlib import Path
import traceback
from dataclasses import replace

from mcm_field_organism.research_directed_flow import advance_directed
from mcm_field_organism.research_detail_loop import prepare,receive
from tests.test_research_detail_loop import contact
from tests.test_research_directed_detail import DirectedDetailTests,D
from tests.test_neutral_local_field_substrate import activation,distribution
from tests.test_research_comparison import peak_working_set

OUT = Path(__file__).resolve().parents[1]/"docs/rest11"
count = 0
error = 0.
minimum = 1.


def require(ok):
    if not ok:
        raise ArithmeticError("Rest study contract")


def checked(result):
    global count,error,minimum
    count += 1
    require(count<=740 and time.perf_counter()-start<178 and peak_working_set()<256*1024**2)
    ledger = result.state.anatomy().local_ledgers()
    errors = [result.local_error,result.global_error,abs(sum(result.net))]
    for row in ledger:
        require(math.isfinite(row.free) and row.free>=0)
        minimum = min(minimum,row.free)
        errors.append(abs(row.residual))
    require(all(math.isfinite(v) and v<=1e-12 for v in errors))
    require(all(math.isfinite(v) for v in (*activation(result.state.field),*result.positive_in)))
    error = max(error,*errors)
    return result.state


def study(a):
    f = DirectedDetailTests()
    f.setUp()
    state,phases = f.start,(0,)*4
    for n in range(24):
        i = 2*(n%2)
        plan = prepare(state,phases,*contact(10*n,i))
        checked(plan.cue)
        phases = plan.phases
        target = f.ids[a if i==0 else 4-a]
        result,_ = receive(plan,*contact(10*n+5),
                           lambda addr,s: D if addr==target and s==n//2%2 else 0.)
        state = checked(result)
    require(phases==(0,)*4)
    original = state
    for kind in ("zero","absent"):
        state = original
        for n in range(129):
            tick = 240+5*n
            if n:
                base,step,config = contact(tick-5)
                if kind=="absent":
                    base = distribution(tick-5,tick,"absent"+str(tick),None)
                previous = state
                state = checked(advance_directed(state,base,step,config,{}))
                for e,b,o in zip(state.edges,previous.edges,original.edges,strict=True):
                    for q,q0 in ((e.forward,o.forward),(e.reverse,o.reverse)):
                        require(math.isclose(q,q0*math.exp(-.15*n),rel_tol=1e-12))
                    expected = math.exp(-.1)*b.refractory+(1-math.exp(-.15))*(b.forward+b.reverse)
                    require(math.isclose(e.refractory,expected,rel_tol=1e-12,abs_tol=1e-20))
            if n not in (0,4,16,32,64,128) or (n==0 and kind=="absent"):
                continue
            removed = replace(state,edges=tuple(replace(e,forward=0.,reverse=0.,
                refractory=e.refractory+e.forward+e.reverse) for e in state.edges))
            q = {}
            for e in state.edges:
                i,j = f.indices[e.first],f.indices[e.second]
                q[i,j],q[j,i] = e.forward,e.reverse
            z = activation(state.field)
            row = dict(a=a,rest=kind if n else "common",n=n,z=z.tolist(),
                       span=float(max(z)-min(z)),q=[q[0,a],q[2,4-a]],
                       u=[e.refractory for e in state.edges],
                       free=[r.free for r in state.anatomy().local_ledgers()])
            require(min(row['q'])>0)
            for key,pre in (("learned",state),("removed",removed),("empty",f.start)):
                row[key]=[]
                for i in (0,2):
                    plan = prepare(pre,phases,*contact(tick,i))
                    checked(plan.cue)
                    require(plan.phase==0)
                    gap = abs(plan.inflow[0]-plan.inflow[1])
                    chosen = f.indices[plan.selected]
                    if key!="learned":
                        require(gap==0 and chosen==1 and max(plan.inflow)==0)
                    row[key].append(dict(source=i,flow=plan.inflow,choice=chosen,
                                         gap=gap,radius=gap/2,ulp=math.ulp(max(plan.inflow))))
            with (OUT/"rows.jsonl").open("a") as out:
                print(json.dumps(row,allow_nan=False),file=out)
            print(a,kind,n,max(abs(z)),row['span'],row['q'],
                  [(r['choice'],r['flow']) for r in row['learned']],flush=True)


if __name__=="__main__":
    require(all(os.environ[k]=='1' for k in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS')))
    OUT.mkdir(exist_ok=False)
    (OUT/"consumed.txt").write_text("DEC-MECHANISCHERNACHWEIS-11 cc09ddbb-addc-4ffb-8a74-5baf021af695 740 contacts")
    try:
        study(1)
        study(3)
        require(count==740)
        summary = dict(contacts=count,seconds=time.perf_counter()-start,
                       peak=peak_working_set(),max_error=error,min_free=minimum)
        (OUT/"complete.json").write_text(json.dumps(summary))
        print(summary)
    except BaseException:
        (OUT/"failed.txt").write_text(str(count)+traceback.format_exc())
        raise
