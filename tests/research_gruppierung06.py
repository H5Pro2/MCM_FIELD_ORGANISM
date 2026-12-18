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
OUT=Path('docs/gruppierung06')
LIMIT=74520
ARMS=('active','split','last','two','reference','table','omit')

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
W=[w for w in product(range(4),repeat=4) if w[0]==0 and all(w[i]<=max(w[:i])+1 for i in range(1,4))]
KEYS=list(product((1,3),W))
idle=(.1,'XY',(0,0))
A,Bb,C,T='XY','YX','XZ','YZ'
def design(key):
    j,w=key
    seq=[]
    def add(path,p):
        for x in ((1,-1) if path==T else (-p,)):
            while len(seq)%4!=j:seq.append(idle)
            seq.append((.1,path,(x,x*p)))
    def event(i,path,p):
        add(Bb,1 if i&2 else -1)
        add(C,1 if i&1 else -1)
        add(path,p)
    for a in (1,-1):
        for i,k in (P if a==1 else P[::-1]):
            event(i,A,a)
            event(k,A,-a)
            event(i,T,-a if w[i]==w[k] else a)
    root=seq[:]
    branches=[]
    for i,k in P:
        seq=root[:]
        for h in [i]+[t for t in range(4) if t not in (i,k)]:event(h,A,1)
        event(k,A,-1)
        add(Bb,1 if i&2 else -1)
        add(C,1 if i&1 else -1)
        branches.append((seq[len(root):],-1 if w[i]==w[k] else 1))
    c.check(len(root)<=480 and all(len(t)+2<=58 for t,_ in branches))
    return root,branches

def closure(r):
    labels=list(range(4))
    for (i,k),v in zip(P,r):
        if v==1:
            a,b=labels[i],labels[k]
            labels=[a if t==b else t for t in labels]
    diff={frozenset((labels[i],labels[k])) for (i,k),v in zip(P,r) if v==2}
    return labels,diff
def context(h):
    x,y=(h>>20)&3,(h>>22)&3
    return 2*(x-1)+y-1 if x and y else None
def update(h,path,p):
    val=1+int(p>0)
    if path in (Bb,C):
        shift=20 if path==Bb else 22
        return (h&~(3<<shift))|(val<<shift)
    q=context(h)
    if q is None or h>>32:return h
    r=[(h>>(2*i))&3 for i in range(6)]
    mem=[(h>>(12+2*i))&3 for i in range(4)]
    older,new=(h>>24)&15,(h>>28)&15
    if path==A:
        older,new=new,8|(q<<1)|(val-1)
    else:
        i,k=(older>>1)&3,(new>>1)&3
        if older and new and i==q and i!=k and (older^new)&1:
            ix=P.index(tuple(sorted((i,k))))
            z=1 if (new&1)==val-1 else 2
            if r[ix] not in (0,z):return 1<<32
            r[ix]=z
    labels,diff=closure(r)
    if any(len(d)==1 for d in diff):return 1<<32
    for i in range(4):
        if labels[i]==labels[q]:mem[i]=val
        elif path==A and frozenset((labels[i],labels[q])) not in diff and mem[i]!=val:mem[i]=0
    return (h&(15<<20))|(older<<24)|(new<<28)|sum(v<<(2*i) for i,v in enumerate(r+mem))
def choose(i,x,path,phase,h):
    d=(-1,-1,1,1)[phase]
    q=context(h)
    if path==T and x and phase%2==0 and q is not None and not h>>32:
        v=(h>>(12+2*q))&3
        if v:
            p=sign(x)*(2*v-3)
            return [(p,(2-i)*p)]
    return [(0,d)]
def run(state,j,seq,startk):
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
        get,used=sensor(j,vals)
        commit=[]
        ix=0
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                commit.extend(choose(i,x,path,plan.phase,H.get(i,0)))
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
        if x*y:H[i]=update(H.get(i,0),path,x*y)
        c.check(0<=H.get(i,0)<2**33)

        trace=H.get(i,0)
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
        for key in KEYS:
            j=key[0]
            seq,branches=design(key)
            root,rows=run(blank(),j,seq,0)
            seal=pickle.dumps(root)
            idx.append(writeblock(f,[key,sha(seal),rows]))
            for q,(tail,p) in enumerate(branches,1):
                child,log=run(clone(root,seal),j,tail,len(seq))
                frozen=pickle.dumps(child)
                ends=[]
                for x in SIG:
                    _,last=run(clone(child,frozen),j,[(.1,T,(x,x*p))],len(seq)+len(tail))
                    ends.append(last[0])
                    c.check(pickle.dumps(child)==frozen)
                    guard()
                c.check(pickle.dumps(root)==seal)
                idx.append(writeblock(f,[key,q,sha(seal),sha(frozen),log,p,ends]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==210)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    try:
        streams=[design(k) for k in KEYS]
        count=3*sum(len(a)+sum(len(b)+2 for b,_ in bs) for a,bs in streams)
        matrix=dict(streams=streams,keys=KEYS,tests=SIG,arms=ARMS,count=count)
        c.check(len(set(KEYS))==30 and count<=LIMIT)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG06_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG05.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',Path('docs/GRUPPIERUNG02.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-06-EINMAL',task='347816ce-c9ba-4c99-bcc0-bd4449cca9f3',design="deterministic",hashes=hashes))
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
