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
OUT=Path('docs/verlaesslichkeit18')
LIMIT=1353


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+1048576<=4194304 and shutil.disk_usage(OUT).free>n+1048576)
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
    for h,k in product('AB','SDXO'):
        seq=[event(t,1,2 if t%4==1 else 0) for t in range(55)]
        for t in (6,14,18,26,30,38,42):
            seq[t]=event(t,3 if h=='B' and t in (14,18) else 1,1)
        for t,j in zip((46,50,54),dict(S=(0,1,1),D=(3,3,3),X=(3,1,1),O=(0,0,1))[k]):
            if j:seq[t]=event(t,j,1)
        m[h+k]=seq
    return m

def initial():return (),(),0,0,0,0

def update(mem,j,y,search):
    w,ids,v,ready,p,C=mem
    write=forecast=result=None
    if search:
        if y:
            w=(*w,int(abs(y)))[-2:]
            ready=1
    elif len(w)==2:
        c.check(w==(2,2))
        if y:
            if p:
                c.check(v!=0)
                result=1 if v!=2-j else -1
                C+=result
                p=0
            ids=(w[1],)
            v=2-j
            write=(w,v)
        elif ready and v:
            if p:p=-p
            else:
                forecast=(C>0)-(C<0)
                p=-1 if C>0 else 1
        ready=0
    post=w,ids,v,ready,p,C
    if search or not y:c.check(post[1:3]==mem[1:3] and C==mem[-1])
    c.check(abs(C)<=4 and (not p or v))
    return post,dict(write=write,forecast=forecast,result=result)

def offer(mem):
    w,ids,v,r,p,C=mem
    direction=(v or 1)*(p or 1)
    return ('pending' if p else 'direct' if v else 'default'),[1e-5*max(0,k*direction) for k in (1,-1)]

def swap(u,other,back=False):
    a=(*u[:-1],other)
    c.check(a[:-1]==u[:-1] and a!=u)
    if back:
        a=(*a[:-1],u[-1])
        c.check(a==u)
    return a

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


def flow(snap,field,*args,prior=None,trace=None,extra=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(extra,prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local


def contact(snap,mem,n,event,hook=None):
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
    prior_choice=offer(mem),j
    step,values=receive(plan,*c.contact(n*10+5),read)
    c.inspect(step)
    c.check(used==[(j,0),(j,d)])
    x,y=[z*256 for z in values]
    c.check([x,y]==(vals if target==j else [0,0]))

    c.check(phase==n%4 and (not phase%2 or j==phase))
    if not phase%2:c.check(j==(3 if scores[1]>scores[0] else 1))
    trace=[]
    effective=hook((snap,mem,mid,step.state,values,delta,scores,j)) if hook else mem
    post,raw=update(effective,j,y,phase%2)
    raw['source'],offers=offer(post)
    raw['effective']=effective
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
    q=[next(e.forward for e in state.edges if (e.first,e.second)==(plan.source,c.f.ids[k])) for k in (1,3)]
    record['products']=[x*g for x,g in zip(q,gradients)]
    record['xUnits']=(q[0]-q[1])*1e5
    for v,z in zip(scores,record['products']):c.near(v-z)
    pack(record)
    guard()
    return end,post,record




def clone(pair):
    child=pickle.loads(pickle.dumps(pair))
    c.check(child==pair and child[0][0] is not pair[0][0] and child[0][2] is not pair[0][2])
    return child




def preflight(m):
    c.check(len(m)==8 and json.loads(pack(m))==m==matrix())
    for (h,k),seq in m.items():
        c.check(len(seq)==55)
        for t,(src,l,j,v) in enumerate(seq):
            side=0
            if t in (6,26,30,38,42):side=1
            if t in (14,18):side=1 if h=='A' else 3
            if t==46 and k in 'DX':side=3
            if t==50 and k!='O' or t==54:side=3 if k=='D' else 1
            amount=2 if t%4==1 else int(bool(side))
            c.check(src==0 and l==.1 and j==(side or 1) and sum(v)==0 and v[1]==amount*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
    u=((2,2),(2,),1,1,0,1)
    clone((blank(),u))
    c.check(swap(u,-3,True)==u)
    for a,d in ((u,-1),(swap(u,-3),1)):
        b,r=update(a,1,0,False)
        c.check(b[4]==d and r['forecast']==-d and update(b,1,0,False)[0]==b)
        b=update(b,1,-2,True)[0]
        c.check(b[4]==d and offer(swap(b,0))==offer(b))
        c.check(update(b,1,0,False)[0][4]==-d)
        for j in (1,3):
            z,r=update(b,j,2-j,False)
            c.check(z[4]==0 and z[2]==2-j and z[5]==a[5]+j-2)
    c.check(c.count==0)
    space(2000000)

def execute(m):
    files={}
    frozen={}
    ref={}
    edits=[]
    def segment(label,world,lo,hi,pair):
        snap,u=pair
        rows=[]
        try:
            for t in range(lo,hi+1):
                if label=='BD' and t in (46,50):frozen[t]=clone((snap,u))
                def hook(data):
                    if label=='BD':ref[46]=data
                    c.check(ref[46]==data)
                    if label=='BD':return u
                    edits.append((label,u,swap(u,donor)))
                    return swap(u,donor,label=='back')
                snap,u,r=contact(snap,u,t,m[world][t],hook if t==46 and label in ('BD','early','back') else None)
                rows.append(r)
        except BaseException:
            save(label+'_partial.json',rows)
            raise
        file=label+'.json'
        save(file,rows)
        files[file]=c.digest(OUT/file)
        guard()
        return rows
    for world in m:
        rows=segment(world,world,0,54,(blank(),initial()))
        if world=='AS':donor=rows[46]['mem'][-1]
        if world=='BD':original=rows
    c.check(donor==-3 and frozen[46][1][2:]==(1,1,0,1) and not original[46]['hit'] and frozen[50][1][2:]==(1,1,-1,1))
    for label in ('early','back','late'):
        t=50 if label=='late' else 46
        snap,u=clone(frozen[t])
        c.check(ledger(snap)==original[t]['before'] and u==original[t]['mem'])
        if t==50:
            edits.append((label,u,swap(u,donor)))
            u=swap(u,donor)
        rows=segment(label,'BD',t,50,(snap,u))
        if label=='back':c.check(rows==original[46:51])
        if label=='late':c.check(rows[0]['scores']==original[50]['scores'])
    c.check(len(files)==11 and c.count==LIMIT)
    save('controls.json',edits)
    return files

def analyse(files):
    out={}
    prefixes={}
    for name,h in files.items():
        path=OUT/name
        c.check(c.digest(path)==h)
        rows=json.loads(path.read_bytes())
        if len(rows)==55:
            pref=pack([rows[:50],{k:rows[50][k] for k in ('before','half','mem','scores','site','delta','pre')}])
            c.check(prefixes.setdefault(name[0],pref)==pref)
        out[name]=dict(hits=sum(x['hit'] for x in rows),found=[x['t'] for x in rows if x['hit'] and x['phase']%2==0],
            checks=[[x['t'],x['raw']['forecast'],x['raw']['result']] for x in rows if x['raw']['forecast'] is not None or x['raw']['result']],
            choices=[[x['t'],x['site'],x['hit'],x['mem'][2:],x['post'][2:]] for x in rows if x['t'] in (42,46,49,50,54)],
            minGap=min(abs(x['gap']) for x in rows if x['t']>=6 and not x['phase']%2),
            minG=min(min(x['grad']) for x in rows),spread=max((max(x['grad'])-min(x['grad']))/max(min(x['grad']),1e-30) for x in rows),
            admit=min(min(x['offers'][-1].values()) for x in rows))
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
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT18_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT17.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-18-EINMAL',task='7f5a421a-1193-4a96-a5bd-427ad7a1fbc6',hashes=hashes))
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
