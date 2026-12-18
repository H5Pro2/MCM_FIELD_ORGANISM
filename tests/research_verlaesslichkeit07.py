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
OUT=Path('docs/verlaesslichkeit07')
LIMIT=2700


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+1048576<=8388608 and shutil.disk_usage(OUT).free>n+1048576)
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
    for d in (1,3):
        seq=[event(t,1,0) for t in range(225)]
        for k,key in enumerate('aa ba ca da ea fa ga ha ab bb bb cb cb db'.split()):
            for u,ch in zip((1,5),key):
                t=k*16+u
                seq[t]=event(t,1,ord(ch)-95)
            for t in (k*16+14,k*16+16):
                if t!=160:seq[t]=event(t,1 if k<8 or k==9 else d if k==13 else 3,1)
        m[str(d)]=seq
    return m

def initialmem(warn):
    return (),(),((0,)*8,)*2,(0,0),0,((None,0),)*2,0,0,(0,0) if warn else ()

def predict(l,r):
    return int(l if r>0 else 1-l) if r else None

def learn(mem,j,y,search,swap=0,back=False):
    w,ids,cells,pool,p,lr,pending,z,flags=mem
    a,b=map(list,cells)
    log=dict(write=None,closed=None,discard=bool(search and y and pending),opened=False)
    if search and y:
        if flags and pending and z==3:
            g=int(a[w[0]-2]>0)
            flags=tuple(1 if h==g else old for h,old in enumerate(flags))
        z=0
        w=(*w,int(abs(y)))[-2:]
        p=pending=0
    elif not search and not y:
        p=1-p
        if flags and pending:z=min(3,z+1)
    elif not search and y:
        p=z=0
        if len(w)==2:
            i=w[0]-2
            if w[1] not in ids:ids=(*ids,w[1])
            c.check(len(ids)<=2)
            col=ids.index(w[1])
            if pending:
                g=int(a[i]>0)
                c.check(col and not b[i] and a[i] and pending==pool[g])
                l,r=lr[g]
                bit=int(pending==2-j)
                r=max(-3,min(3,r+(0 if l is None else 1 if l==bit else -1)))
                lr=tuple((bit,r) if h==g else v for h,v in enumerate(lr))
                log['closed']=[g,bit]
                pending=0
            if not col and a[i] and a[i]!=2-j:b[i]=0
            (a,b)[col][i]=2-j
            log['write']=[i,col,2-j]
            new=[]
            for key in (-1,1):
                vals={v for u,v in zip(a,b) if u==key and v}
                new.append(2 if len(vals)>1 else next(iter(vals),0))
            pool=tuple(new)
    source='default'
    value=1
    if len(w)==2 and w[1] in ids:
        i=w[0]-2
        col=ids.index(w[1])
        direct=(a,b)[col][i]
        if direct:
            source='direct'
            value=direct
        elif col and a[i]:
            g=int(a[i]>0)
            shared=pool[g]
            if abs(shared)==1:
                if search and y:
                    pending=shared
                    log['opened']=True
                c.check(pending==shared)
                value=1 if predict(*lr[g])==0 or (flags and flags[g] and lr[g][1]) else shared
                source='shared'
    post=w,ids,(tuple(a),tuple(b)),pool,p,lr,pending,z,flags
    if not y or search:c.check(post[1:4]==mem[1:4])
    if log['closed'] is None:c.check(lr==mem[5])
    log.update(source=source,value=value)
    score=-value if p else value
    return post,log,[1e-5*max(0,z*score) for z in (1,-1)]

def forecast(mem):
    w,ids,cells,pool,p,lr,q,z,flags=mem
    if not q:return None
    l,r=lr[int(cells[0][w[0]-2]>0)]
    h=predict(l,r)
    abstain=bool(flags and flags[int(cells[0][w[0]-2]>0)] and r)
    if abstain:h=None
    return dict(abstain=abstain,base=q,L=l,R=r,judgment=h,fallback=h is None,preferred=2-(q if h!=0 and not abstain else 1),probe=p)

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
    prior_choice=forecast(mem),j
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
    record=dict(t=n,pre=prior_choice,mem=mem,raw=raw,post=post,extra=offers,grad=gradients,gain=gain,hit=bool(y),
        level=level,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=gap,
        tie='exact' if gap==0 else 'near' if abs(gap)<=1e-12 else 'clear',
        delta=delta,before=before,half=half,after=after,offers=trace)
    pack(record)
    guard()
    return end,post,record




def summary(rows):
    windows=[]
    for x in rows:
        t=x['t']
        log=x['raw']
        if log['discard']:windows[-1]['discard']=t
        if log['opened']:windows.append(dict(start=t,key=x['post'][0],end=None))
        if log['closed']:
            c.check(x['hit'] and not t%2 and x['pre'][0] and not windows[-1]['end'])
            windows[-1].update(end=t,bit=log['closed'][1])
    q=rows[222]['pre'][0]
    return dict(hits=sum(x['hit'] for x in rows),windows=windows,db=q,choice=rows[222]['site'],
        dbClosed=next((x['raw']['closed'] for x in rows[222:] if x['raw']['closed']),None),
        first=[[rows[t]['pre'],rows[t]['hit']] for t in (158,174,190,222)])

def preflight(m):
    c.check(m==matrix() and len(m)==2)
    for d,seq in m.items():
        c.check(len(seq)==225)
        for t,(src,l,j,v) in enumerate(seq):
            k,u=divmod(t-1,16)
            magnitude=0
            target=1
            if t and u==0:magnitude=k+2 if k<8 else [2,3,3,4,4,5][k-8]
            if t and u==4:magnitude=2+(k>=8)
            if t and u in (13,15) and t!=160:
                magnitude=1
                target=1 if t<142 or t==158 else int(d) if t>=222 else 3
            c.check(src==0 and l==.1 and j==target and sum(v)==0 and v[1]==magnitude*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
        for warn in (False,True):
            mem=initialmem(warn)
            rows=[]
            for t,(_,_,target,v) in enumerate(seq):
                j=(1 if warn else 3) if t==222 else 3 if t==158 else 1 if t==142 else target
                y=v[1] if j==target else 0
                post,raw,_=learn(mem,j,y,t%2)
                rows.append(dict(t=t,pre=[forecast(mem),j],site=j,raw=raw,post=post,hit=bool(y)))
                mem=post
                if t==160:c.check(mem[6]==-1 and mem[5][1]==(None,0) and mem[7]==3*warn)
                if t==161:c.check(raw['discard'] and raw['opened'] and bool(any(mem[8]))==warn)
            a=summary(rows)
            c.check(a['hits']==52+int(int(d)==(1 if warn else 3)) and a['db']['R']==1 and a['db']['abstain']==warn)
            c.check([w['start'] for w in a['windows']]==[145,149,161,165,181,213])
            c.check(summary(rows[:223])['hits']==a['hits']-1 and pack(json.loads(pack(a)))==pack(a))
    c.check(c.count==0 and json.loads(pack(m))==m)

def execute(m):
    files={}
    for arm in 'RU':
        for d,seq in m.items():
            name=arm+d+'.json'
            snap,u=blank(),initialmem(arm=='U')
            rows=[]
            try:
                for t,ev in enumerate(seq):
                    snap,u,row=contact(snap,u,t,ev,learn)
                    rows.append(row)
                    if row['raw']['closed']:
                        c.check(row['pre'][0] and row['raw']['closed'][1]==int(row['pre'][0]['base']==2-row['site']))
                    if not row['hit']:c.check(row['mem'][5]==u[5])
                    c.check(c.count==3*(225*len(files)+len(rows)))
            except BaseException:
                save('partial_'+name,rows)
                raise
            save(name,rows)
            files[name]=c.digest(OUT/name)
            guard()
    c.check(c.count==LIMIT)
    return files

def analyse(files):
    out={}
    ref=None
    for name,h in files.items():
        path=OUT/name
        c.check(c.digest(path)==h)
        rows=json.loads(path.read_bytes())
        sites=[x['site'] for x in rows[:222]]
        if ref is None:ref=sites
        out[name]=dict(same=sites==ref,cut=summary(rows[:223]),full=summary(rows),
            ties=[x['t'] for x in rows if not x['phase']%2 and x['tie']!='clear'],
            minG=min(min(x['grad']) for x in rows),
            spread=max((max(x['grad'])-min(x['grad']))/max(min(x['grad']),1e-30) for x in rows),
            admit=min(min(x['offers'][-1].values()) for x in rows),gap=rows[222]['gap'])
        guard()
    return out
if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    from runpy import run_path
    c.start=base.start=start
    base.guard=guard
    base.LIMIT=LIMIT
    c.setup(LIMIT,25)
    prepare,receive,passive,_=base.measured_loop(Counter(),True,True)
    m=matrix()
    preflight(m)
    if '--check' in __import__('sys').argv:
        print('preflight OK',c.count)
        raise SystemExit
    save('matrix.json',m)
    data=json.loads((OUT/'matrix.json').read_bytes())
    preflight(data)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT07_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT06.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-07-EINMAL',task='ebecc73c-2abe-47df-87d5-0cbefcc59f93',hashes=hashes))
    try:
        files=execute(data)
        guard()
        save('measured.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,files=files))
        guard()
        from runpy import run_path
        save('analysis.json',analyse(files))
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
