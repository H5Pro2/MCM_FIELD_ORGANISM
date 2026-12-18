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
OUT=Path('docs/auswahl19')
LIMIT=2631


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+524288<=6291456 and shutil.disk_usage(OUT).free>n+524288)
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
def coupled(extra,prior,trace,state,local,field,delta=None,site=None,values=()):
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
        if extra:
            w=A*w*min(f[i],f[j])+extra.get((i,j),0.)
            v=A*v*min(f[i],f[j])+extra.get((j,i),0.)
            offer=w+v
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
    for w,T,a,b in product('AB',(24,28),(1,-1),(1,-1)):
        seq=[]
        signs=[1,1,1,-1,-1,1,-a,-b,a,b]
        for t in range(T+1):
            j=t%4 if t%2 else {4:1,8:1 if w=='A' else 3,12:3 if w=='A' else 1,T:2-(a if w=='A' else b)}.get(t,1)
            mag=(1+(signs[t//2]>0)) if t%2 and t<20 else int(t in (4,8,12,T))
            y=(2-j)*(-1 if t%4<2 else 1)*mag
            seq.append([0,.1,j,[-y,y]])
        m[f'{w}{T}_{a}_{b}']=seq
    return m

def preflight(m):
    c.check(len(m)==16 and sum(map(len,m.values()))==432)
    for name,seq in m.items():
        last={}
        obs=[]
        for t,(src,l,j,v) in enumerate(seq):
            d=(-1,-1,1,1)[t%4]
            c.check(src==0 and l==.1 and sum(v)==0 and abs(v[1])<=2)
            for i in (1,3):
                get,used=sensor(j,v)
                c.check([256*get(i,0),256*get(i,d)]==(v if i==j else [0,0]))
            if t%2:
                c.check(j==t%4 and bool(v[1])==(t<20))
                if v[1]:last[j]=3 if abs(v[1])==1 else 1
            elif v[1]:c.check(j==last[1 if name[0]=='A' else 3])
            if v[1]:c.check(sign(v[0])*sign(v[1])==-1)
            obs.append([t%4,d,bool(v[1])])
        c.check(sum(r[2] for r in obs)==14)
        yield obs

def protected(mem,level,j,full):
    trail,old=mem
    weights=list(old)
    if full and len(trail)==2:
        i=int(trail[0]!=trail[1])
        weights[i]=round(weights[i]/4+12*(j-2)*trail[0])
        c.check(weights[1-i]==old[1-i])
    w=tuple(weights)
    c.check(all(abs(q)<=16 for q in w))
    new=(1 if level>.15 else -1,)+trail[:1]
    score=new[0]*w[int(new[0]!=new[1])]/16 if len(new)==2 else 0.
    return (new,w),w,[1e-5*max(0.,z*score) for z in (-1,1)]

def flip(mem):
    c.check(any(i==3 for i,x,p in mem))
    return tuple((i,-x if i==3 else x,p) for i,x,p in mem)

def entries(mem,j,y,search,turns):
    slots={i:(x,p) for i,x,p in mem}
    products={}
    if y and search:
        slots[j]=(1 if abs(y)>1.5 else -1,slots.get(j,(0,0))[1])
    elif y:
        for i,(x,p) in slots.items():
            z=products[i]=(j-2)*x
            slots[i]=(x,z if p in (0,z) else 2)
    post=tuple((i,x,p) for i,(x,p) in slots.items())
    c.check(len(post)<=2 and (y or post==mem))
    raw=post
    for _ in range(turns):post=flip(post)
    active=[x*p for i,x,p in post if p!=2]
    score=active[0] if len(active)==1 else 0
    return post,[raw,products],[1e-5*max(0,z*score) for z in (-1,1)]

def blank():
    return copy.deepcopy(c.f.start),(0,)*4,{i:(0.,0.,0.) for i in c.f.indices}
def ledger(snap):
    state,ph,L=snap
    f=free(state,L)
    for r in state.anatomy().local_ledgers():
        c.near(r.residual)
        c.near(r.free-sum(L[r.node_id])-f[r.node_id])
    c.check(min(f.values())>=0 and all(min(q)>=0 for q in L.values()))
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
def flow(snap,field,*args,prior=None,trace=None,extra=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(extra,prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local


def contact(snap,mem,n,event,rule,turns=0):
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
    if phase%2:c.check(j==phase)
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

    c.check(phase==n%4 and (not phase%2 or j==phase))
    if not phase%2:c.check(j==(3 if scores[1]>scores[0] else 1))
    trace=[]
    post=raw=extra=None
    offers=[0.,0.]
    if rule is entries:
        post,raw,offers=entries(mem,j,y,phase%2,turns)
        extra={(plan.source,c.f.ids[i]):g for i,g in zip((1,3),offers)}
    else:
        post,raw,offers=rule(mem,level,j,bool(x*y))
        if not x*y:c.check(post[1]==mem[1])
        extra={(plan.source,c.f.ids[i]):g for i,g in zip((1,3),offers)}
    end=flow(mid,step.state.field,delta,plan.selected,values,prior=prior,trace=trace,extra=extra)
    gradients=[]
    for i in (1,3):
        gradients.append(sum(max(0.,max(s*delta[plan.source],0.)-max(s*delta[c.f.ids[i]],0.)) for s in (1,-1))/cfg.response_time_seconds)
    before,after=ledger(snap),ledger(end)
    gain=[]
    for e,b in zip(end[0].edges,cue.edges,strict=True):
        u,v=e.forward-B*b.forward,e.reverse-B*b.reverse
        gain.append([u,v])
        for i,k,g in ((e.first,e.second,u),(e.second,e.first,v)):
            c.near(g-(extra or {}).get((i,k),0.)*min(trace[-1][i],trace[-1][k]))
    gap=scores[1]-scores[0]
    record=dict(mem=mem,raw=raw,post=post,extra=offers,grad=gradients,gain=gain,hit=bool(y),
        level=level,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=gap,
        tie='exact' if gap==0 else 'near' if abs(gap)<=1e-12 else 'clear',
        delta=delta,before=before,half=half,after=after,offers=trace)
    pack(record)
    guard()
    return end,post,record


def execute(m):
    files={}
    def write(name,rows):
        save(name+'.json',rows)
        files[name+'.json']=c.digest(OUT/(name+'.json'))
        guard()
    for rule in (protected,entries):
        seen={}
        for name,seq in m.items():
            snap=blank()
            mem=() if rule is entries else ((),(0,0))
            rows=[]
            copies={}
            for t,event in enumerate(seq):
                if rule is protected and t==len(seq)-1:
                    c.check(seen.setdefault(name[:3],(snap,mem))==(snap,mem))
                if rule is entries and name=='B24_1_-1' and t in (19,24):
                    copies[t]=(branch(snap,0),mem)
                snap,mem,row=contact(snap,mem,t,event,rule)
                rows.append(row)
            write(rule.__name__+name,rows)
            for q in ([1,2,3] if copies else []):
                k=24 if q==3 else 19
                child=branch(copies[k][0],0)
                u=copies[k][1]
                if q==3:u=flip(u)
                log=[]
                for t in range(k,25):
                    child,u,r=contact(child,u,t,seq[t],rule,q if t==19 else 0)
                    log.append(r)
                    if t==k:
                        for key in ('before','half','site','scores','x','y','delta'):
                            c.check(r[key]==rows[t][key])
                    if q==2:c.check(r==rows[t])
                write('copy'+str(q),log)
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

    mock=replace(state,edges=tuple(replace(e,forward=.01) for e in state.edges)),initial[1],initial[2]
    c.check(branch(mock,1)!=mock and branch(mock,2)==mock)
    c.check(flip(flip(((3,1,-1),)))==((3,1,-1),))
    c.check(protected(((1,-1),(7,-6)),.1,3,True)[1]==(7,10))
    c.check(protected(((1,1),(2,-6)),.1,3,True)[1]==(12,-6))
    c.check(c.count==0)
    c.minimum,c.worst=1.,0.
    save('matrix.json',dict(plan=m,visibility=obs,copy=True))
    data=json.loads((OUT/'matrix.json').read_bytes())
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,copy=True)) and list(preflight(data['plan']))==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL19_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL18.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl15.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-19-EINMAL',task='dda945a0-4dfc-4876-87c0-5f03d5f005d0',hashes=hashes))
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
