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
OUT=Path('docs/auswahl29')
LIMIT=13476


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+3145728<=33554432 and shutil.disk_usage(OUT).free>n+3145728)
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
cuts=(0,46,62,78,94)
def matrix():
    m={}
    for C,D,E,F in product((1,-1),repeat=4):
        name=''.join('p' if v>0 else 'm' for v in (C,D,E,F))
        seq=[event(t,1,0) for t in range(193)]
        for k,z in enumerate((1,-1,C,D,E,F,-1,-1,1,C*D,C*E,C*F)):
            u=k*16
            seq[u+1]=event(u+1,1,k%6+2)
            seq[u+5]=event(u+5,1,2+k//6)
            for t in (u+14,u+16):seq[t]=event(t,2-z,1)
        m[name]=seq
    return m

def preflight(m):
    c.check(len(m)==16)
    for name,seq in m.items():
        c.check(len(seq)==193)
        for n,t in enumerate(cuts[1:]):
            peers=[v for k,v in m.items() if k[:n]==name[:n]]
            c.check(len(peers)==16>>n and all(v[:t]==seq[:t] for v in peers) and len({v[t][2] for v in peers})==2)
        obs=[]
        for t,(src,l,j,v) in enumerate(seq):
            c.check(src==0 and l==.1 and sum(v)==0)
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
            if t%2 and v[1]:c.check(t%4==j==1)
            obs.append([t%4,j,abs(v[1])])
        c.check(sum(bool(x[2]) for x in obs)==48)
        for k,key in enumerate('abcdefabcdef'):
            u=16*k
            c.check(obs[u+1][2]=='abcdef'.index(key)+2 and obs[u+5][2]==2+(k>=6))
            ok=('pm'+name+'mmp'+''.join('p' if x==name[0] else 'm' for x in name[1:]))[k]=='p'
            for t in (u+14,u+16):c.check(seq[t]==event(t,1 if ok else 3,1))
        yield obs

def initialmem(group):
    return (),(),((0,)*6,)*2,(0,0) if group else (),0

def learn(mem,j,y,search,turns,late,arm):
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
                    support=[n for n in range(6) if a[n]==key and b[n]]
                    vals={b[n] for n in support}
                    new.append(2 if len(vals)>1 else next(iter(vals),0))
                    log[str(key)]=support
                if arm=='fixed':
                    new=[old or z for old,z in zip(pool,new)]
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
            log['ref']=ref
            shared=pool[int(ref>0)]
            if shared==2:source='local-stop'
            elif abs(shared)==1:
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
    from functools import partial
    def tree(root,key,snap,mem):
        depth=len(key)
        lo=cuts[depth]
        hi=cuts[depth+1] if depth<4 else (193 if root=='single' else 144)
        seq=m[key+'p'*(4-depth)]
        def segment(arm,start,end,state,u,label):
            rows=[]
            rule=partial(learn,arm='local' if arm=='both' else arm)
            for t in range(start,end):
                state,u,r=contact(state,u,t,seq[t],rule)
                if arm=='both':
                    c.check(learn(r['mem'],r['site'],r['y'],r['phase']%2,0,0,'fixed')==(u,r['raw'],r['extra']))
                    if t==142:c.check(not r['hit'])
                    r['equal']=True
                rows.append(r)
            write(label,rows)
            return state,u
        snap,mem=segment(root,lo,hi,snap,mem,root+'_'+key)
        if hi==193:return
        frozen=pickle.dumps((snap,mem))
        for sub in ('p','m') if depth<4 else ('local','fixed'):
            state,u=pickle.loads(frozen)
            c.check(state==snap and u==mem and state[0] is not snap[0] and state[2] is not snap[2])
            if depth<4:tree(root,key+sub,state,u)
            else:segment(sub,144,193,state,u,sub+'_'+key)
            c.check(pickle.dumps((snap,mem))==frozen)
            guard()
    for arm in ('single','both'):tree(arm,'',blank(),initialmem(arm=='both'))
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
    for seq in m.values():
        u=initialmem(True)
        for t,(_,_,j,v) in enumerate(seq[:144]):
            # Only scalar transition checks, no field calls.
            y=v[1] if (t%2 or t%16==0 or j==1 and t!=142) else 0
            args=(u,j,y,t%2,0,0)
            res=learn(*args,'local')
            c.check(res==learn(*args,'fixed'))
            u=res[0]
        c.check(u[3]==(-1,-1) and u[2][1][2]==0)
        c.check(2 in learn(u,1,1,0,0,0,'local')[0][3])
        c.check(learn(u,1,1,0,0,0,'fixed')[0][3]==(-1,-1))
        c.check(pickle.loads(pickle.dumps((initial,u)))==(initial,u))
    c.check(c.count==0)
    c.minimum,c.worst=1.,0.
    save('matrix.json',dict(plan=m,visibility=obs,copy=True))
    data=json.loads((OUT/'matrix.json').read_bytes())
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,copy=True)) and list(preflight(data['plan']))==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL29_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL28.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-29-EINMAL',task='7a433f75-29f7-4fc9-8904-1aec9d7994ae',hashes=hashes))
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
