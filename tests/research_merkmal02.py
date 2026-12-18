"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal02')
LIMIT=8864
orders=[(1,2,3,-3,-2,-1),(-1,-2,-3,3,2,1),(1,2,3,-1,-2,-3)]
neutral=[(1,1),(1,-1),(-1,1),(-1,-1)]
stories={'P':[(-1,-1),(1,1),(-3,3)],'N':[(-3,1),(-1,3),(1,-1)]}


def guard():
    c.check(c.count<=LIMIT and clock()-start<178 and c.peak_working_set()<256*1024**2)


def matrix():
    for o,order in enumerate(orders):
        for t,tail in enumerate(([],neutral,neutral[::-1])):
            for label,seq in stories.items():
                data=[tuple(sign(k)*x for x in seq[abs(k)-1]) for k in order]
                yield o,t,label,data+tail
    yield -1,0,'fresh',[]
    yield -1,0,'independent',neutral
    yield -1,0,'zero',neutral+[(1,0)]
    yield -1,0,'missing',neutral+[(1,None)]


def emit(**row):
    print(json.dumps(row,default=float,allow_nan=False),file=log)


def apply(state,local,field,*args):
    end,updated,g,errors,f=joint(state,local,field,*args)
    for v in errors:c.near(v)
    c.minimum=min(c.minimum,min(f.values()))
    return end,updated,g


def probe(label,local,site,fast,last,freq):
    # No hidden value or environmental class in the predictor.
    for x in (1,-1,0,2):
        predictions=[]
        for hidden in (1,-1,None):
            slots=iter((x,hidden))
            visible=next(slots)
            answer=predict(visible,local[site])
            predictions.append(answer)
            c.check(answer==predict(visible,local[site]) and predict(visible,ZERO)==0)
            emit(id=label,commit=answer,visible=visible,branch=len(predictions))
            revealed=next(slots)
            c.check(revealed==hidden)
        c.check(len(set(predictions))==1)
        # Direct readout has no fast input. Project the aligned state onto the same local ledger.
        aligned_state=((0.,)*len(fast),local)
        aligned=predict(x,aligned_state[1][site])
        c.check(aligned==answer)
        emit(id=label,x=x,pred=answer,cut=predict(x,ZERO),fresh=0,aligned=aligned,
             last=sign(x)*last[0],last_y=last[1],frequency=sign(freq),
             phase=2-label[1],L=local[site],margin=local[site][0]-local[site][1],
             fast=fast,hiddenChecks=3)


def history(mode,j,o,t,name,seq):
    label=[mode,j,o,t,name]
    state=c.f.start
    phases=(0,)*4
    local={i:ZERO for i in c.f.indices}
    last=(0,0)
    freq=0
    site=c.f.ids[j]
    trace=[]
    end=j+4*len(seq)
    for n in range(end+1):
        tick=10*n
        base,step,cfg=c.contact(tick,0)
        plan=prepare(state,phases,base,step,cfg)
        c.inspect(plan.cue)
        delta,old,err,total=passive(state,plan)
        c.count+=1
        guard()
        c.near(err)
        c.near(total)
        c.check(all(map(math.isfinite,delta.values())))
        plan,scores=c.focus(state,plan,delta,cfg)
        c.check(plan.phase==n%4 and all(map(math.isfinite,scores)))
        phases=plan.phases
        if mode=='pair':
            check,local,g=apply(state,local,plan.cue.state.field)
            c.check(g==0)
            for e,f in zip(check.edges,plan.cue.state.edges,strict=True):
                for key in ('forward','reverse','refractory'):
                    c.near(getattr(e,key)-getattr(f,key))
        cue=plan.cue.state
        fast=tuple(v.activation for v in cue.field.layer.neurons)
        c.check(all(map(math.isfinite,fast)))
        trace.append((fast,cue.edges,phases,plan.selected,scores))
        if plan.phase==j:c.check(plan.selected==site)
        if n==end:
            probe(label,local,site,fast,last,freq)
            return trace
        pair=seq[(n-j)//4] if plan.phase==j else (0,0)
        calls=[]
        def read(key,s):
            c.check(key==plan.selected and s==len(calls) and s<2 and pair[s] is not None)
            calls.append(s)
            return pair[s]/256
        details=c.contact(tick+5)
        if pair[1] is None:
            values=(read(site,0),)
            raw=c.advance(cue,*details,{site:values[0]})
        else:
            raw,values=receive(plan,*details,read)
        c.inspect(raw)
        c.check(calls==list(range(len(values))))
        before=local[site]
        if mode=='pair':
            state,local,g=apply(cue,local,raw.state.field,delta,plan.selected,values)
        else:
            state=acquire(plan,delta,raw,values,details[1]).state
            free(state,local)
            g=0.
        if len(values)==2 and all(values):
            last=(sign(values[0])*sign(values[1]),sign(values[1]))
            freq+=sign(values[1])
        else:
            c.check(g==0)
        if plan.phase==j:
            emit(id=label,n=n,values=values,before=before,carry=B*sum(before[:2]),
                 g=g,L=local[site],free=free(state,local)[site],q=list(c.weights(state).values()))
        c.check(all(math.isfinite(v.activation) for v in state.field.layer.neurons))
        trace.append((tuple(v.activation for v in state.field.layer.neurons),state.edges))


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        paths=[Path(__file__),Path('mcm_field_organism/research_merkmal02.py'),
               Path('docs/MERKMAL02_PLAN.txt'),Path('mcm_field_organism/research_shared19.py'),c.DLL]
        (OUT/'consumed.json').write_text(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-02-EINMAL',
             task='b3b9e202-5b7d-4bc5-9a3e-c3e605a27ea5',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,178)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with (OUT/'rows.jsonl').open('x') as log:
            for mode in ('sum','pair'):
                for j in (1,3):
                    for o,t,name,seq in matrix():
                        trace=history(mode,j,o,t,name,seq)
                        if name=='P':prior=trace
                        if name=='N':
                            emit(id=[mode,j,o,t,name],equalTrace=trace==prior)
                            if mode=='sum':c.check(trace==prior)
                        guard()
        c.check(c.count==LIMIT)
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                    minimum=c.minimum,worst=c.worst,sha=c.digest(OUT/'rows.jsonl'))
        guard()
        (OUT/'complete.json').write_text(json.dumps(report,default=float,allow_nan=False))
        print(report)
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
