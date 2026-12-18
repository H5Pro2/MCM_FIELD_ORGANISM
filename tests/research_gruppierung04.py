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
OUT=Path('docs/gruppierung04')
LIMIT=29952
ARMS=('active','last','previous','T','byPattern','source','table','omitT','omitA')

def guard():
    c.check(c.count<=LIMIT and clock()-start<85 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+1048576<=8388608 and shutil.disk_usage(OUT).free>n+1048576)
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

KEYS=list(product((1,3),SIG,SIG,SIG,SIG,(0,1)))
idle=(.1,'XY',(0,0))
A,Bb,C,T='XY','YX','XZ','YZ'
def design(key):
    j,u,v,s,t,r=key
    seq=[]
    def add(path,p):
        for x in ((1,-1) if path==T else (-p,)):
            while len(seq)%4!=j:seq.append(idle)
            seq.append((.1,path,(x,x*p)))
    def context(k,rev):
        for h in ((1,0) if rev else (0,1)):
            add((Bb,C)[h],1 if k&(2>>h) else -1)
    diag=[(1,u),(2,v)]
    if r:diag.reverse()
    for k,path,p in [(0,A,1),(3,A,-1),(0,T,1)]+[(k,T,z) for k,z in diag]:
        context(k,r)
        add(path,p)
    old,new=((3,t),(0,s)) if r else ((0,s),(3,t))
    for k,p in [(old[0],-old[1]),old,new,new]:
        context(k,r)
        add(A,p)
    root=seq[:]
    branches=[]
    for q in (1,2):
        seq=root[:]
        if q==2:
            add(A,new[1])
            seq.extend([idle]*8)
        context(q,q==2)
        target=s if (u,v)[q-1]==1 else t
        branches.append((seq[len(root):],target))
    c.check(len(root)+sum(len(b)+2 for b,_ in branches)<=156)
    c.check(sum(bool(x[2][0]) for x in root+branches[0][0]+branches[1][0])==35)
    return root,branches

def consensus(values):
    z=set(values)
    return z.pop() if len(z)==1 else 0
def predict_all(events):
    ctx={}
    history=[]
    last={}
    eligible=set((A,Bb,C,'ZX'))
    by={}
    link={0:0,3:3}
    anchor={}
    for path,p in events:
        k=2*int(ctx.get(Bb,0)>0)+int(ctx.get(C,0)>0) if len(ctx)==2 else None
        if path in (Bb,C):ctx[path]=p
        if path!=T:last[path]=p
        if path in (A,T) and k is not None:
            history.append((path,k,p))
            if path==A:anchor[k]=p
            else:
                eligible={a for a in eligible if last.get(a,p)==p}
                by[k]=p
                if k in (1,2) and anchor.get(0) and anchor.get(0)==-anchor.get(3,0):
                    link[k]=0 if anchor[0]==p else 3
    if len(ctx)!=2:return [0]*len(ARMS),[]
    q=2*int(ctx[Bb]>0)+int(ctx[C]>0)
    av=[p for path,k,p in history if path==A]
    tv=[p for path,k,p in history if path==T]
    def infer(mode):
        out={}
        for mask in range(1,8):
            mem={}
            n=0
            for path,k,p in history:
                g=(mask>>k)&1
                if path==A:
                    n+=1
                    mem[g]=0 if mode=='a' and n==4 else p
                elif not (mode=='t' and k==q):
                    if mem.get(g) and mem[g]!=p:break
                    mem[g]=p
            else:out[mask]=mem.get((mask>>q)&1,0)
        return consensus(out.values()),out
    active,states=infer('')
    mt,st=infer('t')
    ma,sa=infer('a')
    return [active,([0]+av)[-1],([0,0]+av)[-2],([0]+tv)[-1],by.get(q,0),
            consensus(last.get(a,0) for a in eligible),anchor.get(link.get(q),0),mt,ma],[states,st,sa,sorted(eligible)]
def choose(i,x,path,phase,H):
    d=(-1,-1,1,1)[phase]
    if path!=T or not x:return [(0,d)]
    answers,proof=predict_all(H.get(i,()))
    p=sign(x)*answers[0] if phase%2==0 else 0
    return [(p,(2-i)*p if p else d),answers,proof]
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
                commit.extend(choose(i,x,path,plan.phase,H))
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
        if x*y:H[i]=H.get(i,())+((path,x*y),)

        trace=sha(pack(H))
        rows.append((value,path,i,x,p,d,y,g,trace,local,scores,snap[2][plan.selected],f[plan.selected],commit))
    guard()
    return (snap,trace,H),rows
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
    c.check(c.count==matrix['count'] and len(idx)==192)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    try:
        streams=[design(k) for k in KEYS]
        count=3*sum(len(a)+sum(len(b)+2 for b,_ in bs) for a,bs in streams)
        matrix=dict(streams=streams,keys=KEYS,tests=SIG,arms=ARMS,count=count)
        c.check(len(set(KEYS))==64 and count<=LIMIT)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG04_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG03.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',Path('docs/GRUPPIERUNG02.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-04-EINMAL',task='1199f7f8-9a3a-41a0-bae4-da8ff5998731',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,85)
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
