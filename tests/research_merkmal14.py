"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math,gzip
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal14')
LIMIT=10176

def guard():
    c.check(c.count<=LIMIT and clock()-start<178 and c.peak_working_set()<256*1024**2)


def emit(**data):
    print(json.dumps(data,default=float,allow_nan=False,separators=(',',':')),file=log,flush=data['kind']=='prefix')


from itertools import product
from mcm_field_organism.research_merkmal02 import A,R
from tests.research_merkmal08 import sensor
SIG=(-1,1)
METHODS=('link','single','separate','last','exp','fresh','fixed','cutY','cutZ','aligned')
DIR=('XY','YX','XZ','ZX','YZ','ZY')

def pair(key,e,r,u):
    v=(u if key[0]=='K' or r==1 else 3*u,u*r)
    return (e,v[::-1] if key[-1] else v)

def matrix():
    for mode,j,a,b,p,u,v,swap in product('KS',(1,3),SIG,SIG,(0,1),SIG,SIG,(0,1)):
        if mode=='S' and u!=v:continue
        key=(mode,j,a,b,p,u,v,swap)
        pref={0:(0,(1,0))}
        for k,e,z in [(1,p,1),(3,1-p,1),(4,p,-1),(5,1-p,-1)]:
            pref[k]=pair(key,e,(a,b)[e],z*(u,v)[e])
        tails=[]
        for e,z in product((0,1),SIG):
            rel=[a,b]
            rel[e]*=z
            tails.append((e,z,rel,[pair(key,e,rel[e],m*(u,v)[e]) for m in (1,-1)]))
        yield key,(pref,tails)

def advance(snap,field,e=-1,delta=None,site=None,values=()):
    state,phases,local,shadow,history=snap
    packed={i:(T,0.,U) for i,(T,y,z,U) in local.items()}
    end,book,g,errors,f=joint(state,packed,field,delta,site,values)
    for x in errors:c.near(x)
    c.minimum=min(c.minimum,min(f.values()))
    r=sign(values[0]*values[1]) if values else 0
    c.check((r==0)==(g==0))
    updated={};explicit={}
    for i,(T,y,z,U) in local.items():
        h=g if i==site else 0.
        t=B*T+h
        u=(1-R)*U+(1-B)*T
        dy=B*y+(r*h if e==0 else 0.)
        dz=B*z+(r*h if e==1 else 0.)
        c.check(t>=0 and u>=0 and t+1e-12>=abs(dy)+abs(dz))
        updated[i]=t,dy,dz,u
        old=shadow[i]
        q=[B*w for w in old[:4]]
        if i==site and r:
            c.check(e in (0,1))
            amount=A*(next(v.free for v in state.anatomy().local_ledgers() if v.node_id==i)-sum(old))
            c.near(amount-g)
            q[2*e+int(r<0)]+=amount
        q.append((1-R)*old[4]+(1-B)*sum(old[:4]))
        c.check(all(math.isfinite(x) and x>=0 for x in q))
        explicit[i]=tuple(q)
        for v in (t-sum(q[:4]),dy-q[0]+q[1],dz-q[2]+q[3],u-q[4],t-sum(book[i][:2]),u-book[i][2]):
            c.near(v)
    for v in end.anatomy().local_ledgers():
        c.near(v.free-sum(explicit[v.node_id])-f[v.node_id])
    history=tuple((i,k,r0,w*B) for i,k,r0,w in history)
    if r:history+=((site,e,r,1.),)
    return (end,phases,updated,explicit,history),g,f

def hint(snap,k,tag):
    state,phases,*_=snap
    j=key[1]
    tick=(k+j)*10
    base,step,cfg=c.contact(tick,0)
    plan=prepare(state,phases,base,step,cfg)
    c.inspect(plan.cue)
    delta,old,err,total=passive(state,plan)
    c.count+=1
    guard()
    c.near(err)
    c.near(total)
    c.check(all(map(math.isfinite,delta.values())))
    plan,scores=c.focus(state,plan,delta,cfg)
    phases=plan.phases
    choice=c.f.indices[plan.selected]
    c.check(plan.phase==(k+j)%4 and all(map(math.isfinite,scores)))
    c.check(choice==(plan.phase if plan.phase%2 else 1+2*int(scores[1]>scores[0])))
    cue=plan.cue.state
    tmp,g,f=advance(snap,cue.field)
    c.check(g==0)
    for a,b in zip(tmp[0].edges,cue.edges,strict=True):
        for attr in ('forward','reverse','refractory'):
            c.near(getattr(a,attr)-getattr(b,attr))
    post=(cue,phases,*tmp[2:])
    emit(tag=tag,k=k,kind='cue',choice=choice,phase=plan.phase,scores=scores,
         gap=(2-j)*(scores[0]-scores[1]),local=post[2],shadow=post[3],free=f)
    return post,plan,delta,tick

def detail(h,k,tag,event):
    post,plan,delta,tick=h
    e,vals=event
    used=[]
    def read(i,n):
        c.check(i==plan.selected and n==len(used) and n<2)
        used.append(n)
        return vals[n]/256 if i==c.f.ids[key[1]] else 0.
    raw,values=receive(plan,*c.contact(tick+5),read)
    c.inspect(raw)
    c.check(used==[0,1] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
    end,g,f=advance(post,raw.state.field,e,delta,plan.selected,values)
    emit(tag=tag,k=k,kind='detail',e=e,values=values,g=g,local=end[2],shadow=end[3],free=f,
         q=list(c.weights(end[0]).values()),R=[v.refractory for v in end[0].edges])
    return end,g

def choose(method,x,path,i,account,history,fast,fallback):
    _,y,z,_=account
    indirect='X' not in path
    if method=='aligned':fast=(0.,)*len(fast)
    if method=='single':v=y+z
    elif method in ('fresh','fixed') or (method=='separate' and indirect):v=0.
    else:
        if method=='cutY':y=0.
        if method=='cutZ':z=0.
        if method in ('last','exp'):
            def simple(e):
                h=[(r,w) for site,k,r,w in history if site==c.f.ids[i] and k==e]
                if method=='last':return h[-1][0] if h else 0
                return math.fsum(r*w for r,w in h)
            y,z=simple(0),simple(1)
        v=y*z if indirect else y if 'Y' in path else z
    p=sign(x)*sign(v)
    return p,(2-i)*p if p else fallback

def probe(h,k,tag,rel):
    post,plan,delta,tick=h
    i=c.f.indices[plan.selected]
    acc=post[2][plan.selected]
    truth=dict(X=1,Y=rel[0],Z=rel[1])
    fast=tuple(v.activation for v in post[0].field.layer.neurons)
    for path,x in product(DIR,SIG):
        y=x*truth[path[0]]*truth[path[1]]
        for method in METHODS:
            commit=None
            for branch,hidden in enumerate((y,-y,0) if method=='link' else (y,)):
                read,used=sensor(key[1],(x,hidden))
                visible=read(i,0)
                dec=choose(method,visible,path,i,acc,post[4],fast,2*key[-1]-1)
                if commit is None:commit=dec
                c.check(commit==dec)
                p,d=dec
                emit(tag=tag,k=k,kind='commit',path=path,x=visible,branch=branch,
                     method=method,p=p,d=d,i=i,acc=acc,product=acc[1]*acc[2])
                got=read(i,d)
                c.check(used==[(i,0),(i,d)])
                emit(kind='received',got=got,truth=hidden)
                guard()

def run(pref,tails):
    j=key[1]
    snap=(c.f.start,(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},())
    for k in range(-j,7):
        snap,g=detail(hint(snap,k,'P'),k,'P',pref.get(k,(0,(0,0))))
    h=hint(snap,7,'P')
    check=repr(h)
    probe(h,7,'P',key[2:4])
    for e,z,rel,events in tails:
        tag=('Y' if e==0 else 'Z')+str(z)
        c.check(repr(h)==check)
        mid,g7=detail(h,7,tag,events[0])
        end,g8=detail(hint(mid,8,tag),8,tag,events[1])
        q=hint(end,9,tag)
        site=c.f.ids[j]
        emit(kind='mass',tag=tag,old=abs(snap[2][site][1+e])*B**4,
             new=B**2*g7+g8,other=abs(q[0][2][site][2-e]))
        probe(q,9,tag,rel)
        c.check(repr(h)==check)
        guard()

if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:
        paths=[Path(__file__),Path('mcm_field_organism/research_merkmal02.py'),
               Path('docs/MERKMAL14_PLAN.txt'),Path('mcm_field_organism/research_shared19.py'),c.DLL,
               Path('mcm_field_organism/research_change.py'),Path('tests/research_compare16.py')]
        paths.extend([Path('docs/MERKMAL05.txt'),Path('mcm_field_organism/research_detail_loop.py')])
        cases=list(matrix())
        c.check(len(cases)==192)
        (OUT/'matrix.json').write_text(json.dumps([dict(key=k,seq=v) for k,v in cases]))
        paths.extend([OUT/'matrix.json',Path('docs/MERKMAL13.txt'),Path('tests/research_merkmal08.py')])
        (OUT/'consumed.json').write_text(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-14-EINMAL',
             task='bb22b4e1-1893-4cc4-92f3-893aa186d79e',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,178)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with gzip.open(OUT/'rows.jsonl.gz','xt',compresslevel=2) as log:
            for n,(key,seq) in enumerate(cases):
                emit(kind='prefix',key=key,n=n)
                run(*seq)
                guard()
        c.check(c.count==LIMIT)
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                    minimum=c.minimum,worst=c.worst,sha=c.digest(OUT/'rows.jsonl.gz'),
                    consumption=c.digest(OUT/'consumed.json'))
        guard()
        (OUT/'complete.json').write_text(json.dumps(report,default=float,allow_nan=False))
        print(report)
    except BaseException:
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
