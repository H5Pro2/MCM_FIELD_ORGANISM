"""Isolated diagnostic choice. No change to pair learning."""
from time import perf_counter as clock
start=clock()
import gzip,json,shutil,traceback,math,hashlib
from itertools import product
from pathlib import Path
from collections import Counter
from tests import research_merkmal20 as base
from tests.research_merkmal20 import c,edge,advance,hint,sign,B,memory,decide
from tests.research_merkmal08 import sensor
OUT=Path('docs/gruppierung20')
LIMIT=61824
ARMS="local hold counter independent alternating lastU historyU lastPair table".split()

def guard():
    c.check(c.count<=LIMIT and clock()-start<145 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+2097152<=16777216 and shutil.disk_usage(OUT).free>n+2097152)
def pack(x):return json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def save(name,obj):
    data=pack(obj)
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))
    c.check((OUT/name).read_bytes()==data)

def hint(snap,k,level):
    state,phases,*_=snap
    tick=k*10
    _,step,cfg=c.contact(tick,0)
    base=c.distribution(tick,tick+5,f"frame{tick}",(level,0.,0.,0.))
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
    c.check(plan.phase==k%4 and all(map(math.isfinite,scores)))
    c.check(choice==(plan.phase if plan.phase%2 else 1+2*int(scores[1]>scores[0])))
    cue=plan.cue.state
    tmp,g,f=advance(snap,cue.field)
    c.check(g==0)
    for a,b in zip(tmp[0].edges,cue.edges,strict=True):
        for attr in ('forward','reverse','refractory'):
            c.near(getattr(a,attr)-getattr(b,attr))
    post=(cue,phases,*tmp[2:])
    return post,plan,delta,tick,scores

def writeblock(f,obj):
    data=pack(obj)
    blob=gzip.compress(data+b'\n',compresslevel=2,mtime=0)
    space(len(blob))
    pos=f.tell()
    c.check(f.write(blob)==len(blob))
    f.seek(pos)
    c.check(gzip.decompress(f.read(len(blob)))==data+b'\n')
    guard()
    return hashlib.sha256(data).hexdigest()


import pickle,copy
SIG=(-1,1)

from itertools import combinations
P=list(combinations(range(4),2))
KEYS=list(product((1,3),range(2),SIG))
TRAIN=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]

idle=(.1,'XY',(0,0))
A,Bb,C,T='XY','YX','XZ','YZ'
def design(key):
    site,order,env=key
    nodes=[]
    time={'':0}
    def node(name,parent,z,u,h,mode,target,action=None):
        k=time[parent]
        seq=[]
        def add(path,p):
            while (k+len(seq))%4!=site:seq.append(idle)
            seq.append((.1,path,(-p,-1)))
        def V(l,r):
            for path,d in [(Bb,l),(C,r)][::h]:
                add(path,d*h)
                add(path,h)
        n,p,q=z
        for l,r,value in [(u,-1,p),(-u,1,q)][::h]:
            V(l,r)
            add(A,value)
        V(-u,-1)
        add(A,n)
        V(u,1)
        ends=[]
        if mode=='train':
            add(T,target)
            add(T,-target)
            seq[-1]=(.1,T,(target,1))
        elif mode=='trigger':add(T,target)
        elif mode=='end':ends=[target]
        else:seq.append((.1,T,(1,target)))
        time[name]=k+len(seq)
        c.check(len(seq)+2*len(ends)<=(84 if mode=='train' else 80))
        nodes.append([name,parent,z,seq,ends,action])
        return name
    root=''
    for i,z in enumerate(TRAIN):root=node('D'+str(i),root,z,1,1,'train',z[0])
    old=0
    def axes(a,b,c):return (b,a,c) if old else (a,b,c)
    for i,change in enumerate(([0,1,1,0],[1,0,0,1])[order]):
        u=env*(1-2*change)
        root=node('F'+str(i),root,axes(-1,1,-1),u,1,'trigger',1)
        root=node('P'+str(i),root,axes(1,-1,1),1,1,'focus',1-2*change)
        if change!=i%2:
            root=node('Q'+str(i),root,axes(-1,1,1),-1,1,'focus',2*change-1)
        old^=change
    c.check(old==0)
    for u in SIG:
        tag='U'+str(u)
        parent=node(tag,root,(-1,1,-1),u,-1,'trigger',1)
        for side,visible in product(range(2),repeat=2):
            name=tag+str(side)+str(visible)
            p=u*env
            branch=node(name,parent,(1,-1,-1),1,-1,'focus',p*visible,side)
            node(name+'Z',branch,(-1,1,1),-1,-1,'end',-p)
    return nodes

def trend(h):
    x=[(h>>s)&3 for s in (0,2,4,6)]
    if not all(x):return None
    return tuple(1 if x[i]==x[i+1] else -1 for i in (0,2))
def match(h):
    t=trend(h)
    a=[(h>>s)&15 for s in (8,12,16)]
    if not t or not all(a):return None,None
    ranks=[2]
    for k in (1,2):
        hit=[j for j,v in enumerate(a) if bool(v&(1<<k))==(t[k-1]>0)]
        if len(hit)!=1:return None,None
        ranks.extend(hit)
    return [1 if a[j]&1 else -1 for j in ranks],ranks
def decode(h):
    return [(h>>20)&7,(h>>23)&1,(h>>24)&3,(h>>26)&1,(h>>27)&1,
            (0,1,2,-2,-1)[(h>>28)%5],(0,1,2,-2,-1)[(h>>28)//5]]
def update(h,path,p):
    if path in (Bb,C):
        s=0 if path==Bb else 4
        return (h&~(15<<s))|((((h>>s)&3)*4+(1+int(p>0) if p else 0))<<s)
    if path==A:
        t=trend(h)
        v=(8+int(p>0)+2*int(t[0]>0)+4*int(t[1]>0)) if t and p else 0
        return (h&~(4095<<8))|(((h>>12)&255)<<8)|(v<<16)
    z,_=match(h)
    if not z:return h
    m,u,old,startbit,retry,minus,plus=decode(h)
    scores=[minus,plus]
    if p:
        good=sum(1<<j for j,v in enumerate(z) if v==p)
        if m.bit_count()==1 and not m&good:
            old=m.bit_length()
            m|=good
            u=int(trend(h)[0]>0)
            startbit^=1
            retry=0
        else:
            m &= good
            if old and m.bit_count()==1:
                scores[u]=max(-2,min(2,scores[u]+(1 if m.bit_length()!=old else -1)))
                old=retry=0
    elif old and m==3 and z[0]!=z[1]:retry=1
    return ((h&1048575)|(m<<20)|(u<<23)|(old<<24)|(startbit<<26)|(retry<<27)
            |(((scores[0]%5)+5*(scores[1]%5))<<28))
def forecast(h):
    z,_=match(h)
    m,u,old,startbit,retry,l,r=decode(h)
    options={v for i,v in enumerate(z or []) if m&(1<<i)}
    y=next(iter(options)) if len(options)==1 else 0
    side=None
    if old and m==3 and z and len(options)==2:
        if abs(l)==abs(r)==2:
            if not retry:side=int((l,r)[u]>0)
        else:side=(1-startbit)^retry
    return [y,z,m,side,old,u,l,r]
def run(state,j,seq,startk,stop=False,action=None):
    snap,trace,H=state
    rows=[]
    for k,(level,path,vals) in enumerate(seq,startk):
        c.check(not tapped)
        post,plan,delta,tick,scores=hint(snap,k,level)
        c.check(len(tapped)==1)
        value=tapped.pop()
        c.near(value-level)

        i=c.f.indices[plan.selected]
        local=post[2][plan.selected][1:3]
        pre=forecast(H.get(i,7<<20)) if path==T else [0]
        get,used=sensor(j,vals)
        commit=[]
        ix=0
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                p=sign(x)*pre[0] if x else 0
                if x and path==T and not plan.phase%2:
                    side=pre[3] if action is None else action
                    if side is not None and pre[4] in (1,2):
                        p=sign(x)*pre[1][(pre[4]-1)^side]
                d=(2-i)*p if p and not plan.phase%2 else (-1,-1,1,1)[plan.phase]
                commit.extend([(p,d),*pre])
                return x
            return get(i,commit[ix][1])
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        c.check(len(tapped)==1 and tapped.pop()==0.)
        p,d=commit[ix]
        x,y=[int(z*256) for z in values]
        c.check(used==[(i,0),(i,d)] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
        c.check((x,y)==(vals[0] if i==j else 0,vals[1] if i==j and d==(2-j)*vals[1] else 0))
        e=edge(path)
        snap,g,f=advance(post,raw.state.field,e,delta,plan.selected,values if e>=0 else (sum(values),0.))
        c.check(bool(g)==bool(e>=0 and x*y))
        if vals[0]:
            c.check(i==j and (path==T or y))
        if x and not stop:H[i]=update(H.get(i,7<<20),path,x*y)
        c.check(0<=H.get(i,7<<20)<2**33)

        trace=H.get(i,7<<20)
        rows.append((value,path,i,x,p,d,y,g,trace,local,scores,snap[2][plan.selected],f[plan.selected],commit))
    guard()
    return (snap,None,H),rows
def blank():
    return ((copy.deepcopy(c.f.start),(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},()),((),None),{})
def sha(b):return hashlib.sha256(b).hexdigest()


def clone(parent,seal):
    child=pickle.loads(seal)
    c.check(child==parent and child[0][0] is not parent[0][0] and child[2] is not parent[2])
    for k,v in parent[2].items():
        if isinstance(v,(dict,list)):c.check(child[2][k] is not v)
    return child




def execute(matrix):
    idx=[]
    with (OUT/'rows.gz').open('x+b',buffering=0) as f:
        for key,nodes in zip(KEYS,matrix['streams'],strict=True):
            j=key[0]
            initial=blank()
            states={'':(initial,pickle.dumps(initial),0)}
            for name,parent,z,seq,targets,action in nodes:
                root,seal,k=states[parent]
                child,log=run(clone(root,seal),j,seq,k,action=action)
                c.check(pickle.dumps(root)==seal)
                frozen=pickle.dumps(child)
                states[name]=(child,frozen,k+len(seq))
                ends=[]
                for p in targets:
                    for x in SIG:
                        _,last=run(clone(child,frozen),j,[(.1,T,(x,x*p))],k+len(seq),stop=True)
                        ends.append(last[0])
                        c.check(pickle.dumps(child)==frozen)
                        guard()
                idx.append(writeblock(f,[key,name,sha(seal),sha(frozen),log,ends]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==256)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    try:
        streams=[design(k) for k in KEYS]
        count=3*sum(len(seq)+2*len(ends) for nodes in streams for _,_,_,seq,ends,_ in nodes)
        matrix=dict(streams=streams,keys=KEYS,tests=SIG,arms=ARMS,train=TRAIN,count=count)
        c.check(len(set(KEYS))==8 and count<=LIMIT and all(len(nodes)==32 for nodes in streams))
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG20_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG19.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',Path('tests/research_merkmal08.py')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-20-EINMAL',task='78cb5f36-8257-428e-b5b9-2e2fc20eab35',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,145)
        prepare,receive,passive,_=base.measured_loop(Counter(),True,True)
        guard()
        tapped=[]
        mapper=prepare.__globals__['_mapped_receptor_contacts']
        def capture(docks,base):
            v=mapper(docks,base)
            tapped.append(v[c.f.ids[0]])
            return v
        prepare.__globals__['_mapped_receptor_contacts']=capture
        execute(matrix)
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
