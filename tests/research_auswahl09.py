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
OUT=Path('docs/auswahl09')
LIMIT=762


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
from mcm_field_organism.research_merkmal02 import sign
def coupled(prior,trace,state,local,field,delta=None,site=None,values=()):
    f=free(state,local)
    z={i:abs(delta[i]) if delta is not None else 0. for i in f}
    nbr={i:[] for i in f}
    for e in state.edges:
        nbr[e.first].append(e.second)
        nbr[e.second].append(e.first)
    mean={j:math.fsum(z[i] for i in ns)/len(ns) for j,ns in nbr.items()}
    avg={j:math.fsum(prior[i] for i in ns)/len(ns) for j,ns in nbr.items()}
    contrast=abs(sum(values))
    relation=sign(values[0])*sign(values[1]) if len(values)==2 else 0
    pair={i:A*f[i]*abs(relation) if i==site else 0. for i in f}
    demand=pair.copy()
    offers=[]
    for e in state.edges:
        i,j=e.first,e.second
        w=max(0.,z[i]-mean[j])*contrast if j==site else 0.
        v=max(0.,z[j]-mean[i])*contrast if i==site else 0.
        dw=.5*max(0.,prior[i]-avg[j])*contrast if j==site and relation else 0.
        dv=.5*max(0.,prior[j]-avg[i])*contrast if i==site and relation else 0.
        trace.append([w,v,dw,dv])
        w+=dw
        v+=dv
        offer=A*(w+v)*min(f[i],f[j])
        offers.append((e,w,v,offer))
        demand[i]+=offer/2
        demand[j]+=offer/2
    admit={i:min(1.,f[i]/v) if v else 1. for i,v in demand.items()}
    trace.append(admit)
    load={i:pair[i]*admit[i] for i in f}
    gain=sum(load.values())
    updated={}
    for i,(p,n,r) in local.items():
        updated[i]=(B*p+load[i]*(relation>0),B*n+load[i]*(relation<0),
                    (1-R)*r+(1-B)*(p+n))
        load[i]-=R*r
    edges=[]
    for e,w,v,offer in offers:
        i,j=e.first,e.second
        g=offer*min(admit[i],admit[j])
        scale=g/(w+v) if w+v else 0.
        edges.append(replace(e,forward=B*e.forward+scale*w,reverse=B*e.reverse+scale*v,
                            refractory=(1-R)*e.refractory+(1-B)*(e.forward+e.reverse)))
        for key in (i,j):
            load[key]+=(g-R*e.refractory)/2
    end=replace(state,field=field,edges=tuple(edges))
    after=free(end,updated)
    errors=[after[i]-f[i]+load[i] for i in f]
    return end,updated,gain,errors+[math.fsum(errors)],after


def matrix():
    m={}
    for w,ss in [('P',[0,2,0,2,2,0,0,2]),('Q',[2,0,0,2,0,2,0,2])]:
        for src in (0,2):
            target=1 if ss[1]==src else 3
            seq=[[i,.1,3 if n>=6 else 1,[-1,-1] if n in (2,6) else [0,0]] for n,i in enumerate(ss)]
            m['07'+w+str(src)]=seq+[[src,.1,target,[1,target-2]]]
    for k in ('04','06'):
        root=Path('docs/auswahl'+k)
        hashes=json.loads((root/'complete.json').read_bytes())['hashes']
        for p in [root/'matrix.json',*root.glob('field_*.json')]:c.check(c.digest(p)==hashes[p.name])
        for row in json.loads((root/'matrix.json').read_bytes())['plan']:
            key=k+''.join(map(str,row[:-1]))
            m[key]=[[x,.1,j,v] if k=='04' else [0,x,j,v] for x,j,v in row[-1]]
    return m

def preflight(m):
    c.check(len(m)==10 and sum(map(len,m.values()))==98)
    for key,seq in m.items():
        seen=Counter()
        obs=[]
        for n,(i,l,j,v) in enumerate(seq):
            ph=seen[i]%4
            seen[i]+=1
            d=(-1,-1,1,1)[ph]
            site=ph if ph%2 else j
            get,used=sensor(j,v)
            x,y=get(site,0),get(site,d)
            c.check([256*x,256*y]==v and len(used)==2 and i in (0,2) and j==site)
            obs.append([ph,site,d,x,y])
        if key.startswith('07'):
            c.check([r[0] for r in obs]==[0,0,1,1,2,2,3,3,0])
            c.check(seq[-1][2]==dict(P0=3,P2=1,Q0=1,Q2=3)[key[2:]])
        if key.startswith('04'):c.check(seq[9]==[0,.1,1,[1,-1]])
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

def swap(state):
    layer=state.field.layer
    ns=list(layer.neurons)
    x,y=ns[0].activation,ns[2].activation
    ns[0]=replace(ns[0],activation=y)
    ns[2]=replace(ns[2],activation=x)
    return replace(state,field=replace(state.field,layer=replace(layer,neurons=tuple(ns))))
def turn(snap):
    state,ph,L=snap
    after=swap(state)
    c.check(after.anatomy()==state.anatomy() and swap(after)==state)
    return after,ph,L
def branch(snap,n):
    child=pickle.loads(pickle.dumps(snap))
    c.check(child==snap and child[0] is not snap[0] and child[2] is not snap[2])
    for _ in range(n):child=turn(child)
    if n==2:c.check(child==snap)
    return child
def flow(snap,field,*args,prior=None,trace=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local


def contact(snap,active,n,event):
    src,level,target,vals=event
    state,ph,L=snap
    prior={v.neuron_id:v.activation for v in state.field.layer.neurons}
    pulse,dt,cfg=c.contact(n*10,src)
    if level!=.1:pulse=c.distribution(n*10,n*10+5,f'frame{n*10}',(level,0.,0.,0.))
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

    trace=[]
    end=flow(mid,step.state.field,delta,plan.selected,values,prior=prior if active else None,trace=trace)
    if not active:
        shadow=coupled(dict.fromkeys(prior,0.),trace,cue,mid[2],step.state.field,delta,plan.selected,values)
        c.check(shadow[0]==end[0])
    before,after=ledger(snap),ledger(end)
    diff=lambda r:r['activation'][0]-r['activation'][2]
    h=math.exp(-1.5)
    rest=diff(after)-h*h*diff(before)-h*(1-h)/3*level*(1-source)
    gap=scores[1]-scores[0]
    record=dict(level=level,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=gap,
        tie='exact' if gap==0 else 'near' if abs(gap)<=1e-12 else 'clear',
        delta=delta,before=before,half=half,after=after,diff=diff(before),rest=rest,offers=trace)
    pack(record)
    guard()
    return end,record

def execute(m):
    files={}
    for key,seq in m.items():
        core=key.startswith('07')
        for active in ([False,True] if core else [True]):
            snap=blank()
            log=[]
            arms={}
            name=f'{int(active)}_{key}.json'
            for n,event in enumerate(seq):
                if core and n in (2,8):
                    frozen=pickle.dumps(snap)
                    for mode in (['early','back'] if n==2 else ['late']):
                        trial=branch(snap,0)
                        arms[mode]=[]
                        for t in range(n,9):
                            if t in ((2,6) if n==2 else (8,)):
                                trial=branch(trial,2 if mode=='back' else 1)
                            trial,row=contact(trial,active,t,seq[t])
                            arms[mode].append(row)
                        c.check(pickle.dumps(snap)==frozen)
                        guard()
                snap,row=contact(snap,active,n,event)
                log.append(row)
                if core and n>=2:c.check(row==arms['back'][n-2])
            save(name,[log,arms])
            files[name]=c.digest(OUT/name)
            guard()
    c.check(c.count==LIMIT)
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
    state=initial[0]
    layer=state.field.layer
    ns=list(layer.neurons)
    ns[0]=replace(ns[0],activation=.1)
    mock=replace(state,field=replace(state.field,layer=replace(layer,neurons=tuple(ns)))),*initial[1:]
    c.check(branch(mock,1)!=mock and branch(mock,2)==mock)
    c.check(all(c.f.ids[i]==v.neuron_id for i,v in enumerate(ns)))
    c.check(c.count==0)
    c.minimum,c.worst=1.,0.
    save('matrix.json',dict(plan=m,visibility=obs,copy=True))
    data=json.loads((OUT/'matrix.json').read_bytes())
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,copy=True)) and list(preflight(data['plan']))==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL09_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL08.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    for k in ('04','06'):
        root=Path('docs/auswahl'+k)
        paths.extend([root/'complete.json',root/'matrix.json',*root.glob('field_*.json')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-09-EINMAL',task='6fe6e059-0c8e-4d91-9d6f-144651f0fc19',hashes=hashes))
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
