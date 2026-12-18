"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal06')
LIMIT=2304

def guard():
    c.check(c.count<=LIMIT and clock()-start<118 and c.peak_working_set()<256*1024**2)


def emit(**data):
    print(json.dumps(data,default=float,allow_nan=False),file=log,flush=True)


def apply(state,local,field,*args):
    end,updated,g,errors,f=joint(state,local,field,*args)
    for v in errors:c.near(v)
    c.minimum=min(c.minimum,min(f.values()))
    return end,updated,g


def matrix():
    from itertools import product
    signs=(-1,1)
    for j,s,t in product((1,3),signs,signs):
        for mode,up,um,v in [('S',0,0,0)]+[('K',*a) for a in product(signs,repeat=3)]:
            def V(p):
                if mode=='S':return (1,1) if p==1 else (3,-1)
                u=up if p==1 else um
                return u,p*u
            w=V(t) if mode=='S' else (v,v*t)
            z=V(-t) if mode=='S' else (-v,v*t)
            yield [mode,j,s,t,up,um,v],{0:(1,0),1:V(-s),3:V(s),4:w,5:w,7:z}


def controls(hist,x):
    r=[sign(a*b) for k,(a,b),g in hist]
    def rel(n):return r[-n] if len(r)>=n else 0
    a,b=hist[-4][1] if len(hist)>=4 else (0,0)
    expo=sum(sign(u*v)*B**(2*(7-k)) for k,(u,v),g in hist)
    return dict(last=x*rel(1),second=x*rel(2),third=x*rel(3),fourth=x*rel(4),
                majority=x*sign(sum(r[-3:])),total=x*sign(sum(r)),
                channelX=x*sign(2-abs(a)*256),channelY=x*sign(b),
                summed=x*(1 if abs(a+b)>0 else -1),exponential=x*sign(expo))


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


def run(key,seq):
    mode,j,s,t,up,um,v=key
    site=c.f.ids[j]
    state=c.f.start
    phases=(0,)*4
    local={i:ZERO for i in c.f.indices}
    hist=[]
    last=None
    for k in range(-j,9):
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
        if k==8:
            probe(key,k,site,plan,local,hist)
            return
        calls=[]
        def read(address,slot):
            c.check(address==plan.selected and slot==len(calls) and slot<2)
            calls.append(slot)
            return seq.get(k,(0,0))[slot]/256 if address==site else 0.
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        c.check(calls==[0,1] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
        state,local,g=apply(cue,local,raw.state.field,delta,plan.selected,values)
        distance=None
        if all(values):
            hist.append((k,values,g))
            distance=None if last is None else 2*(k-last)
            last=k
        else:c.check(g==0)
        L=local[site]
        if k==7:
            parts=[g0*sign(a*b)*B**(2*(7-n)) for n,(a,b),g0 in hist]
            c.near(sum(parts)-(L[0]-L[1]))
            emit(kind='parts',key=key,parts=parts,old=sum(parts[:2]),recent=sum(parts[2:]))
        emit(kind='detail',key=key,k=k,tick=tick+5,values=values,g=g,
             distance=distance,L=L,D=L[0]-L[1],carry=B*(before[0]-before[1]),
             q=list(c.weights(state).values()),R=[a.refractory for a in state.edges],
             free=free(state,local),fast=[v.activation for v in state.field.layer.neurons])


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        paths=[Path(__file__),Path('mcm_field_organism/research_merkmal02.py'),
               Path('docs/MERKMAL06_PLAN.txt'),Path('mcm_field_organism/research_shared19.py'),c.DLL,
               Path('mcm_field_organism/research_change.py'),Path('tests/research_compare16.py')]
        paths.extend([Path('docs/MERKMAL05.txt'),Path('mcm_field_organism/research_detail_loop.py')])
        cases=list(matrix())
        c.check(len(cases)==72)
        (OUT/'matrix.json').write_text(json.dumps([dict(key=k,seq=v,truth=[-k[2],k[2]]) for k,v in cases]))
        paths.append(OUT/'matrix.json')
        (OUT/'consumed.json').write_text(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-06-EINMAL',
             task='a37b4985-658b-4458-9eb7-807787ba5049',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,118)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with (OUT/'rows.jsonl').open('x') as log:
            for key,seq in cases:
                run(key,seq)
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
