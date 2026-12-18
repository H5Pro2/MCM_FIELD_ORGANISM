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
OUT=Path('docs/gruppierung30')
LIMIT=51840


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
KEYS=(1,3)
A,BPATH,C,T='XY','YX','XZ','YZ'
def design(site,w,ref):
    a,b,k,s,t=ref['worlds'][w]
    seq=[]
    def row(x,path,f,n,offset):
        out=[]
        def add(p,u,v):
            while (offset+len(out))%4!=site:out.append((.1,A,(0,0)))
            out.append((.1,p,(u,v)))
        for r,q in enumerate(((0,3,1,4,2,5),(3,0,4,1,5,2),(0,1,3,4,5,2))[n%3]):
            if r==n%6:out.extend([(.1,A,(0,0))]*4)
            add(A if q<3 else BPATH,-x[q],-1)
        v=f*s*x[a]*x[b]*(1 if path==C else t*x[k])
        if testing:out.append((.1,path,(f,v)))
        else:add(path,f,v)
        return out,add
    testing=False
    for p,D in [(C,ref['D']),(T,ref['E'])]:
        for n,(f,x) in enumerate(product((1,-1),D)):
            out,add=row(x,p,f,n,len(seq))
            add(A,-1,-1)
            c.check(len(out)<=36)
            seq+=out
    testing=True
    tails=[row(x,T,f,n//2,len(seq))[0] for n,(x,f) in enumerate(product(ref['X'],SIG))]
    return site,w,seq,tails

# Immutable word: 12 raw, 56 samples, 3 fill, owner, 2 x 8 links
def raw(h):
    return tuple((0,-1,1)[(h>>(2*i))&3] for i in range(6))
def link(h,r):
    v=h>>(72+8*r)&255
    return (v&7,(v>>3)&7,1 if v&64 else -1) if v&128 else None
def put(h,r,l):
    v=0 if not l else 128+l[0]+8*l[1]+64*int(l[2]>0)
    q=72+8*r
    return (h&~(255<<q))|(v<<q)
def replace_base(h,l):
    if l!=link(h,0):
        h=put(h&4095,0,l)
    return h
def options(h,r):
    n=(h>>68)&7 if (h>>71)&1==r else 0
    mask=(1<<n)-1
    col=lambda i:(h>>(12+7*i))&mask
    return n,[(a,b,s) for a,b in combinations(range(6+r),2) for s in SIG
              if col(a)^col(b)^col(7)==(mask if s>0 else 0)]
def readlink(l,v):
    if not l:return 0
    a,b,s=l
    return v[a]*v[b]*s
def choose(i,x,path,phase,h):
    d=(-1,-1,1,1)[phase]
    if path not in (C,T) or not x:return [(0,d),None]
    r=int(path==T)
    v=raw(h)
    parent=link(h,0) if r else None
    mid=readlink(parent,v)
    if r:v+=(mid,)
    l=link(h,r)
    p=readlink(l,v)*sign(x) if all(v) else 0
    return [(p,(2-i)*p if p and not phase%2 else d),(v,parent,l,options(h,r))]
def update(h,path,y,access):
    if path in (A,BPATH):
        q=6*int(path==BPATH)
        return (h&~(63<<q))|((((h>>q)&63)>>2 | (1+int(y>0))<<4)<<q)
    r=int(path==T)
    v,_,l,(n,_)=access
    if not all(v):return h
    if l:
        if readlink(l,v)==y:return h
        return replace_base(h,None) if not r else put(h&~((1<<72)-4096),1,None)
    if not n:h=(h&~((1<<72)-4096))|(r<<71)
    if n==7:return h
    for i,z in enumerate(v):
        if z>0:h|=1<<(12+7*i+n)
    if y>0:h|=1<<(61+n)
    h+=1<<68
    n,opts=options(h,r)
    if n==7 and len(opts)==1:h=put(h,r,opts[0])
    return h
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
        prior=H.get(i,0)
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
            c.check(i==j and (path in (C,T) or y))
        if x*y and not stop:
            H[i]=update(prior,path,x*y,commit[1])
        if path in (C,T):commit.append((options(H.get(i,0),int(path==T)),link(H.get(i,0),0),link(H.get(i,0),1)))
        c.check(0<=H.get(i,0)<2**88)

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
        for j,w,seq,tails in matrix['streams']:
            root,log=run(blank(),j,seq,0)
            seal=pickle.dumps(root)
            stream=oracle['visible'](log[-504:],len(seq)-504)
            if w%2:c.check(oracle['pairs'](previous,stream))
            else:previous,inputs=stream,[]
            idx.append(writeblock(f,[j,w,sha(seal),root[2],log]))
            for tail in tails:
                child,rows=run(clone(root,seal),j,tail[:-1],len(seq))
                frozen=pickle.dumps(child)
                when=len(seq)+len(tail)-1
                first=tail[-1][2][0]
                controls={}
                for arm in ('copy','withdraw','swap','remove','change','reload','missing','recover'):
                    trial=clone(child,frozen)
                    h=trial[2][j]
                    l=link(h,0)
                    kid=link(h,1)
                    if l and kid:
                        a,b,s=l
                        if arm=='withdraw':h=put(h,0,None)
                        if arm=='swap':h=put(h,0,(a^2,b^2,s))
                        if arm=='remove':h=replace_base(h,None)
                        if arm=='change':h=replace_base(h,(a,b,-s))
                        if arm=='reload':h=replace_base(replace_base(h,None),l)
                        if arm in ('missing','recover'):
                            mask=3<<(2*a)
                            lost=h&mask
                            h&=~mask
                            if arm=='recover':h|=lost
                    trial[2][j]=h
                    controls[arm]=[h,choose(j,first,T,when%4,h)]
                _,last=run(clone(child,frozen),j,tail[-1:],when,True)
                presented=[oracle['visible'](rows,len(seq)),last[0][:4]]
                if w%2:c.check(oracle['pairs'](inputs.pop(0),presented))
                else:inputs.append(presented)
                c.check(controls['copy'][1]==last[0][-1][:2])
                c.check(pickle.dumps(child)==frozen and pickle.dumps(root)==seal)
                idx.append(writeblock(f,[sha(seal),sha(frozen),rows,last[0],controls]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==264)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py','reference.py'})
    try:
        from runpy import run_path
        oracle=run_path(str(OUT/'reference.py'))
        streams=oracle['canon']([design(j,w,oracle) for j in KEYS for w in range(4)])
        count=3*sum(len(seq)+sum(map(len,tails)) for j,w,seq,tails in streams)
        matrix=dict(streams=streams,count=count,expected=oracle['canon']([oracle['flight'](node) for node in streams]))
        c.check(oracle['validate'](matrix))
        c.check(count<=LIMIT and len(streams)==8)
        save('matrix.json',matrix)
        restored=json.loads((OUT/'matrix.json').read_bytes())
        c.check(oracle['same'](matrix,restored) and oracle['validate'](restored))
        save('preflight.json',dict(typed=True,negative=4,lastPairs=256,plan=c.digest(OUT/'matrix.json')))
        paths=[OUT/'preflight.json',Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG30_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG29.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',OUT/'reference.py',Path('tests/research_merkmal08.py')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-30-EINMAL',task='fff1debe-3cef-4688-b91f-d2c38cfce1ba',design="deterministic",hashes=hashes))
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
        execute(restored)
        guard()
        save('measured.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,blocks=json.loads((OUT/'blocks.json').read_bytes()),rows=c.digest(OUT/'rows.gz')))
        guard()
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
