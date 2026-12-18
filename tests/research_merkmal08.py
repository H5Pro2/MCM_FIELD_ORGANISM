"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal08')
LIMIT=12384

def guard():
    c.check(c.count<=LIMIT and clock()-start<178 and c.peak_working_set()<256*1024**2)


def emit(**data):
    print(json.dumps(data,default=float,allow_nan=False),file=log,flush=True)


def apply(state,local,field,*args):
    end,updated,g,errors,f=joint(state,local,field,*args)
    for v in errors:c.near(v)
    c.minimum=min(c.minimum,min(f.values()))
    return end,updated,g


ARMS=('field','cut','balanced','last','fourth','exp')

def matrix():
    from itertools import product
    for j,s,gap,o in product((1,3),(-1,1),(0,1),(-1,1)):
        w=8+j
        prefix=[]
        for k in range(w+1):
            x=s if k%2==0 and k else -s
            if k==w:x=s
            y=x*s if k<w else -1
            if gap and k==w-1:y=0
            prefix.append((x,y))
        xs=[o*s*(-1)**((n-1)//4+(n-1)%2) for n in range(1,17)]
        yield [gap,j,s,o],[prefix,[(x,s*x) for x in xs],[(x,-s*x) for x in xs]]


def sensor(j,event):
    x,y=event
    # Physical slots -1 and +1. Mirroring exchanges the two receptors.
    scene={(j,0):x/256,(j,-1):min(0,(2-j)*y)*(2-j)/256,
           (j,1):max(0,(2-j)*y)*(2-j)/256}
    used=[]
    def get(i,d):
        c.check((not used and d==0) or (used==[(i,0)] and d in (-1,1)))
        used.append((i,d))
        return scene.get((i,d),0.)
    return get,used


def select(arm,i,x,L,mem,phase):
    if arm=='field':p=predict(x,L)
    elif arm=='cut':p=predict(x,(0.,0.,L[2]))
    elif arm=='exp':p=sign(x)*sign(mem[i])
    elif arm in ('last','fourth'):
        n=1 if arm=='last' else 4
        p=sign(x)*mem[i][0] if len(mem[i])==n else 0
    else:p=0
    fallback=(-1,-1,1,1)[phase]
    if phase%2:return p,fallback
    if arm=='balanced':return p,-fallback
    return p,(2-i)*p if p else fallback


def run(key,seq,arm,start_at=0,snapshot=None):
    j=key[1]
    state=c.f.start
    phases=(0,)*4
    local={i:ZERO for i in c.f.indices}
    mem={i:0. if arm=='exp' else [] for i in (1,3)}
    if snapshot is not None:
        state,phases,local,mem=snapshot
        mem=mem.copy()
    for k,event in enumerate(seq,start_at):
        tick=k*10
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
        c.check(plan.phase==k%4 and all(map(math.isfinite,scores)))
        c.check(choice==(plan.phase if plan.phase%2 else 1+2*int(scores[1]>scores[0])))
        cue=plan.cue.state
        check,local,g=apply(state,local,cue.field)
        c.check(g==0)
        for a,b in zip(check.edges,cue.edges,strict=True):
            for attr in ('forward','reverse','refractory'):
                c.near(getattr(a,attr)-getattr(b,attr))
        get,used=sensor(j,event)
        before=local[plan.selected]
        decision=[]
        def read(address,slot):
            c.check(address==plan.selected and slot==len(used) and slot<2)
            if slot==0:
                x=get(choice,0)
                p,d=select(arm,choice,x,local[address],mem,plan.phase)
                decision.append((p,d))
                emit(key=key,arm=arm,k=k,choice=choice,x=x,p=p,d=d,before=before)
                return x
            return get(choice,decision[0][1])
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        p,d=decision[0]
        c.check(used==[(choice,0),(choice,d)] and len(decision)==1)
        state,local,g=apply(cue,local,raw.state.field,delta,plan.selected,values)
        x,y=values
        r=sign(x*y)
        c.check(bool(r)==bool(y)==(g>0) and all(math.isfinite(v.activation) for v in state.field.layer.neurons))
        if arm=='exp':
            for i in mem:mem[i]=B*B*mem[i]+(r if i==choice else 0)
            c.check(all(map(math.isfinite,mem.values())))
        if r and arm in ('last','fourth'):
            mem[choice]=(mem[choice]+[r])[-(1 if arm=='last' else 4):]
        c.near(local[plan.selected][0]-local[plan.selected][1]-B*(before[0]-before[1])-r*g)
        emit(key=key,arm=arm,k=k,y=y,g=g,L=local[plan.selected],scores=scores,
             free=free(state,local),phase=plan.phase)
    return state,phases,local,mem


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        paths=[Path(__file__),Path('mcm_field_organism/research_merkmal02.py'),
               Path('docs/MERKMAL08_PLAN.txt'),Path('mcm_field_organism/research_shared19.py'),c.DLL,
               Path('mcm_field_organism/research_change.py'),Path('tests/research_compare16.py')]
        paths.extend([Path('docs/MERKMAL05.txt'),Path('mcm_field_organism/research_detail_loop.py')])
        cases=list(matrix())
        c.check(len(cases)==16)
        (OUT/'matrix.json').write_text(json.dumps([dict(key=k,seq=v) for k,v in cases]))
        paths.extend([OUT/'matrix.json',Path('tests/research_merkmal07.py'),Path('docs/MERKMAL03.txt')])
        (OUT/'consumed.json').write_text(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-08-EINMAL',
             task='199214bd-cfd9-4ca8-82bd-bbcabb84d891',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,178)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with (OUT/'rows.jsonl').open('x') as log:
            for n,(key,seq) in enumerate(cases):
                for i in range(6):
                    arm=ARMS[(n+i)%6]
                    t=clock()
                    before=c.count
                    prefix,A,D=seq
                    snap=run(key+['P'],prefix,arm)
                    guard()
                    for name,tail in [('A',A),('B',D)]:
                        run(key+[name],tail,arm,len(prefix),snap)
                        guard()
                    c.check(c.count-before==3*(len(prefix)+32))
                    emit(key=key,arm=arm,seconds=clock()-t,peak=c.peak_working_set(),count=c.count-before)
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
