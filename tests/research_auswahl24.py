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
OUT=Path('docs/auswahl24')
LIMIT=4569


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+1048576<=10485760 and shutil.disk_usage(OUT).free>n+1048576)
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




def event(t,j,m):
    y=(2-j)*(-1 if t%4<2 else 1)*m
    return [0,.1,j,[-y,y]]
def matrix():
    m={}
    for name,targets in zip(('IU','IIU','IG','IIG'),('+-+- -+-+','+--+ -++-','+-+- +-+-','+--+ +--+'),strict=True):
        seq=[event(t,1,0) for t in range(189)]
        for k,(f,z) in enumerate(zip((14,18,18,14,18,14,14,18),targets.replace(' ',''),strict=True)):
            u=24*k
            seq[u+1]=event(u+1,1,2+k%4)
            seq[u+5]=event(u+5,1,2+k//4)
            for t in (u+f,u+f+2):seq[t]=event(t,1 if z=='+' else 3,1)
        m[name]=seq
    return m

def negative(seq):
    return [event(158,1,1),seq[159],event(160,1,1)]

def preflight(m):
    c.check(len(m)==4)
    for name,seq in m.items():
        obs=[]
        c.check(len(seq)==189)
        for t,(src,l,j,v) in enumerate(seq):
            k,u=divmod(t,24)
            if u in (1,5):
                c.check(j==t%4==1 and abs(v[1])==(k%4+2 if u==1 else k//4+2))
            elif u in ((14,16) if k in (0,3,5,6) else (18,20)):
                plus=k%4 in ((0,2) if name.count('I')==1 else (0,3))
                if k>=4 and name.endswith('U'):plus=not plus
                c.check(j==(1 if plus else 3) and abs(v[1])==1)
            else:c.check(v==[0,0])
            c.check(src==0 and l==.1 and sum(v)==0)
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
            obs.append([t%4,j,abs(v[1])])
        c.check(sum(bool(x[2]) for x in obs)==32)
        yield obs
    for t,(_,_,j,v) in enumerate(negative(m['IU']),158):
        get,_=sensor(j,v)
        c.check([256*get(j,0),256*get(j,(-1,-1,1,1)[t%4])]==v)
    c.check(m['IU'][157][3]==[0,0] and m['IU'][158][2]==3)

def initialmem(group):
    return (),(),((0,)*4,)*2,(0,0) if group else (),0

def redirect(mem):
    w,ids,cells,pool,p=mem
    i=w[0]-2
    c.check(len(ids)==2 and w[1]==ids[1] and not cells[1][i] and cells[0][i] and pool)
    return -cells[0][i]

def learn(mem,j,y,search,turns,late):
    w,ids,cells,pool,p=mem
    a,b=map(list,cells)
    log=dict(write=None,late=late)
    if search and y:
        w=(*w,int(abs(y)))[-2:]
        p=0
    elif not search and not y:p=1-p
    elif not search and y:
        p=0
        if len(w)==2:
            i=w[0]-2
            if w[1] not in ids:ids=(*ids,w[1])
            c.check(len(ids)<=2)
            col=ids.index(w[1])
            if not col and a[i] and a[i]!=2-j:b[i]=0
            (a,b)[col][i]=2-j
            log['write']=[i,col,2-j]
            if pool:
                new=[]
                for key in (-1,1):
                    support=[n for n in range(4) if a[n]==key and b[n]]
                    vals={b[n] for n in support}
                    new.append(2 if len(vals)>1 else next(iter(vals),0))
                    log[str(key)]=support
                pool=tuple(new)
    post=w,ids,(tuple(a),tuple(b)),pool,p
    if not y or search:c.check(post[1:4]==mem[1:4])
    source='default'
    value=1
    if len(w)==2 and w[1] in ids:
        i=w[0]-2
        col=ids.index(w[1])
        direct=(a,b)[col][i]
        if direct:
            source='direct'
            value=direct
        elif pool and col and a[i]:
            ref=a[i]
            for _ in range(turns):ref=-ref
            if late:ref=late
            log['ref']=ref
            shared=pool[int(ref>0)]
            if abs(shared)==1:
                value=shared
                source='shared'
    log.update(source=source,value=value)
    score=-value if p else value
    return post,log,[1e-5*max(0,z*score) for z in (1,-1)]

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


def contact(snap,mem,n,event,rule,turns=0,late=0):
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
    post,raw,offers=rule(mem,j,y,phase%2,turns,late)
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
    for arm in ('single','group'):
        for name,seq in m.items():
            snap=blank()
            mem=initialmem(arm=='group')
            rows=[]
            copies={}
            for t,ev in enumerate(seq):
                if name=='IU' and t in (157,158):copies[t]=(branch(snap,0),mem)
                snap,mem,row=contact(snap,mem,t,ev,learn)
                rows.append(row)
            write(arm+name,rows)
            if copies:
                for q in ([1,2,3,4] if arm=='group' else [4]):
                    k=157 if q<3 else 158
                    child=branch(copies[k][0],0)
                    u=copies[k][1]
                    late=redirect(u) if q==3 else 0
                    log=[]
                    for t,ev in enumerate(negative(seq) if q==4 else seq[k:159],k):
                        child,u,r=contact(child,u,t,ev,learn,q if t==157 else 0,late)
                        log.append(r)
                        if t==k:
                            for key in ('mem','before','half','site','scores','delta')+(('x','y') if q!=4 else ()):
                                c.check(r[key]==rows[t][key])
                        if q==2:c.check(r==rows[t])
                    write(arm+'copy'+str(q),log)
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
    mockmem=((4,3),(2,3),((1,-1,1,-1),(-1,1,0,0)),(1,-1),0)
    c.check(redirect(mockmem)==-1)
    for n in range(3):
        q,info,g=learn(mockmem,1,0,1,n,0)
        c.check(q==mockmem and info['value']==(1 if n==1 else -1))
    c.check(learn(mockmem,1,1,0,0,0)[0][3]==(1,2))
    c.check(c.count==0)
    c.minimum,c.worst=1.,0.
    save('matrix.json',dict(plan=m,visibility=obs,copy=True))
    data=json.loads((OUT/'matrix.json').read_bytes())
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,copy=True)) and list(preflight(data['plan']))==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL24_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL23.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl21.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-24-EINMAL',task='63d36906-69ab-4048-8e07-44c0ad37b15e',hashes=hashes))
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
