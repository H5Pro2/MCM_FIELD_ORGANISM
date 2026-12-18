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
OUT=Path('docs/gruppierung24')
LIMIT=101376
ARMS="active copy blocked flipped replaced library table single fixed position rawPair exact inverse".split()

def guard():
    c.check(c.count<=LIMIT and clock()-start<205 and c.peak_working_set()<256*1024**2)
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
KEYS=list(product((1,3),((0,5),(3,4)),SIG,SIG))
TRAIN=[x for x in product(SIG,repeat=6) if math.prod(x)==1]
TEST=[x for x in product(SIG,repeat=6) if math.prod(x)==-1]
idle=(.1,'XY',(0,0))
A,Bb,C,T='XY','YX','XZ','YZ'
ROLES=(A,Bb,C)
ORDERS=((4,5,2,0,1,3),(2,4,0,3,5,1))
def design(key):
    site,(i,j),sigma,order=key
    seq=[]
    def add(path,x,y):
        while len(seq)%4!=site:seq.append(idle)
        seq.append((.1,path,(x,y)))
    def sources(x,positions,gap):
        for k,pos in enumerate(positions):
            if k==gap:seq.extend([idle]*4)
            add(ROLES[pos//2],-x[pos],-1)
    visible=[]
    for n,x in enumerate(TRAIN[::order]):
        sources(x,(0,2,4,1,3,5),n%6)
        t=sigma*x[i]*x[j]
        f=-x[1]
        add(T,f,f*t)
        if f*t==-1:visible.append((x,t))
        add(A,-1,-1)
    c.check(Counter(t for x,t in visible)=={-1:8,1:8})
    for a,b in combinations(range(6),2):
        corr=sum(x[a]*x[b]*t for x,t in visible)
        c.check(corr==(16*sigma if (a,b)==(i,j) else 0))
        c.check(sum(x[a]*x[b] for x,t in visible)==0)
    root=seq[:]
    branches=[]
    for n,x in enumerate(TEST):
        seq=root[:]
        sources(x,ORDERS[n%2],n%6)
        branches.append((seq[len(root):],sigma*x[i]*x[j]))
    c.check(len(root)<=1152 and all(len(t)+2<=30 for t,_ in branches))
    return root,branches

def slots(h):
    return [((h>>(2*k))&3) for k in range(6)]
def link(h):
    v=h>>129
    return [v&7,(v>>3)&7,1 if v&64 else -1] if v&128 else None
def bind(h,a,b,s):
    return (h&((1<<129)-1))|((128+a+8*b+64*int(s>0))<<129)
def update(h,path,p):
    if path!=T:
        shift=4*ROLES.index(path)
        v=((h>>(shift+2))&3)+4*(1+int(p>0))
        return (h&~(15<<shift))|(v<<shift),None
    raw=slots(h)
    if not all(raw):return h,None
    n=min(16,1+((h>>124)&31))
    window=(1<<n)-1
    traces=[(((h>>(12+16*k))<<1)|bit)&window for k,bit in enumerate(
            [x-1 for x in raw]+[int(p>0)])]
    h=(h&4095)|(n<<124)|sum(v<<(12+16*k) for k,v in enumerate(traces))
    directory={}
    for k,v in enumerate(traces[:6]):directory.setdefault(v,[]).append(k)
    count=0
    for a,v in enumerate(traces[:6]):
        for s in SIG:
            target=v^traces[6]^(window if s==1 else 0)
            for b in directory.get(target,()):
                if a<b:
                    count+=1
                    found=(a,b,s)
    if count==1:h=bind(h,*found)
    return h,[n,count,link(h)]
def choose(i,x,path,phase,h):
    d=(-1,-1,1,1)[phase]
    edge=link(h)
    if path==T and x and edge:
        a,b,s=edge
        v=slots(h)
        if v[a] and v[b]:
            p=sign(x)*s*(2*v[a]-3)*(2*v[b]-3)
            return [(p,(2-i)*p if not phase%2 else d),edge]
    return [(0,d),None]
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
        if x*y and not stop:
            H[i],event=update(H.get(i,0),path,x*y)
            if event:commit.append(event)
        c.check(0<=H.get(i,0)<2**137)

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
            empty=blank()
            c.check(not empty[2] and link(0) is None)
            root,rows=run(empty,j,seq,0)
            c.check(sum(bool(r[3]*r[6]) and r[1]==T for r in rows)==16)
            seal=pickle.dumps(root)
            idx.append(writeblock(f,[key,sha(seal),rows,0,link(0)]))
            for q,(tail,p) in enumerate(branches,1):
                child,log=run(clone(root,seal),j,tail,len(seq))
                frozen=pickle.dumps(child)
                ends=[]
                for x in SIG:
                    interventions=[]
                    for mode in ARMS[1:5]:
                        trial=clone(child,frozen)
                        h=trial[2][j]
                        ref=link(h)
                        if ref:
                            a,b,s=ref
                            if mode=='blocked':h &= (1<<129)-1
                            if mode=='flipped':h=bind(h,a,b,-s)
                            if mode=='replaced':h=bind(h,a,1,s)
                        trial[2][j]=h
                        interventions.append(choose(j,x,T,(len(seq)+len(tail))%4,h))
                    _,last=run(clone(child,frozen),j,[(.1,T,(x,x*p))],len(seq)+len(tail),stop=True)
                    c.check(interventions[0]==last[0][-1])
                    ends.append([last[0],interventions])
                    c.check(pickle.dumps(child)==frozen)
                    guard()
                c.check(pickle.dumps(root)==seal)
                idx.append(writeblock(f,[key,q,sha(seal),sha(frozen),log,p,ends]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==528)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py'})
    try:
        streams=[design(k) for k in KEYS]
        count=3*sum(len(a)+sum(len(b)+2 for b,_ in bs) for a,bs in streams)
        matrix=dict(streams=streams,keys=KEYS,tests=SIG,arms=ARMS,train=TRAIN,test=TEST,count=count,orders=ORDERS,preflight="8+8, 14 orthogonal alternatives")
        c.check(len(set(KEYS))==16 and count<=LIMIT)
        c.check(len(TEST)==32 and all(len(bs)==32 for _,bs in streams))
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG24_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG23.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',Path('tests/research_merkmal08.py')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-24-EINMAL',task='adedf4a5-29e9-4943-b0cf-468531009105',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,205)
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
