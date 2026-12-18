"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal04')
LIMIT=916

def guard():
    c.check(c.count<=LIMIT and clock()-start<118 and c.peak_working_set()<256*1024**2)


def emit(**data):
    print(json.dumps(data,default=float,allow_nan=False),file=log,flush=True)


def apply(state,local,field,*args):
    end,updated,g,errors,f=joint(state,local,field,*args)
    for v in errors:c.near(v)
    c.minimum=min(c.minimum,min(f.values()))
    return end,updated,g


def controls(hist,x):
    r=[sign(a*b) for a,b in hist]
    def previous(k):
        return r[-k] if len(r)>=k else 0
    def majority(k):
        return sign(sum(r[-k:])) if len(r)>=k else 0
    def amplitude(slot):
        return sign(2-abs(hist[-2][slot])*256) if len(hist)>=2 else 0
    return dict(last=x*previous(1),penultimate=x*previous(2),
                m2=x*majority(2),m3=x*majority(3),m4=x*majority(4),
                total=x*sign(sum(r)),strength=x*amplitude(0),
                swappedStrength=x*amplitude(1),
                lastY=sign(hist[-1][1]) if hist else 0,
                lastX=sign(hist[-1][0]) if hist else 0,
                countY=sign(sum(sign(b) for a,b in hist)),
                sumOnly=sign(sum(a+b for a,b in hist)))


def probe(key,k,site,plan,local,hist):
    fast=tuple(v.activation for v in plan.cue.state.field.layer.neurons)
    aligned=((0.,)*len(fast),local)
    for x in (-1,1):
        answers=[]
        for branch,y in enumerate((1,-1,None)):
            slots=iter((x/256,y))
            visible=next(slots)
            answer=predict(visible,local[plan.selected])
            emit(kind='commit',key=key,k=k,x=x,branch=branch,answer=answer)
            answers.append(answer)
            hidden=next(slots)
            c.check(hidden==y)
        c.check(len(set(answers))==1)
        matched=predict(visible,aligned[1][plan.selected])
        cut=predict(visible,(0.,0.,local[plan.selected][2]))
        c.check(matched==answer and cut==0)
        emit(kind='test',key=key,k=k,x=x,answer=answer,cut=cut,
             fresh=predict(visible,ZERO),aligned=matched,fast=fast,
             atTarget=site==plan.selected,controls=controls(hist,x))


def run(j,s,e):
    key=[j,s,e]
    site=c.f.ids[j]
    state=c.f.start
    phases=(0,)*4
    local={i:ZERO for i in c.f.indices}
    hist=[]
    last=None
    for k in range(-j,37):
        tick=(k+j)*10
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
        phases=plan.phases
        choice=c.f.indices[plan.selected]
        c.check(plan.phase==(k+j)%4 and all(map(math.isfinite,scores)))
        c.check(choice==(plan.phase if plan.phase%2 else 1+2*int(scores[1]>scores[0])))
        cue=plan.cue.state
        check,local,g=apply(state,local,cue.field)
        c.check(g==0)
        for a,b in zip(check.edges,cue.edges,strict=True):
            for attr in ('forward','reverse','refractory'):
                c.near(getattr(a,attr)-getattr(b,attr))
        before=local[site]
        emit(kind='cue',key=key,k=k,tick=tick,choice=choice,phase=plan.phase,
             scores=scores,gap=(2-j)*(scores[0]-scores[1]),L=before,
             D=before[0]-before[1],free=free(cue,local),q=list(c.weights(state).values()))
        if k>=35:
            probe(key,k,site,plan,local,hist)
            if k==36 or e==s:return
        calls=[]
        def read(address,slot):
            c.check(address==plan.selected and slot==len(calls) and slot<2)
            calls.append(slot)
            relation={0:-s,1:-s,31:s,32:s,33:e,35:-s}.get(k)
            if address!=site or relation is None:return 0.
            return ((1,1) if relation==1 else (3,-1))[slot]*(-1 if k in (1,32) else 1)/256
        def committed_read(address,slot):
            if k==35 and slot==1:
                emit(kind='switchCommit',key=key,k=k,visible=first[0],
                     answer=predict(first[0],local[plan.selected]))
            value=read(address,slot)
            if slot==0:first.append(value)
            return value
        first=[]
        raw,values=receive(plan,*c.contact(tick+5),committed_read)
        c.inspect(raw)
        c.check(calls==[0,1] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
        state,local,g=apply(cue,local,raw.state.field,delta,plan.selected,values)
        distance=None
        if all(values):
            hist.append(values)
            distance=None if last is None else 2*(k-last)
            last=k
        else:c.check(g==0)
        L=local[site]
        emit(kind='detail',key=key,k=k,tick=tick+5,values=values,g=g,
             distance=distance,L=L,D=L[0]-L[1],carry=B*(before[0]-before[1]),
             q=list(c.weights(state).values()),R=[a.refractory for a in state.edges],
             free=free(state,local),fast=[v.activation for v in state.field.layer.neurons])


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        paths=[Path(__file__),Path('mcm_field_organism/research_merkmal02.py'),
               Path('docs/MERKMAL04_PLAN.txt'),Path('mcm_field_organism/research_shared19.py'),c.DLL,
               Path('mcm_field_organism/research_change.py'),Path('tests/research_compare16.py')]
        (OUT/'consumed.json').write_text(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-04-EINMAL',
             task='982cf435-92ad-4d14-af39-c5de1b1737a5',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,118)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with (OUT/'rows.jsonl').open('x') as log:
            for j in (1,3):
                for s in (-1,1):
                    for e in (-1,1):
                        run(j,s,e)
                        guard()
        c.check(c.count==LIMIT)
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                    minimum=c.minimum,worst=c.worst,sha=c.digest(OUT/'rows.jsonl'),
                    consumption=c.digest(OUT/'consumed.json'))
        guard()
        (OUT/'complete.json').write_text(json.dumps(report,default=float,allow_nan=False))
        print(report)
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
