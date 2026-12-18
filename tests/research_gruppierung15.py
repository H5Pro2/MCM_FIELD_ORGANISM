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
OUT=Path('docs/gruppierung15')
LIMIT=57888
ARMS='active N B C oldest middle nearest majority noAssignment oneBit zero last diagnosis table direct inverseCombined nearestTriple raw swappedWeights swappedTrends'.split()

def guard():
    c.check(c.count<=LIMIT and clock()-start<115 and c.peak_working_set()<256*1024**2)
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
KEYS=list(product((1,3),range(3)))
TRAIN=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
TEST=list(product(product(SIG,repeat=3),SIG,(False,True)))
idle=(.1,'XY',(0,0))
A,Bb,C,T='XY','YX','XZ','YZ'
def design(key):
    site,law=key
    seq=[]
    def add(path,p):
        for x in ((1,-1) if path==T else (-p,)):
            while len(seq)%4!=site:seq.append(idle)
            seq.append((.1,path,(x,x*p)))
    def row(z,h,u=1,v=-1,rev=False):
        n,p,q=z
        def V(d,e):
            pairs=[(Bb,d),(C,e)]
            if h<0:pairs.reverse()
            for path,v in pairs:
                add(path,v*h)
                add(path,h)
        old=[(u,-v,p),(-u,v,q)]
        if rev:old.reverse()
        for (b,e,a),gap in zip(old,(4,8)):
            V(b,e)
            if h<0:seq.extend([idle]*gap)
            add(A,a)
        V(-u,-v)
        add(A,n)
        V(u,v)
        if h>0:add(T,z[law])
    for z in TRAIN:row(z,1)
    root=seq[:]
    branches=[]
    for z,u,rev in TEST:
        seq=root[:]
        row(z,-1,u,u,rev)
        branches.append((seq[len(root):],z[law]))
    c.check(len(root)<=336 and all(len(t)+2<=90 for t,_ in branches))
    return root,branches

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
def weights(h):
    return [((h>>s)+8)%16-8 for s in (20,24,28)]
def update(h,path,p):
    if path in (Bb,C):
        s=0 if path==Bb else 4
        return (h&~(15<<s))|((((h>>s)&3)*4+(1+int(p>0) if p else 0))<<s)
    if path==A:
        t=trend(h)
        v=(8+int(p>0)+2*int(t[0]>0)+4*int(t[1]>0)) if t and p else 0
        return (h&~(4095<<8))|(((h>>12)&255)<<8)|(v<<16)
    z,_=match(h)
    if not z or not p:return h
    w=[x+p*y for x,y in zip(weights(h),z)]
    c.check(all(abs(x)<=4 for x in w))
    excluded=(h>>32)|sum(1<<j for j,v in enumerate(z) if v!=p)
    return (h&1048575)|sum((x%16)<<(20+4*k) for k,x in enumerate(w))|(excluded<<32)
def choose(i,x,path,phase,h):
    d=(-1,-1,1,1)[phase]
    if path==T and x:
        z,ranks=match(h)
        w=weights(h)
        score=sum(a*b for a,b in zip(z,w)) if z else 0
        allowed=[j for j in range(3) if not h&(1<<(32+j))]
        y=(score>0)-(score<0)
        if not z or not allowed or any(z[j]!=y for j in allowed):y=0
        p=sign(x)*y
        rank=ranks[allowed[0]] if y and len(allowed)==1 else None
        return [(p,(2-i)*p if p and not phase%2 else d),z,w,score,ranks,rank]
    return [(0,d)]
def run(state,j,seq,startk,stop=False):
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
        if vals[0]:
            c.check(i==j and (path==T or y))
        if x and not stop:H[i]=update(H.get(i,0),path,x*y)
        c.check(0<=H.get(i,0)<2**35)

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
            c.check(sum(bool(r[3]*r[6]) and r[1]==T for r in rows)==4)
            seal=pickle.dumps(root)
            idx.append(writeblock(f,[key,sha(seal),rows]))
            for q,(tail,p) in enumerate(branches,1):
                child,log=run(clone(root,seal),j,tail,len(seq))
                frozen=pickle.dumps(child)
                ends=[]
                for x in SIG:
                    _,last=run(clone(child,frozen),j,[(.1,T,(x,x*p))],len(seq)+len(tail),stop=True)
                    ends.append(last[0])
                    c.check(pickle.dumps(child)==frozen)
                    guard()
                c.check(pickle.dumps(root)==seal)
                idx.append(writeblock(f,[key,q,sha(seal),sha(frozen),log,p,ends]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==198)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    try:
        streams=[design(k) for k in KEYS]
        count=3*sum(len(a)+sum(len(b)+2 for b,_ in bs) for a,bs in streams)
        matrix=dict(streams=streams,keys=KEYS,tests=SIG,arms=ARMS,train=TRAIN,test=TEST,count=count)
        c.check(len(set(KEYS))==6 and count<=LIMIT)
        c.check(len(TEST)==32 and all(len(bs)==32 for _,bs in streams))
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG15_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG14.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',Path('tests/research_merkmal08.py')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-15-EINMAL',task='6c83fe75-072f-48f2-81a2-a1eeb5f787ea',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,115)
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
