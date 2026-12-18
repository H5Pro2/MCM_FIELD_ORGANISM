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
OUT=Path('docs/auswahl11')
LIMIT=714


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
    for world,laws in [('A','NNFN'),('B','FFNF')]:
        seq=[[1,[0,0]],[1,[1,-1]],[1,[0,0]]]
        old=1
        for b,law in enumerate(laws):
            for k,x in enumerate((1,-1,-1,1)):
                if (b,k)==(1,1):
                    for _ in range(4):seq.append([3 if len(seq)%4==3 else 1,[0,0]])
                seq.append([len(seq)%4,[x,-1]])
                j=2+(x if law=='N' else old)
                seq.append([j,[1,(2-j)*(1 if len(seq)%4 else -1)]])
                old=x
        m[world]=seq
    return m

# Memory layout: ordered signs, S, D, two independent retry flags.
EMPTY=((),0,0,0,0)
def choose(mem):
    trail=mem[0]
    idx=1+int(trail[0]!=trail[1])
    vote=mem[idx]*trail[-1]
    if not vote:return 3,'fallback',0
    return (2-vote,'probe',vote) if mem[idx+2] else (2+vote,'prediction',vote)

def learn(mem,search,j,x,y):
    trail=mem[0]
    if search:return ((trail+(int(x),))[-2:],*mem[1:]) if x*y else mem
    if len(trail)<2:return mem
    i=1+int(trail[0]!=trail[1])
    out=list(mem)
    if x*y:
        out[i]=(j-2)*trail[-1]
        out[i+2]=0
    elif mem[i]:out[i+2]^=1
    return tuple(out)

def flip(mem):
    return (*mem[:2],-mem[2],*mem[3:])

def preflight(m):
    for w,seq in m.items():
        obs=[]
        mem=EMPTY
        targets=[]
        misses=[]
        c.check(len(seq)==39)
        for t,(j,v) in enumerate(seq):
            ph=t%4
            d=(-1,-1,1,1)[ph]
            if ph%2:
                c.check(j==ph)
            get,used=sensor(j,v)
            c.check([256*get(j,0),256*get(j,d)]==v and len(used)==2)
            get,used=sensor(j,v)
            c.check(get(4-j,0)==get(4-j,d)==0.)
            pick=j if ph%2 or len(mem[0])<2 else choose(mem)[0]
            if not ph%2 and any(v):
                targets.append(str(j))
                if pick!=j:misses.append(t)
            if t==18:
                c.check(flip(flip(mem))==mem and choose(flip(mem))[0]!=pick)
            mem=learn(mem,ph%2,pick,*(v if pick==j else [0,0]))
            obs.append([ph,d,pick,mem])
        c.check(''.join(targets)==('3113311333113113' if w=='A' else '3311331131133311'))
        c.check(misses==([6,26,34] if w=='A' else [26,34]))
        c.check([t for t,(_,v) in enumerate(seq) if not any(v)]==[0,2,13,14,15,16])
        c.check([v[0] for t,(_,v) in enumerate(seq) if t%2 and any(v)]==[1]+[1,-1,-1,1]*4)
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

def flow(snap,field,*args,prior=None,trace=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local



def contact(snap,arm,mem,n,event):
    target,vals=event
    src,level=0,.1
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
    cue=plan.cue.state
    temp=flow(snap,cue.field)
    for e,b in zip(temp[0].edges,cue.edges,strict=True):
        for k in ('forward','reverse','refractory'):c.near(getattr(e,k)-getattr(b,k))
    mid=cue,plan.phases,temp[2]
    half=ledger(mid)

    kind='search' if phase%2 else 'focus'
    vote=None
    gap=scores[1]-scores[0]
    if not phase%2:
        if arm=='fatigue':
            gap=half['free'][c.f.ids[3]]-half['free'][c.f.ids[1]]
            kind='capacity'
            plan=replace(plan,selected=c.f.ids[3 if gap>0 else 1])
        if arm=='trace' and len(mem[0])==2:
            pick,kind,vote=choose(mem)
            gap=pick-2 if vote else 0
            plan=replace(plan,selected=c.f.ids[pick])
    j=c.f.indices[plan.selected]
    if phase%2:c.check(j==phase==target)
    d=(-1,-1,1,1)[phase]
    get,used=sensor(target,vals)
    def read(site,slot):
        c.check(site==plan.selected and len(used)==slot and slot in (0,1))
        return get(j,d if slot else 0)
    step,values=receive(plan,*c.contact(n*10+5),read)
    c.inspect(step)
    c.check(used==[(j,0),(j,d)])
    x,y=[z*256 for z in values]
    c.check([x,y]==(vals if target==j else [0,0]))
    if phase%2 and any(vals):c.check(x*y!=0)

    trace=[]
    end=flow(mid,step.state.field,delta,plan.selected,values,prior=prior,trace=trace)

    post=learn(mem,phase%2,j,x,y) if arm=='trace' else None
    if arm=='trace':
        if not x*y:c.check(mem[:3]==post[:3])
        if phase%2:c.check(post[1:]==mem[1:])
        else:c.check(post[0]==mem[0])
    c.check(phase==n%4 and (not phase%2 or [x,y]==vals))
    before,after=ledger(snap),ledger(end)
    diff=lambda r:r['activation'][0]-r['activation'][2]
    h=math.exp(-1.5)
    rest=diff(after)-h*h*diff(before)-h*(1-h)/3*level*(1-source)
    record=dict(mem=mem,post=post,kind=kind,vote=vote,hit=bool(y),level=level,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=gap,
        tie='exact' if gap==0 else 'near' if abs(gap)<=1e-12 else 'clear',
        delta=delta,before=before,half=half,after=after,diff=diff(before),rest=rest,offers=trace)
    pack(record)
    guard()
    return end,post,record


def execute(m):
    files={}
    for w,seq in m.items():
        for arm in ('field','fatigue','trace'):
            snap=blank()
            mem=EMPTY if arm=='trace' else None
            log=[]
            branches={}
            for t,event in enumerate(seq):
                if arm=='trace' and t==18:
                    frozen=pickle.dumps((snap,mem))
                    for mode in ('invert','back'):
                        child,u=pickle.loads(frozen)
                        c.check(child==snap and child[0] is not snap[0] and child[2] is not snap[2])
                        v=flip(u) if mode=='invert' else flip(flip(u))
                        c.check(v[:2]==mem[:2] and v[3:]==mem[3:] and (mode!='back' or v==mem))
                        _,_,branches[mode]=contact(child,arm,v,t,event)
                        c.check(pickle.dumps((snap,mem))==frozen)
                        guard()
                snap,mem,row=contact(snap,arm,mem,t,event)
                if arm=='trace' and t==18:
                    c.check(branches['back']==row)
                    for key in ('before','half','scores','delta','phase'):
                        c.check(branches['invert'][key]==row[key])
                log.append(row)
            name=f'{arm}_{w}.json'
            save(name,[log,branches])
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
    child=pickle.loads(pickle.dumps(initial))
    c.check(child==initial and child[0] is not initial[0] and child[2] is not initial[2])
    c.check(c.count==0)
    c.minimum,c.worst=1.,0.
    save('matrix.json',dict(plan=m,visibility=obs,copy=True))
    data=json.loads((OUT/'matrix.json').read_bytes())
    c.check(pack(data)==pack(dict(plan=m,visibility=obs,copy=True)) and list(preflight(data['plan']))==obs)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',OUT/'verify.py',Path('docs/AUSWAHL11_ENTSCHEIDUNG.txt'),Path('docs/AUSWAHL10.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl09.py'),Path('tests/research_compare16.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-AUSWAHL-11-EINMAL',task='2d9d5a96-10ee-4f4e-88d1-01ba4495bb91',hashes=hashes))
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
