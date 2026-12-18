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
OUT=Path('docs/auswahl17')
LIMIT=75


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+262144<=1048576 and shutil.disk_usage(OUT).free>n+262144)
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

def ledger(snap):
    state,ph,L=snap
    f=free(state,L)
    for r in state.anatomy().local_ledgers():
        c.near(r.residual)
        c.near(r.free-sum(L[r.node_id])-f[r.node_id])
    c.minimum=min(c.minimum,min(f.values()))
    return dict(free=f,local=L,edges=[[c.f.indices[e.first],c.f.indices[e.second],e.forward,e.reverse,e.refractory] for e in state.edges],
        phases=ph,activation=[v.activation for v in state.field.layer.neurons])



from dataclasses import asdict
from mcm_field_organism.mcm_neuron import MCMFieldSample,MCMFieldPerception
from mcm_field_organism.shared_mcm_field import _mapped_receptor_contacts
ARCH=Path('docs/auswahl13')
def read(p):return json.loads(p.read_bytes())
def restore():
    for k in ('complete','consumed'):
        h=read(ARCH/(k+'.json'))['hashes']
        for f,v in h.items():c.check(c.digest((ARCH if k=='complete' else Path('.'))/f)==v)
    rows=read(ARCH/'1_Bm.json')[0]
    prev=rows[51]
    r=rows[52]['before']
    old=rows[52]['mem']
    c.check(pack(prev['after'])==pack(r) and prev['post']==old==[[-1,-1],[-16,16]])
    base0=c.f.start
    field=base0.field
    layer=field.layer
    c.check(layer.tick==0 and layer.sample_offsets==((-3,),(-1,),(1,),(3,)) and not layer.periodic_axes)
    c.check(field.substrate is None and field.development is None and len(field.docks)==1)
    dist,step,_=c.contact(515)
    c.check(dist==c.distribution(515,520,'frame515',(0.,)*4))
    contacts=_mapped_receptor_contacts(field.docks,dist)
    c.check(contacts==dict.fromkeys(c.f.indices,0.))
    ns=layer.neurons
    c.check(len(ns)==4 and all(v.position==(i,) and v.neuron_id==c.f.ids[i] and v.afterimage==0. for i,v in enumerate(ns)))
    # Only the previous layer's tick, activation, geometry and afterimage
    # are read by _perception_for. No transition or integration.
    sources=tuple(replace(v,activation=a,perception=replace(v.perception,tick=103))
                  for v,a in zip(ns,prev['half']['activation'],strict=True))
    prior=replace(layer,neurons=sources)
    pos={v.position:v for v in sources}
    final=[]
    for i,v in enumerate(ns):
        samples=tuple(MCMFieldSample(sample_id='sample.'+u.neuron_id,source_field_id=u.field_id,
            source_tick=103,relative_position=(k-i,),activation=prev['half']['activation'][k],afterimage=0.)
            for k,u in enumerate(ns) if abs(k-i) in (1,3))
        p=MCMFieldPerception(tick=104,receptor_contact=0.,local_samples=samples)
        c.check(prior._perception_for(sources[i],pos,contacts)==p)
        final.append(replace(v,activation=r['activation'][i],perception=p))
    field=replace(field,layer=replace(layer,neurons=tuple(final)),last_distribution=dist)
    edges=[]
    for e,(i,j,x,y,z) in zip(base0.edges,r['edges'],strict=True):
        c.check((e.first,e.second)==(c.f.ids[i],c.f.ids[j]) and min(x,y,z)>=0)
        edges.append(replace(e,forward=x,reverse=y,refractory=z))
    snap=replace(base0,field=field,edges=tuple(edges)),tuple(r['phases']),{k:tuple(v) for k,v in r['local'].items()}
    mem=tuple(old[0]),(sum(old[1])//2,(old[1][0]-old[1][1])//2)
    c.check(mem==((-1,-1),(0,-16)) and snap[1]==(0,)*4)
    c.check(pack(ledger(snap))==pack(r))
    child=pickle.loads(pickle.dumps(snap))
    c.check(child==snap and child[0] is not snap[0] and child[2] is not snap[2])
    proof=dict(state=asdict(snap[0]),ledger=r,old=old,mem=mem,bits=[0,0],step=asdict(step))
    c.check(pack(json.loads(pack(proof)))==pack(proof) and c.count==0)
    return snap,mem,proof
def branch(snap,n):
    child=pickle.loads(pickle.dumps(snap))
    c.check(child==snap and child[0] is not snap[0] and child[2] is not snap[2])
    c.check(n==0)
    if n==2:c.check(child==snap)
    return child
def flow(snap,field,*args,prior=None,trace=None,extra=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(extra,prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local


def contact(snap,mem,n,event,bits,omit=False):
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
    if mem is not None:
        post,raw,offers=protected(mem,level,j,bool(x*y))
        if not x*y:c.check(post[1]==mem[1])
        planned=offers[:]
        if omit:
            c.check(post[0][0]==post[0][1])
            offers=[0.,0.]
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
    booked=0.
    original=after
    updated=bits
    if bits is not None:
        i=int(mem[0][0]!=mem[0][1])
        new_i=int(post[0][0]!=post[0][1])
        flags=list(bits)
        flags[i]=int(not bool(x*y))
        updated=tuple(flags)
        if not x*y and bits[i] and mem[1][i]==0 and i==new_i:
            c.check(not any(offers))
            obj,phases,local=end
            edges=[]
            for e in obj.edges:
                if (e.first,e.second)==(plan.source,plan.selected):
                    booked=e.forward/2
                    e=replace(e,forward=e.forward-booked,refractory=e.refractory+booked)
                edges.append(e)
            obj=replace(obj,edges=tuple(edges))
            end=obj,phases,local
            after=ledger(end)
            for k,v in after['free'].items():c.near(v-original['free'][k])
    gap=scores[1]-scores[0]
    record=dict(flags=bits,flags_after=updated,booked=booked,unbooked=original,planned=planned,mem=mem,raw=raw,post=post,extra=offers,grad=gradients,gain=gain,hit=bool(y),
        level=level,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=gap,
        tie='exact' if gap==0 else 'near' if abs(gap)<=1e-12 else 'clear',
        delta=delta,before=before,half=half,after=after,offers=trace)
    pack(record)
    guard()
    return end,post,updated,record



def matrix():
    m=read(ARCH/'matrix.json')['plan']['Bm'][52:62]
    m.extend([[0,.1,3,[1,-1]],[0,.1,3,[1,-1]],[0,.1,1,[1,-1]]])
    return m

def preflight(seq):
    c.check(len(seq)==13)
    signs=[-1,-1]
    obs=[]
    for t,(src,level,j,v) in enumerate(seq,52):
        d=(-1,-1,1,1)[t%4]
        c.check(src==0 and level in (.1,.2) and j==2+signs[-2] and v==[(j-2)*d,(2-j)*d])
        signs.append(1 if level>.15 else -1)
        for site in (1,3):
            get,used=sensor(j,v)
            c.check([256*get(site,0),256*get(site,d)]==(v if site==j else [0,0]) and len(used)==2)
        obs.append([t%4,d])
    get,used=sensor(1,[0,0])
    c.check(get(1,0)==get(1,-1)==0.)
    return obs

def compare(row,old):
    for k in ('before','half','level','src','phase','site','d','x','y','hit','scores','gap','tie','delta','grad','offers','extra','gain'):
        c.check(pack(row[k])==pack(old[k]))
    c.check(pack(row['unbooked'])==pack(old['after']))
    for k in ('mem','post'):
        trail,(a,b)=old[k]
        c.check(pack(row[k])==pack([trail,[(a+b)//2,(a-b)//2]]))

def execute(m,initial,mem):
    files={}
    def write(name,data):
        save(name,data)
        files[name]=c.digest(OUT/name)
        guard()
    archive=read(ARCH/'1_Bm.json')[0]
    common=[]
    snap=initial
    bits=(0,0)
    for t in range(52,59):
        snap,mem,bits,r=contact(snap,mem,t,m[t-52],bits)
        compare(r,archive[t])
        c.check(not r['booked'])
        common.append(r)
    write('common.json',common)
    root=pickle.dumps(snap)
    for active in (False,True):
        state=branch(snap,0)
        u=mem
        flags=bits if active else None
        rows=[]
        for t in range(59,65):
            if active and t in (61,63):
                frozen=pickle.dumps((state,u,flags))
                child=branch(state,0)
                v,f=u,flags
                log=[]
                for k in range(t,65):
                    event=m[k-52] if k!=61 else m[k-52][:3]+[[0,0]]
                    child,v,f,r=contact(child,v,k,event,f,omit=(t==63 and k==63))
                    log.append(r)
                c.check(pickle.dumps((state,u,flags))==frozen)
                write('loss.json' if t==61 else 'cut.json',log)
            state,u,flags,r=contact(state,u,t,m[t-52],flags)
            if t==59:
                compare(r,archive[t])
                if not active:first=r
                else:
                    for key in r:
                        if key not in ('after','flags','flags_after','booked'):c.check(r[key]==first[key])
            if active and t in (61,63):
                for key in ('before','half','delta','scores','site','phase','mem','flags'):
                    c.check(log[0][key]==r[key])
                if t==63:c.check(log[0]['post']==r['post'] and log[0]['planned']==r['extra'])
            rows.append(r)
        c.check(pickle.dumps(snap)==root)
        write('new.json' if active else 'old.json',rows)
    c.check(c.count==75)
    return files

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    from runpy import run_path
    c.start=base.start=start
    base.guard=guard
    base.LIMIT=LIMIT
    c.setup(LIMIT,25)
    prepare,receive,passive,_=base.measured_loop(Counter(),True,True)
    space(65536)
    initial,mem,proof=restore()
    m=matrix()
    obs=preflight(m)
    c.check(c.count==0 and branch(initial,0)==initial)
    save('matrix.json',dict(plan=m,visibility=obs,proof=proof))
    data=read(OUT/'matrix.json')
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,proof=proof)) and preflight(data['plan'])==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL17_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL16.txt'),Path('tests/research_auswahl15.py')]
    paths.extend(ARCH/k for k in ('complete.json','consumed.json','matrix.json','1_Bm.json'))
    paths.extend(Path(k) for k in read(ARCH/'consumed.json')['hashes'])
    paths.extend(Path('mcm_field_organism')/(k+'.py') for k in ('shared_mcm_field','mcm_neuron_layer','mcm_neuron','research_detail_contact','research_directed_detail','receptor_distributor'))
    paths.extend(Path('tests')/(k+'.py') for k in ('test_research_directed_detail','test_neutral_local_field_substrate'))
    c.check(c.count==0)
    print('preflight passed',c.count,flush=True)
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-17-EINMAL',task='5e700bc4-f04f-4a5e-9513-d5f62f145cf7',hashes=hashes))
    try:
        files=execute(data['plan'],initial,mem)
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
