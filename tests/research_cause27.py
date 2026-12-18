"""DEC-MECHANISCHERNACHWEIS-27. Continuous, immutable branch points."""
from time import perf_counter as clock
start = clock()
from collections import Counter
import json,traceback,math
from pathlib import Path
from tests import research_compare16 as c
from tests.test_research_directed_detail import BETA
from mcm_field_organism.research_shared19 import measured_loop

OUT=Path('docs/cause27')
from mcm_field_organism.research_turn24 import turnover
fields=('Z',)
LIMIT=(72+8*(2+1+2+2+6+5*4*24))*3+8*5*4



def guard():
    c.check(c.count<=LIMIT and clock()-start<298 and c.peak_working_set()<256*1024**2)


def pair(snapshot,i,h,d,target,label,missing=False,cut=False):
    state,phases,memory,tick=snapshot
    arm='Z'
    k=phases[i]
    base=c.distribution(tick,tick+5,f'frame{tick}',tuple(h if j==i else 0. for j in range(4)))
    prepare,receive,passive,acquire=loops[arm]
    _,step,cfg=c.contact(tick)
    plan=prepare(state,phases,base,step,cfg)
    c.inspect(plan.cue)
    c.check(all(math.isfinite(z.activation) for z in plan.cue.state.field.layer.neurons))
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
    c.check(p==k%4)
    calls=[]
    def read(key,s):
        c.check(key==c.f.ids[choice] and s==len(calls))
        calls.append(s)
        return d/255 if choice==target and s==k%2 else 0.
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
        if v and arm=='Z':
            c.check(tuple(values)==(0.,0.) and j==plan.selected)
    c.check(calls==([] if missing else [0,1]) and any(values)==(not missing and choice==target and d!=0))
    if cut:
        state=regular
    q=c.weights(state)
    record=dict(label=label,tick=tick,i=i,h=h,d=d,target=target,phase=p,choice=choice,
                scores=scores,values=values,hit=any(values),candidate=extra['x'],cut=cut,
                q=[q[r,j] for r in (0,2) for j in (1,3)],regular=extra['regular'],
                R=[e.refractory for e in state.edges],free=free,fast=fast,g=gains)
    print(json.dumps(record,allow_nan=False,default=float),file=log)
    return (state,phases,memory,tick+10),record


def rest(s,arm):
    state,phases,mem,tick=s
    for _ in range(4):
        if arm in fields:
            step=advance(state,*c.contact(tick),{})
            c.inspect(step)
            c.check(all(math.isfinite(z.activation) for z in step.state.field.layer.neurons))
            prior=c.weights(state)
            state=step.state
            for key,v in c.weights(state).items():
                c.near(v-BETA*prior[key])
        tick+=5
    return state,phases,mem,tick


def study(a):
    s=(c.f.start,(0,)*4,(None,)*4,0)
    old=4-a
    for k in range(16+a):
        s,_=pair(s,0,c.H[k%4],(-1)**k*2,a,[a,'train',k])
        s,_=pair(s,2,(-1)**(k//2)*.19,(-1)**k*4,old,[a,'train',k])
    for h in (.05,.17,.19,.2):
        tag=[a,h]
        u,_=pair(s,0,-.05,-2,a,tag+['prime'])
        u,r=pair(u,2,-h,4,a,tag+['prime'])
        c.check(r['hit'] and r['phase']%2)
        single,_=pair(u,2,.025,-1,old,tag+['weak'])
        absent,missing=pair(single,2,-.1,4,old,tag+['missing'],missing=True)
        hidden,zero=pair(single,2,-.1,4,a,tag+['hidden'])
        c.check(not missing['candidate'] and not missing['values'] and not any(zero['values']))
        for length,modes in [(1,['Z','first']),(2,['Z','first','all'])]:
            for mode in modes:
                trial=single if length==1 else u
                key=tag+[length,mode]
                for n in range(length):
                    cut=mode=='all' or (mode=='first' and n==0)
                    trial,r=pair(trial,2,(-.1 if n==length-1 else .025),0,old,
                                 key+['out',n],cut=cut)
                    if n==0:
                        if mode=='Z':
                            reference=r
                        else:
                            c.check(all(reference[x]==r[x] for x in
                                ('fast','values','scores','choice','regular','candidate')))
                            for x,y in zip(reference['free'],r['free']):
                                c.near(x-y)
                            c.near(sum(reference['R'])-sum(r['R'])-sum(r['candidate'].values()))
                            c.near(sum(r['q'])-sum(reference['q'])-sum(r['candidate'].values()))
                        if length==1:
                            c.check(all(zero[x]==r[x] for x in
                                ('fast','values','scores','choice','regular','candidate')))
                for branch in ('same','change','one','rest'):
                    v=rest(trial,'Z') if branch=='rest' else trial
                    for k in range(12):
                        target=a if branch=='change' or (branch=='one' and k==0) else old
                        v,_=pair(v,2,c.H[(k+k//4+2)%4]*(-1)**k,
                                 c.D[k%3]*(-1)**(k//2),target,key+[branch,k])
                        v,_=pair(v,0,-c.H[(k+1)%4],2,a,key+[branch,k])
                guard()


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    (OUT/'consumed.txt').write_text('DEC-MECHANISCHERNACHWEIS-27 9c988efe-12e7-4ca2-bfb7-3e21bd123b80 '+c.digest(Path(__file__)))
    try:
        c.start=start
        c.setup(LIMIT,298)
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
