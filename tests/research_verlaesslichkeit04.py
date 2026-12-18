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
OUT=Path('docs/verlaesslichkeit04')
LIMIT=6369


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+2097152<=16777216 and shutil.disk_usage(OUT).free>n+2097152)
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

cases=dict(S='0001111',A='0100110',K='0011010')
cases.update({k.lower():''.join(str(1-int(x)) for x in v) for k,v in cases.items()})
def matrix():
    m={}
    for name,bits in cases.items():
        seq=[event(t,1,0) for t in range(353)]
        order=list(range(3,9))
        if name.islower():order.reverse()
        pairs=[(i,2,1) for i in range(2,10)]+[(2,3,3)]
        for i,z in zip(order,bits[:6],strict=True):
            pairs.extend([(i,3,1+2*int(z)),(i,3,3)])
        pairs.append((9,3,1+2*int(bits[-1])))
        for k,(i,j,h) in enumerate(pairs):
            t=16*k
            seq[t+1]=event(t+1,1,i)
            seq[t+5]=event(t+5,1,j)
            for u in (t+14,t+16):seq[u]=event(u,h,1)
        m[name]=seq
    return m

def initialmem():
    return (),(),((0,)*8,)*2,(0,0),0,((None,0),)*2,0

def predict(l,r):
    return int(l if r>0 else 1-l) if r else None

def learn(mem,j,y,search,swap=0,back=False):
    w,ids,cells,pool,p,lr,pending=mem
    a,b=map(list,cells)
    log=dict(write=None,closed=None,swap=[])
    if search and y:
        w=(*w,int(abs(y)))[-2:]
        p=pending=0
    elif not search and not y:p=1-p
    elif not search and y:
        p=0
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
    if swap:
        c.check(search and not y and pending and lr[1]==(1,3))
        old=lr
        lr=(lr[0],(lr[1][0],swap))
        log['swap']=[old,lr]
        if back:lr=old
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
                if search and y:pending=shared
                c.check(pending==shared)
                value=1 if predict(*lr[g])==0 else shared
                source='shared'
    post=w,ids,(tuple(a),tuple(b)),pool,p,lr,pending
    if not y or search:c.check(post[1:4]==mem[1:4])
    if not swap and log['closed'] is None:c.check(lr==mem[5])
    log.update(source=source,value=value)
    score=-value if p else value
    return post,log,[1e-5*max(0,z*score) for z in (1,-1)]

def forecast(mem):
    w,ids,cells,pool,p,lr,q=mem
    if not q:return None
    l,r=lr[int(cells[0][w[0]-2]>0)]
    h=predict(l,r)
    return dict(base=q,L=l,R=r,judgment=h,fallback=h is None,preferred=2-(q if h!=0 else 1),probe=p)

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



def clone(pair):
    child=pickle.loads(pickle.dumps(pair))
    c.check(child==pair and child[0][0] is not pair[0][0] and child[0][2] is not pair[0][2])
    return child

def preflight(m):
    c.check(m==matrix() and len(m)==6)
    for name,seq in m.items():
        mem=initialmem()
        bits=''
        for t,(src,l,j,v) in enumerate(seq):
            c.check(src==0 and l==.1 and sum(v)==0)
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
            k,u=divmod(t-1,16)
            amount=0
            target=1
            if t and u==0:
                amount=k+2 if k<8 else 2 if k==8 else 9 if k==21 else (8-(k-9)//2 if name.islower() else 3+(k-9)//2)
            if t and u==4:amount=2 if k<8 else 3
            if t and u in (13,15):
                amount=1
                target=1 if k<8 or k%2 and cases[name][(k-9)//2]=='0' else 3
            c.check(j==target and v[1]==amount*(2-j)*(-1,-1,1,1)[t%4])
            if t==349 and name=='S':
                c.check(learn(mem,1,0,1,-1)[2]==[1e-5,0.])
                c.check(learn(mem,1,0,1,-1,True)[::2]==learn(mem,1,0,1)[::2])
            if t==350:
                c.check(mem[5][1][1]==(3 if name.upper()=='S' else -1) and forecast(mem)['judgment']==int(cases[name][-1]))
                clone((blank(),mem))
            mem,log,_=learn(mem,j,v[1],t%2)
            if log['closed']:bits+=str(log['closed'][1])
        c.check(bits==cases[name])
    c.check(c.count==0 and json.loads(pack(m))==m)

def execute(m):
    files={}
    frozen={}
    original=[]
    donor=None
    def write(name,rows):
        if name in cases:name=str(list(cases).index(name))+'_'+name
        save(name+'.json',rows)
        files[name+'.json']=c.digest(OUT/(name+'.json'))
        guard()
    for name,seq in m.items():
        snap,u=blank(),initialmem()
        rows=[]
        last=None
        counts=[0]*4
        try:
            for t,ev in enumerate(seq):
                if name=='S' and t in (349,350):frozen[t]=clone((snap,u))
                if name=='A' and t==350:donor=u[5][1][1]
                l,r=u[5][1]
                balance=counts[0]+counts[3]-counts[1]-counts[2]
                c.check(r==max(-3,min(3,balance)))
                snap,u,row=contact(snap,u,t,ev,learn)
                row.update(age=None if last is None else t-last,counts=counts.copy())
                rows.append(row)
                if row['raw']['closed']:
                    g,z=row['raw']['closed']
                    c.check(g==1 and row['hit'] and not t%2 and row['pre'][0] and z==int(row['pre'][0]['base']==2-row['site']))
                    if l is not None:counts[2*l+z]+=1
                    last=t
                if name=='S' and t in (349,350):original.append(row)
        except BaseException:
            write(name+'_partial',rows)
            raise
        write(name,rows)
    if donor==-1 and frozen[349][1][5][1]==(1,3) and frozen[349][1][-1] and not original[0]['hit']:
        for label,t0 in [('early',349),('back',349),('late',350)]:
            snap,u=clone(frozen[t0])
            c.check(ledger(snap)==original[t0-349]['before'] and u==original[t0-349]['mem'])
            if label=='late':
                u=(*u[:5],(u[5][0],(u[5][1][0],donor)),u[6])
            rows=[]
            for t in range(t0,351):
                snap,u,row=contact(snap,u,t,m['S'][t],learn,donor if t==349 else 0,label=='back')
                rows.append(row)
            write(label,rows)
            if label=='back':
                for x,y in zip(rows,original):
                    x['raw']['swap']=[]
                    c.check(x=={k:v for k,v in y.items() if k not in ('age','counts')})
            if label=='late':c.check(rows[0]['scores']==original[1]['scores'] and rows[0]['before']==original[1]['before'])
    return files

def analyse(files):
    out={}
    for file,h in files.items():
        path=OUT/file
        c.check(c.digest(path)==h)
        rows=json.loads(path.read_bytes())
        name=path.stem.split('_')[-1]
        end=next(x for x in rows if x['t']==350)
        v=dict(site=end['site'],gap=end['gap'],scores=end['scores'],pre=end['pre'],hit=end['hit'])
        out[name]=v
        if len(rows)>1:v.update(extra=rows[-2 if len(rows)==2 else 349]['extra'])
        if name not in cases:continue
        checks=[]
        for t in range(158,351,32):
            a=rows[t]
            z=next((x for x in rows[t:t+3] if x['raw']['closed']),None)
            checks.append([t,a['pre'],a['hit'],a['age'],z['t'] if z else None,z['raw']['closed'][1] if z else None])
        v.update(checks=checks,total=sum(x['hit'] for x in rows),search=sum(x['hit'] for x in rows if x['phase']%2),
            ties=Counter(x['tie'] for x in rows if not x['phase']%2),minG=min(min(x['grad']) for x in rows),
            spread=max((max(x['grad'])-min(x['grad']))/max(min(x['grad']),1e-30) for x in rows),
            admit=min(min(x['offers'][-1].values()) for x in rows),table=end['mem'][:4],
            closed=[x['t'] for x in rows if x['raw']['closed']])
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
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT04_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT03.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-04-EINMAL',task='a3ec5f37-bead-4a85-9257-c3a665c74101',hashes=hashes))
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
