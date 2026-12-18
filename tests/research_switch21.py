"""DEC-MECHANISCHERNACHWEIS-21. Continuous, immutable branch points."""
from time import perf_counter as clock
start = clock()
from collections import Counter
import json,traceback,math
from pathlib import Path
from tests import research_compare16 as c
from tests.test_research_directed_detail import BETA
from mcm_field_organism.research_shared19 import measured_loop

OUT=Path('docs/switch21')
LIMIT=4*38*5+16*(160*5+32*3+2*4)
arms=('both','fair','last','infer')


def guard():
    c.check(c.count<=LIMIT and clock()-start<298 and c.peak_working_set()<256*1024**2)


def pair(snapshot,arm,a,outage,phase,branch,n):
    state,phases,memory,tick=snapshot
    train=branch=='train'
    i=2*(n%2) if train else (2 if n%4<2 else 0)
    k=n//2 if train else 16+phase+16*(branch=='back')+2*(n//4)+n%2
    h=c.H[(k+k//4+i)%4]*(-1 if (k+i)%5 in (0,2) else 1)
    d=c.D[(k+i)%3]*(-1 if (k+i)%7<3 else 1)
    own=2*(n//4)+n%2+1
    if outage and i==2 and not train and own in (4,5,10):
        d=0
    base=c.distribution(tick,tick+5,f'frame{tick}',tuple(h if j==i else 0. for j in range(4)))
    field=arm in ('both','fair','cut')
    scores=None
    if field:
        prepare,receive,passive,acquire=loops[arm]
        _,step,cfg=c.contact(tick)
        plan=prepare(state,phases,base,step,cfg)
        c.inspect(plan.cue)
        if arm=='fair':
            plan,scores=c.symmetric(state,plan,cfg)
        else:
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
    changed=branch=='switch' or (branch=='one' and own==1) or (branch=='two' and own<=2)
    target=a if i==0 or changed else 4-a
    calls=[]
    def read(key,s):
        c.check(key==c.f.ids[choice] and s==len(calls))
        calls.append(s)
        return d/255 if choice==target and s==k%2 else 0.
    gains={}
    q=None
    fast=None
    if field:
        detail=c.contact(tick+5)
        result,values=receive(plan,*detail,read)
        if arm!='fair':
            result=acquire(plan,delta,result,(0.,0.) if arm=='cut' and i==2 else values,detail[1])
        c.inspect(result)
        state=result.state
        fast=[node.activation for node in state.field.layer.neurons]
        before=c.weights(plan.cue.state)
        after=c.weights(state)
        q=[after[r,j] for r in (0,2) for j in (1,3)]
        for (r,j),v in after.items():
            gain=v-BETA*before[r,j]
            c.check(gain>=-1e-12)
            if gain>0:
                c.check(any(values) and j==choice and not (arm=='cut' and i==2))
                gains[str(r)+str(j)]=gain
    else:
        values=tuple(read(c.f.ids[choice],s) for s in (0,1))
        mem=list(memory)
        if any(values):
            mem[i]=choice
        elif arm=='infer' and not outage:
            mem[i]=4-choice
        memory=tuple(mem)
    c.check(calls==[0,1] and any(values)==(choice==target and d!=0))
    record=dict(arm=arm,a=a,outage=outage,phase=phase,branch=branch,n=n+1,
                own=k+1 if train else own,i=i,p=p,h=h,d=d,target=target,choice=choice,
                scores=scores,values=values,hit=any(values),gains=gains,q=q,fast=fast)
    print(json.dumps(record,allow_nan=False,default=float),file=log)
    return (state,phases,memory,tick+10),record


def rest(s,arm):
    state,phases,mem,tick=s
    for _ in range(4):
        if arm in ('both','fair'):
            step=advance(state,*c.contact(tick),{})
            c.inspect(step)
            prior=c.weights(state)
            state=step.state
            for key,v in c.weights(state).items():
                c.near(v-BETA*prior[key])
        tick+=5
    return state,phases,mem,tick


def study(a,outage):
    for arm in arms:
        snap=(c.f.start,(0,)*4,(None,)*4,0)
        points={}
        for n in range(38):
            snap,_=pair(snap,arm,a,outage,-1,'train',n)
            if n in (31,33,35,37):
                points[(n-31)//2]=snap
        for phase,initial in points.items():
            for branch in ('same','one','two','switch'):
                snap=initial
                if arm=='both':
                    cut=initial
                    linked=True
                for n in range(32):
                    snap,r=pair(snap,arm,a,outage,phase,branch,n)
                    if branch=='switch' and arm=='both':
                        cut,u=pair(cut,'cut',a,outage,phase,branch,n)
                        if linked:
                            c.check(all(r[k]==u[k] for k in ('choice','values','fast','scores')))
                            if r['i']==2 and r['gains']:
                                linked=False
                if branch=='switch':
                    snap=rest(snap,arm)
                    for n in range(32):
                        snap,_=pair(snap,arm,a,outage,phase,'back',n)
            guard()


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('DEC-MECHANISCHERNACHWEIS-21 c5b52438-31c4-4425-8864-0a55551eb886 '+c.digest(Path(__file__)))
    try:
        c.start=start
        c.setup(LIMIT,298)
        advance=c.advance
        loops={m:measured_loop(Counter(),m!='fair',True) for m in ('fair','both','cut')}
        with (OUT/'rows.jsonl').open('x') as log:
            for a in (1,3):
                for outage in (False,True):
                    study(a,outage)
        c.check(c.count==LIMIT)
        guard()
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                    worst=c.worst,minimum=c.minimum,sha=c.digest(OUT/'rows.jsonl'))
        (OUT/'complete.json').write_text(json.dumps(report,allow_nan=False,default=float))
        print(report)
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
