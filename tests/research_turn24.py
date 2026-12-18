"""DEC-MECHANISCHERNACHWEIS-24. Continuous, immutable branch points."""
from time import perf_counter as clock
start = clock()
from collections import Counter
import json,traceback,math
from pathlib import Path
from tests import research_compare16 as c
from tests.test_research_directed_detail import BETA
from mcm_field_organism.research_shared19 import measured_loop

OUT=Path('docs/turn24')
from mcm_field_organism.research_turn24 import turnover,book
fields=('base','Z','G')
arms=fields+('last','infer')
LIMIT=(72+2*3*5*64)*9+2*3*3*4



def guard():
    c.check(c.count<=LIMIT and clock()-start<298 and c.peak_working_set()<256*1024**2)


def pair(snapshot,arm,a,outage,phase,branch,n):
    state,phases,memory,tick=snapshot
    train=branch=='train'
    i=2*(n%2)
    own=n//2+1
    k=own-1+(0 if train else 16+a)
    h,d=.1,2
    if not train and i==2 and own<=2:
        h,d=((.025,1),(.1,2),(.2,4))[phase]
    if not train and own>2:
        h=c.H[(k+k//4+i)%4]
        d=c.D[(k+i)%3]
    if k%2: h=-h
    if k%3: d=-d
    missing=not train and outage and i==2 and own==5
    if not train and outage and i==2 and own in (2,3,4,6): d=0
    base=c.distribution(tick,tick+5,f'frame{tick}',tuple(h if j==i else 0. for j in range(4)))
    field=arm in fields
    scores=None
    if field:
        prepare,receive,passive,acquire=loops[arm]
        _,step,cfg=c.contact(tick)
        plan=prepare(state,phases,base,step,cfg)
        c.inspect(plan.cue)
        delta,old,local,glob=passive(state,plan)
        c.count+=1
        guard()
        c.near(local)
        c.near(glob)
        c.check(all(map(math.isfinite,delta.values())))
        plan,scores=c.focus(state,plan,delta,cfg)
        p=plan.phase
        phases=plan.phases
        choice=c.f.indices[plan.selected]
        c.check(all(map(math.isfinite,scores)) and choice==(p if p%2 else 1+2*int(scores[1]>scores[0])))
    else:
        p=phases[i]
        phases=tuple((v+int(j==i))%4 for j,v in enumerate(phases))
        choice=p if p%2 else memory[i] or 1
    c.check(p==k%4)
    changed=(branch=='switch' and own<=16) or (branch=='one' and own==1) or (branch=='two' and own<=2)
    target=a if i==0 or changed else 4-a
    calls=[]
    def read(key,s):
        c.check(key==c.f.ids[choice] and s==len(calls))
        calls.append(s)
        return d/255 if choice==target and s==k%2 else 0.
    extra={}
    gains={}
    q=None
    fast=None
    if field:
        detail=c.contact(tick+5)
        if missing:
            values=()
            result=advance(plan.cue.state,*detail,{})
        else:
            result,values=receive(plan,*detail,read)
            result=acquire(plan,delta,result,values,detail[1])
        c.inspect(result)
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
        extra=dict(x=sparse(x),free=free,R=[e.refractory for e in state.edges],
                   regular=[c.weights(regular)[r,j] for r in (0,2) for j in (1,3)])
        fast=[node.activation for node in state.field.layer.neurons]
        gains=sparse(g)
        c.check(all(map(math.isfinite,fast)))
        for (r,j),v in x.items():
            if v and arm=='G':
                c.check(any(t==r and k!=j and w>=v for (t,k),w in g.items()))
            if v and arm=='Z':
                c.check(tuple(values)==(0.,0.) and j==plan.selected)
    else:
        values=() if missing else tuple(read(c.f.ids[choice],s) for s in (0,1))
        mem=list(memory)
        if any(values):
            mem[i]=choice
        elif arm=='infer' and not outage:
            mem[i]=4-choice
        memory=tuple(mem)
    c.check(calls==([] if missing else [0,1]) and any(values)==(not missing and choice==target and d!=0))
    record=dict(arm=arm,a=a,outage=outage,phase=phase,branch=branch,n=n+1,
                own=k+1 if train else own,i=i,p=p,h=h,d=d,target=target,choice=choice,
                scores=scores,values=values,hit=any(values),gains=gains,q=q,fast=fast,**extra)
    print(json.dumps(record,allow_nan=False,default=float),file=log)
    return (state,phases,memory,tick+10),record


def rest(s,arm):
    state,phases,mem,tick=s
    for _ in range(4):
        if arm in fields:
            step=advance(state,*c.contact(tick),{})
            c.inspect(step)
            prior=c.weights(state)
            state=step.state
            for key,v in c.weights(state).items():
                c.near(v-BETA*prior[key])
        tick+=5
    return state,phases,mem,tick


def study(a):
    for arm in arms:
        snap=(c.f.start,(0,)*4,(None,)*4,0)
        for n in range(2*(16+a)):
            snap,_=pair(snap,arm,a,False,-1,'train',n)
        if arm=='infer':
            alternate=(c.f.start,(0,)*4,(None,)*4,0)
            for n in range(2*(16+a)):
                alternate,_=pair(alternate,arm,a,True,-1,'train',n)
        for phase in range(3):
            for branch in ('same','one','two','switch','absence'):
                # In the outage series infer and last have identical rules from birth.
                trial=alternate if branch=='absence' and arm=='infer' else snap
                for n in range(64):
                    if branch=='absence' and n==12:
                        trial=rest(trial,arm)
                    trial,_=pair(trial,arm,a,branch=='absence',phase,branch,n)
                guard()



if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('DEC-MECHANISCHERNACHWEIS-24 18a6872f-9578-4c5f-b27e-25485572a50a '+c.digest(Path(__file__)))
    try:
        c.start=start
        c.setup(LIMIT,298)
        from mcm_field_organism.research_directed_detail import DirectedEdge
        e=book(DirectedEdge('a','b',.2,.3,.1),.01,.02)
        c.near(e.forward+e.reverse+e.refractory-.6)
        c.near(e.refractory-.13)
        advance=c.advance
        loops={m:measured_loop(Counter(),True,True) for m in fields}
        with (OUT/'rows.jsonl').open('x') as log:
            for a in (1,3):
                study(a)
        c.check(c.count==LIMIT)
        guard()
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                    worst=c.worst,minimum=c.minimum,sha=c.digest(OUT/'rows.jsonl'))
        (OUT/'complete.json').write_text(json.dumps(report,allow_nan=False,default=float))
        print(report)
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
