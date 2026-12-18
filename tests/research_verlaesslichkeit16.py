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
OUT=Path('docs/verlaesslichkeit16')
LIMIT=381


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+524288<=2097152 and shutil.disk_usage(OUT).free>n+524288)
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




cases={'S':(3,3,3),'D':(3,1,1),'X':(3,1,3),'O':(3,0,3)}
def matrix():
    m={}
    for name,targets in cases.items():
        seq=[event(t,1,2 if t%4==1 else 0) for t in range(15)]
        for t,j in zip((6,10,14),targets):
            if j:seq[t]=event(t,j,1)
        m[name]=seq
    return m

def initial():return (),(),0,0,None

def update(mem,j,y,search):
    w,ids,value,p,ptr=mem
    write=None
    if y:
        p=0
        if search:w=(*w,int(abs(y)))[-2:]
        else:
            c.check(len(w)==2 and w==(2,2))
            if not ids:ids=(w[1],)
            c.check(ids==(w[1],))
            value=2-j
            write=(w,value)
    elif not search:p=1-p
    post=w,ids,value,p,ptr
    if not y or search:c.check(post[1:3]==mem[1:3])
    return post,write

def offer(mem):
    w,ids,v,p,_=mem
    direct=bool(v and ids and w==(2,ids[0]))
    sign=(v if direct else 1)*(-1 if p else 1)
    return ('direct' if direct else 'default'),[1e-5*max(0,k*sign) for k in (1,-1)]

def opened(mem):
    w,ids,v,p,ptr=mem
    c.check(w==(2,2) and ids==(2,) and v==-1)
    return w,ids,0,p,ptr

def reverse03(snap):
    state,ph,L=snap
    edges=list(state.edges)
    k,= [i for i,e in enumerate(edges) if (e.first,e.second)==(c.f.ids[0],c.f.ids[3])]
    e=edges[k]
    edges[k]=replace(e,forward=e.reverse,reverse=e.forward)
    end=replace(state,edges=tuple(edges))
    c.check(state.anatomy()==end.anatomy() and free(state,L)==free(end,L) and e.refractory==edges[k].refractory)
    return end,ph,L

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
    post=raw=extra=None
    offers=[0.,0.]
    post,write=update(mem,j,y,phase%2)
    if hook:post,invert=hook((snap,mem,mid,step.state,values,delta,scores,j,post,write))
    else:invert=False
    sourcekind,offers=offer(post)
    if invert:offers=offers[::-1]
    raw=dict(write=write,source=sourcekind,inverted=invert)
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



def intervene(snap,u,label):
    if label=='late':return snap,opened(u)
    c.check(label in ('flip','double') and u[2]==-1)
    edges=ledger(snap)['edges']
    c.check(any(e[:2]==[0,3] and e[2]>0 and e[3]==0 for e in edges))
    c.check(any(e[:2]==[0,1] and e[2]>0 for e in edges))
    out=reverse03(snap)
    if label=='double':
        out=reverse03(out)
        c.check(out==snap)
    return out,u

def change(u,back):
    empty=opened(u)
    c.check(empty[1]==u[1] and empty[4]==u[4] and offer(empty)==('default',[1e-5,0.]))
    if back:
        restored=(*empty[:2],u[2],*empty[3:])
        c.check(restored==u)
        return restored
    return empty

def preflight(m):
    c.check(m==matrix() and json.loads(pack(m))==m)
    for name,seq in m.items():
        for t,(src,l,j,v) in enumerate(seq):
            target={6:3,10:dict(S=3,D=1,X=1,O=0)[name],14:1 if name=='D' else 3}.get(t,0)
            amount=2 if t in (1,5,9,13) else int(bool(target))
            c.check(src==0 and l==.1 and j==(target or 1) and sum(v)==0 and v[1]==amount*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
    u=initial()
    for _ in range(2):u=update(u,1,-2,True)[0]
    c.check(offer(u)==('default',[1e-5,0.]))
    c.check(update(u,1,0,False)[0][1:3]==((),0))
    u=update(u,3,-1,False)[0]
    u=update(u,1,-2,True)[0]
    c.check(offer(u)==('direct',[0.,1e-5]))
    snap=blank()
    snap=(replace(snap[0],edges=tuple(replace(e,forward=1e-5) for e in snap[0].edges)),*snap[1:])
    for ptr in (None,5):
        orig=(*u[:4],ptr)
        pair=clone((snap,orig))
        c.check(change(orig,True)==orig and change(orig,False)==opened(orig))
        for label in ('late','flip','double'):
            a,b=intervene(*pair,label)
            c.check(b[4]==ptr and (a==snap)==(label!='flip'))
            c.check((b==opened(orig))==(label=='late'))
        c.check(update(opened(orig),1,0,False)[0][2]==0)
    c.check(c.count==0)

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
                if label=='SG' and t in (9,10):frozen[t]=clone((snap,u))
                def hook(data):
                    post=data[-2]
                    if t==5:
                        if world not in ref:ref[world]=data
                        c.check(ref[world]==data)
                        return post,label.endswith('G')
                    if label=='SG':ref[9]=data
                    c.check(ref[9]==data)
                    if label in ('early','back'):
                        edits.append((label,post,opened(post)))
                        post=change(post,label=='back')
                    return post,False
                snap,u,r=contact(snap,u,t,m[world][t],hook if t==5 or (world=='S' and t==9 and label!='SN') else None)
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
        for arm in 'NG':
            label=world+arm
            rows=segment(label,world,0,14,(blank(),initial()))
            if label=='SG':original=rows
    for label in ('early','back','late','flip','double'):
        t=9 if label in ('early','back') else 10
        snap,u=clone(frozen[t])
        c.check(ledger(snap)==original[t]['before'] and u==original[t]['mem'])
        if t==10:
            snap,u=intervene(snap,u,label)
            edits.append((label,u,ledger(snap)))
        rows=segment(label,'S',t,10,(snap,u))
        if label in ('back','double'):c.check(rows==original[t:11])
        if label=='late':c.check(rows[0]['scores']==original[10]['scores'])
    c.check(len(files)==13 and c.count==LIMIT)
    save('controls.json',edits)
    return files

def analyse(files):
    out={}
    for name,h in files.items():
        path=OUT/name
        c.check(c.digest(path)==h)
        rows=json.loads(path.read_bytes())
        out[name]=dict(hits=sum(x['hit'] for x in rows),choices=[[x['t'],x['site'],x['hit'],x['xUnits'],x['gap'],x['products']] for x in rows if x['t'] in (6,10,14)],
            ties=[x['t'] for x in rows if not x['phase']%2 and x['tie']!='clear'],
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
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT16_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT15.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-16-EINMAL',task='3b998d09-c885-4ea7-ab42-711f5beb1995',hashes=hashes))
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
