"""Isolated numeric focus comparison."""
from time import perf_counter as clock
start=clock()
import gzip,json,shutil,traceback,math,hashlib
from itertools import product
from pathlib import Path
from collections import Counter
from tests import research_merkmal20 as base
from tests.research_merkmal20 import c,B
from tests.research_merkmal08 import sensor
OUT=Path('docs/auswahl06')
LIMIT=318


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+262144<=2097152 and shutil.disk_usage(OUT).free>n+262144)
def pack(x):return json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def save(name,obj):
    data=pack(obj)
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))
    c.check((OUT/name).read_bytes()==data)

from dataclasses import replace
from mcm_field_organism.research_merkmal02 import joint,free,A,R
import copy,pickle
def matrix():
    plans=[]
    for w in ('P','Q'):
        seq=[]
        for n in range(8):
            j=3 if n%4==3 else 1
            v=[0,0]
            if n==(1 if w=='P' else 3):v=[1,-1]
            if n in (5,7):v=[-1,-1]
            seq.append([.2 if n==5 else .1,j,v])
        counts={i:sum(j==i and bool(x*y) for _,j,(x,y) in seq) for i in (1,3)}
        target=min(counts,key=counts.get)
        seq.append([.1,target,[1,target-2]])
        plans.append([w,seq])
    return plans
def preflight(m):
    for w,seq in m:
        obs=[]
        for n,(level,j,v) in enumerate(seq):
            phase=n%4
            d=(-1,-1,1,1)[phase]
            get,used=sensor(j,v)
            site=phase if phase%2 else j
            x,y=get(site,0),get(site,d)
            c.check([256*x,256*y]==v and len(used)==2 and level==(.2 if n==5 else .1))
            obs.append([phase,site,d,x,y])
        c.check([n for n,(_,_,v) in enumerate(seq) if any(v)]==[1 if w=='P' else 3,5,7,8])
        c.check(seq[-1][1]==(3 if w=='P' else 1) and seq[5][2]==seq[7][2]==[-1,-1])
        yield obs

def blank():
    return copy.deepcopy(c.f.start),(0,)*4,{i:(0.,0.,0.) for i in c.f.indices}
def ledger(snap):
    state,ph,L=snap
    f=free(state,L)
    for r in state.anatomy().local_ledgers():
        c.near(r.residual)
        c.near(r.free-sum(L[r.node_id])-f[r.node_id])
    c.minimum=min(c.minimum,min(f.values()))
    return dict(free=f,local=L,edges=[[c.f.indices[e.first],c.f.indices[e.second],e.forward,e.reverse,e.refractory] for e in state.edges],
        phases=ph,activation=[v.activation for v in state.field.layer.neurons])
def turn(snap):
    state,ph,L=snap
    root=c.f.ids[0]
    edges=tuple(replace(e,forward=e.reverse,reverse=e.forward) if root in (e.first,e.second) else e for e in state.edges)
    after=replace(state,edges=edges)
    c.check(after.anatomy()==state.anatomy() and after.field is state.field and free(state,L)==free(after,L))
    return after,ph,L
def branch(snap,n):
    child=pickle.loads(pickle.dumps(snap))
    c.check(child==snap and child[0] is not snap[0] and child[2] is not snap[2])
    for _ in range(n):child=turn(child)
    if n==2:c.check(child==snap)
    return child
def flow(snap,field,*args):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local

def change(snap,mode):
    state,ph,L=branch(snap,int(mode=='turn'))
    a,b=c.f.ids[1],c.f.ids[3]
    for k in {'p':[0],'r':[2],'both':[0,2],'late':[0,2],'turn':[]}[mode]:
        u,v=list(L[a]),list(L[b])
        u[k],v[k]=v[k],u[k]
        L[a],L[b]=tuple(u),tuple(v)
    out=state,ph,L
    c.near(sum(ledger(out)['free'].values())-sum(ledger(snap)['free'].values()))
    c.check(state.field==snap[0].field and ph==snap[1] and state.anatomy()==snap[0].anatomy())
    return out

def decay(mem):
    for i in (0,1):
        p,r=mem[2+i],mem[4+i]
        mem[2+i],mem[4+i]=B*p,(1-R)*r+(1-B)*p
def contact(snap,arm,mem,n,event):
    level,target,vals=event
    src=0
    state,ph,L=snap
    _,dt,cfg=c.contact(n*10,src)
    pulse=c.distribution(n*10,n*10+5,f'frame{n*10}',(level,0.,0.,0.))
    plan=prepare(state,ph,pulse,dt,cfg)
    c.inspect(plan.cue)
    delta,old,err,total=passive(state,plan)
    c.count+=1
    guard()
    c.near(err)
    c.near(total)
    plan,scores=c.focus(state,plan,delta,c.contact(n*10,src)[2])
    source=c.f.indices[plan.source]
    phase=plan.phase
    c.check(source==src and all(math.isfinite(z) for z in (*scores,*delta.values(),*old.values())))
    if not phase%2 and arm!='field':
        q=source if arm=='split' else 0
        j=3 if mem[q+1]>mem[q] else 1
        plan=replace(plan,selected=c.f.ids[j])
    j=c.f.indices[plan.selected]
    if phase%2:c.check(j==phase==target)
    d=(-1,-1,1,1)[phase]
    get,used=sensor(target,vals)
    def read(site,slot):
        c.check(site==plan.selected and len(used)==slot and slot in (0,1))
        return get(j,d if slot else 0)
    cue=plan.cue.state
    temp=flow(snap,cue.field)
    for e,b in zip(temp[0].edges,cue.edges,strict=True):
        for k in ('forward','reverse','refractory'):c.near(getattr(e,k)-getattr(b,k))
    mid=cue,plan.phases,temp[2]
    half=ledger(mid)
    step,values=receive(plan,*c.contact(n*10+5),read)
    c.inspect(step)
    c.check(used==[(j,0),(j,d)])
    x,y=[z*256 for z in values]
    c.check([x,y]==(vals if target==j else [0,0]))
    if phase%2 and any(vals):c.check(x*y!=0)
    end=flow(mid,step.state.field,delta,plan.selected,values)
    prior=mem[:]
    if arm!='field':
        q=(source if arm=='split' else 0)+(j-1)//2
        for k in range(4 if arm=='split' else 2):mem[k]*=B*B
        if arm=='local':
            decay(mem)
            avail=1-mem[2+q]-mem[4+q]
            c.check(0<=avail<=1)
            mem[q]+=level*avail*abs(sum(values))
            decay(mem)
            if x*y:mem[2+q]+=A*avail
        elif arm=='full':mem[q]+=int(bool(x*y))
        else:mem[q]+=abs(sum(values))
    record=dict(level=level,prior=prior,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=scores[1]-scores[0],
                delta=delta,before=ledger(snap),half=half,after=ledger(end),control=mem[:])
    pack(record)
    guard()
    return end,record

def execute(m):
    files={}
    for arm,size in [('field',0),('split',4),('full',2),('local',6)]:
        for w,seq in m:
            snap=blank()
            mem=[0.]*size
            log=[]
            arms={}
            for n,event in enumerate(seq):
                if arm=='field' and n in (4,8):
                    frozen=pickle.dumps(snap)
                    for mode in (('p','r','both') if n==4 else ('late','turn')):
                        trial=change(snap,mode)
                        c.check(change(trial,mode)==snap)
                        arms[mode]=[]
                        for t in range(n,9):
                            trial,row=contact(trial,arm,[],t,seq[t])
                            arms[mode].append(row)
                        c.check(pickle.dumps(snap)==frozen)
                        guard()
                snap,row=contact(snap,arm,mem,n,event)
                log.append(row)
            name=f'{arm}_{w}.json'
            save(name,[log,arms])
            files[name]=c.digest(OUT/name)
            guard()
    c.check(c.count==318)
    return files

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    from runpy import run_path
    c.start=base.start=start
    base.guard=guard
    base.LIMIT=LIMIT
    c.setup(LIMIT,25)
    prepare,receive,passive,_=base.measured_loop(Counter(),True,True)
    m=matrix()
    obs=list(preflight(m))
    initial=blank()
    c.check(branch(initial,2)==initial)
    e=initial[0].edges
    mock=replace(initial[0],edges=tuple(replace(x,forward=.125) for x in e)),initial[1],initial[2]
    c.check(branch(mock,1)!=mock and branch(mock,2)==mock)
    mock[2][c.f.ids[1]]=(.1,0.,.05)
    for mode in ('p','r','both','late','turn'):c.check(change(change(mock,mode),mode)==mock)
    c.check(c.count==0)
    c.minimum,c.worst=1.,0.
    save('matrix.json',dict(plan=m,visibility=obs,copy=True))
    data=json.loads((OUT/'matrix.json').read_bytes())
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,copy=True)) and list(preflight(data['plan']))==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL06_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL05.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-06-EINMAL',task='dd1cf430-419e-4b70-8409-0d64258efd31',hashes=hashes))
    try:
        files=execute(data['plan'])
        guard()
        save('measured.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,files=files))
        guard()
        from runpy import run_path
        save('analysis.json',run_path(str(OUT/'verify.py'),run_name='audit')['result'])
        guard()
        c.check(all(c.digest(Path(p))==h for p,h in hashes.items()))
        files={p.name:c.digest(p) for p in OUT.iterdir()}
        guard()
        save('complete.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,hashes=files))
        guard()
        print(c.count,clock()-start,c.peak_working_set())
    except BaseException:
        if (OUT/'complete.json').exists():(OUT/'complete.json').rename(OUT/'invalid.json')
        save('failed.json',[c.count,traceback.format_exc()])
        raise
