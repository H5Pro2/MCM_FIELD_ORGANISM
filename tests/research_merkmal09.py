"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal09')
LIMIT=5760

def guard():
    c.check(c.count<=LIMIT and clock()-start<118 and c.peak_working_set()<256*1024**2)


def emit(**data):
    print(json.dumps(data,default=float,allow_nan=False),file=log,flush=True)


def apply(state,local,field,*args):
    end,updated,g,errors,f=joint(state,local,field,*args)
    for v in errors:c.near(v)
    c.minimum=min(c.minimum,min(f.values()))
    return end,updated,g


ARMS=('field','cut','balanced','last','fourth','exp')

from itertools import product
from statistics import mean,variance
from hashlib import sha256
from tests.research_merkmal08 import sensor,select

CORE=('field','last','exp')
CELLS=('00','01','10','11','null')

def design():
    for cell in CELLS:
        for j,s,n in product((1,3),(-1,1),range(8 if cell=='null' else 48)):
            yield (cell,j,s,n),ARMS if n<8 else CORE


def events(key,fixture=False):
    cell,j,s,n=key
    for k in range(16 if fixture and cell=='null' else 32 if fixture else 320):
        if fixture:
            x=(-1)**((k//2+k//5+n)%2)
            flip=k in (11,23) and cell!='null'
            odd=k in (5,13,23,29) and cell!='null'
            lost=k in (8,9,13,18,26) and cell!='null'
            if cell=='null':
                x=(-1)**(k//4)
                s=(-1)**(k//8)
            elif k==j:x=-s
        else:
            def u(label):
                token='MV09-20261217-8cd2c717|%s|%d|%d|%d|%d|%s'%(*key,k,label)
                return int.from_bytes(sha256(token.encode()).digest()[:8],'big')
            x=1 if u('x')%2 else -1
            flip=cell[0]=='1' and 20*u('flip')<2**64
            odd=cell!='null' and 10*u('odd')<2**64
            lost=cell[1]=='1' and 4*u('lost')<2**64
            if cell=='null':s=1 if u('relation')%2 else -1
        if flip:s=-s
        yield (x,0 if lost else x*s*(-1 if odd else 1),s,flip,odd,lost)


def interval(groups):
    # Student central mass via integral of cos(theta)^(df-1)
    c.check(len(groups)==4 and min(map(len,groups))>=2)
    df=min(map(len,groups))-1
    def mass(t):
        val=0.
        for n in range((df-1)%2,df,2):
            val=(math.sin(t) if n==1 else t if n==0 else
                 (math.sin(t)*math.cos(t)**(n-1)+(n-1)*val)/n)
        return val
    lo,hi=0.,math.pi/2
    for _ in range(60):
        mid=(lo+hi)/2
        if mass(mid)<.99375*mass(math.pi/2):lo=mid
        else:hi=mid
    q=math.sqrt(df)*math.tan(hi)
    d=mean(mean(g) for g in groups)
    se=math.sqrt(sum(variance(g)/len(g) for g in groups))/4
    l,h=d-q*se,d+q*se
    direction='open' if not se else 'better' if l>0 else 'worse' if h<0 else 'open'
    practical=('open' if not se else 'equivalent' if l>-.005 and h<.005 else
               'gain' if l>.005 else 'loss' if h<-.005 else 'open')
    return dict(d=d,se=se,q=q,low=l,high=h,direction=direction,practical=practical)


def compare(data,cell):
    return {arm:interval([[v['field']-v[arm] for (z,i,r,n),v in data.items()
                           if (z,i,r)==(cell,j,s)] for j,s in product((1,3),(-1,1))])
            for arm in CORE[1:]}


def run(key,seq,arm):
    j=key[1]
    state=c.f.start
    phases=(0,)*4
    local={i:ZERO for i in c.f.indices}
    mem={i:0. if arm=='exp' else [] for i in (1,3)}
    rows=[]
    for k,event in enumerate(seq):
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
        q0=c.weights(cue)[0,choice]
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
        dq=c.weights(state)[0,choice]-B*q0
        if x+y==0:c.near(dq)
        emit(key=key,arm=arm,k=k,y=y,g=g,L=local[plan.selected],scores=scores,
             dq=dq,q0=q0,free=free(state,local),phase=plan.phase)
        rows.append((choice,sign(x),sign(y),p,d))
    return rows




def evaluate(key,events_,rows,warm):
    j=key[1]
    result=[Counter(),Counter()]
    last=None
    episodes=[]
    for k,((x,y,s,flip,odd,lost),(i,a,b,p,d)) in enumerate(zip(events_,rows,strict=True)):
        c.check(a==x*(i==j) and b==y*(i==j and d==(2-j)*y))
        h=int(bool(b))
        slot=result[int(k>=warm)]
        slot.update(n=1,hit=h,present=int(not lost),off=int(i!=j),loss=int(lost),
                    wrong=int(i==j and y!=0 and not h),focus=h*(k%2==0),search=h*(k%2),
                    odd=int(odd),seenOdd=h*odd,flip=int(flip),seenFlip=h*flip,
                    cancel=int(h and a+b==0),silent=int(a!=0 and p==0),
                    error=int(a!=0 and y!=0 and p!=0 and p!=y),
                    missedCounter=int(a!=0 and y!=0 and p!=0 and p!=y and not h))
        slot['lostAtSite']+=int(i==j and lost)
        slot['eligible']+=int(i==j and not lost)
        if last is not None:
            gap=2*(k-last)
            tag=str(gap) if gap<=8 else 'long'
            slot['opp'+tag]+=1
            slot['pair'+tag]+=h
        if h:last=k
        if flip:episodes.append(dict(start=k,end=None,confirmation=None,correct=None))
        if episodes:
            e=episodes[-1]
            e['end']=k
            if h and not odd and e['confirmation'] is None:e['confirmation']=k
            if k%2==0 and a and p==a*s and e['correct'] is None:e['correct']=k
    for v in result:c.check(v['n']==v['off']+v['lostAtSite']+v['wrong']+v['hit'])
    return result,episodes


def trial(key,arms,ev,warm):
    data={}
    emit(key=key,events=ev)
    for arm in arms:
        t=clock()
        first=c.count
        rows=run(key,[(x,y) for x,y,*_ in ev],arm)
        guard()
        c.check(c.count-first==3*len(ev))
        windows,episodes=evaluate(key,ev,rows,warm)
        v=windows[1]
        data[arm]=v['hit']/v['n']
        emit(key=key,arm=arm,windows=windows,episodes=episodes,seconds=clock()-t,
             peak=c.peak_working_set(),integrations=c.count-first)
        guard()
    return data


def fixture():
    for cell,j,s,n in product(('mix','null'),(1,3),(-1,1),(0,1)):
        if cell=='null' and n:continue
        key=cell,j,s,n
        yield key,list(events(key,True))


if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        paths=[Path(__file__),Path('docs/MERKMAL09_PLAN.txt'),Path('tests/research_merkmal08.py')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal08/consumed.json').read_text())['hashes'])
        cases=list(fixture())
        (OUT/'matrix.json').write_text(json.dumps(cases))
        paths.append(OUT/'matrix.json')
        (OUT/'consumed.json').write_text(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-09-TECHNIK-EINMAL',
             task='8cd2c717-7c6e-4233-8981-591b7803e501',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,118)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with (OUT/'rows.jsonl').open('x') as log:
            data={key:trial(key,ARMS,ev,8) for key,ev in cases}
        c.check(c.count==LIMIT)
        stats=compare(data,'mix')
        test=interval([[0.,.04]]*4)
        c.near(test['d']-.02)
        c.near(test['se']-.01)
        c.near(test['q']/math.tan(.99375*math.pi/2)-1)
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),test=test,
                    minimum=c.minimum,worst=c.worst,sha=c.digest(OUT/'rows.jsonl'),fixture=stats,
                    consumption=c.digest(OUT/'consumed.json'))
        guard()
        (OUT/'complete.json').write_text(json.dumps(report,default=float,allow_nan=False))
        print(report)
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
