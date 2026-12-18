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
OUT=Path('docs/merkmal25')
LIMIT=368640
ARMS=('link','warn','rank')
def guard():
    c.check(c.count<=LIMIT and clock()-start<590 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+2097152<=33554432 and shutil.disk_usage(OUT).free>n+2097152)
def pack(x):return json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def save(name,obj):
    data=pack(obj)
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))
    c.check((OUT/name).read_bytes()==data)

DOMAIN='MV25-a0cb6bbf-v1'
def pairs():
    for key in product('SW',(1,3),(-1,1),(-1,1),('XY','XZ')):
        for n in (0,2):yield (key+(n,),key+(n+1,))

def choose(method,i,x,path,mem,phase,level,order,done,goal):
    p,d=decide('link',i,x,path,mem,phase)
    eligible=bool(edge(path)>=0 and x and p and phase%2==0)
    flip=eligible and not done and ((method=='warn' and level==2) or (method=='rank' and order+1==goal))
    return p,-d if flip else d,eligible,flip

def armrun(arm,j,seq,goal):
    snap=(c.f.start,(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},())
    method=arm
    arm='link'
    done=False
    order=0
    warn={}
    h={}
    target=c.f.ids[j]
    rows=[]
    for k,(path,vals,*_) in enumerate(seq):
        post,plan,delta,tick,scores=hint(snap,k,j)
        h={i:(q,total,x*B) for i,(q,total,x) in h.items()}
        i=c.f.indices[plan.selected]
        mem=memory(arm,post[2],h,plan.selected)
        pre=memory(arm,post[2],h,target)
        get,used=sensor(j,vals)
        idx0=i,edge(path)
        level=warn.get(idx0,0)
        commit=[]
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                commit.append(choose(method,i,x,path,mem,plan.phase,level,order,done,goal))
                return x
            return get(i,commit[0][1])
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        p,d,eligible,flip=commit[0]
        c.check(used==[(i,0),(i,d)] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
        x,y=[int(z*256) for z in values]
        c.check((x,y)==(vals[0] if i==j else 0,vals[1] if i==j and d==(2-j)*vals[1] else 0))
        e=edge(path)
        snap,g,f=advance(post,raw.state.field,e,delta,plan.selected,values if e>=0 else (sum(values),0.))
        h={idx:(q,total,v*B) for idx,(q,total,v) in h.items()}
        c.check(bool(g)==bool(e>=0 and x*y))
        if g:
            idx=plan.selected,e
            q,total,v=h.get(idx,((),0,0.))
            h[idx]=((q+((k,x*y),))[-4:],total+x*y,v+x*y)
        order+=int(eligible)
        if method=='warn' and not done and e>=0:
            if flip or g:warn[idx0]=0
            elif eligible and y==0:warn[idx0]=min(2,level+1)
        c.check(all(w in (0,1,2) for w in warn.values()))
        done=done or flip
        after=memory(arm,snap[2],h,target)
        rows.append((i,x,p,d,y,g,pre,after,snap[2][target],f[target],scores,level,flip,warn.get(idx0,0),order))
    return rows



def verify(method,j,seq,rows,goal):
    levels=Counter()
    rank=0
    time=None
    order=None
    c.check(len(rows)==320)
    for k,(evt,row) in enumerate(zip(seq,rows,strict=True)):
        path,(u,v),ab,noise,sw=evt
        i,x,p,d,y,g,pre,post,L,f,scores,prior,flip,after,r=row
        e=edge(path)
        key=i,e
        c.check(i==(k%4 if k%2 else 1+2*int(scores[1]>scores[0])))
        c.check(x==(u if i==j else 0) and y==(v if i==j and d==(2-i)*v else 0))
        c.check(p==x*sign(pre[e] if e>=0 else pre[0]*pre[1]) and bool(g)==bool(x*y and e>=0))
        valid=bool(not k%2 and e>=0 and x and p)
        rank+=int(valid)
        c.check(rank==r and levels[key]==prior)
        expected=valid and time is None and (method=='warn' and prior==2 or method=='rank' and rank==goal)
        normal=(-1,-1,1,1)[k%4] if k%2 or not p else (2-i)*p
        c.check(expected==flip and d==normal*(-1 if expected else 1))
        if method=='warn' and time is None and e>=0:
            levels[key]=0 if g or expected else min(2,prior+int(valid and not y))
        c.check(after==levels[key])
        if flip:time,order=k,rank
    return time,order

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

def execute(matrix):
    seen=set()
    index=[]
    with (OUT/'rows.gz').open('x+b',buffering=0) as f:
        for idx,pair in enumerate(matrix):
            worlds=[]
            for key in pair:
                seq=tuple(base.generate(DOMAIN,key,320))
                digest=hashlib.sha256(pack(seq)).hexdigest()
                c.check(digest not in seen)
                seen.add(digest)
                worlds.append(seq)
                index.append(writeblock(f,[key,digest,seq]))
            ranks=[None,None]
            for arm in ARMS:
                for side,key in enumerate(pair):
                    j=key[1]
                    seq=worlds[side]
                    goal=ranks[1-side] if arm=='rank' else None
                    before=c.count
                    rows=armrun(arm,j,seq,goal)
                    guard()
                    c.check(c.count-before==960)
                    t,order=verify(arm,j,seq,rows,goal)
                    if arm=='warn':ranks[side]=order
                    index.append(writeblock(f,[key,arm,goal,t,order,rows]))
                    guard()
            if idx%8==7:print(idx+1,c.count,clock()-start,c.peak_working_set(),f.tell(),flush=True)
    c.check(len(seen)==128 and len(index)==512 and c.count==LIMIT)
    save('blocks.json',index)
    with gzip.open(OUT/'rows.gz','rb') as f:
        def read():
            data=next(f)
            c.check(hashlib.sha256(data[:-1]).hexdigest()==next(it))
            return json.loads(data)
        it=iter(index)
        for pair in matrix:
            worlds=[]
            for key in pair:
                label,digest,seq=read()
                c.check(tuple(label)==key and hashlib.sha256(pack(seq)).hexdigest()==digest)
                worlds.append(seq)
            ranks=[None,None]
            refs={}
            for arm in ARMS:
                for side,key in enumerate(pair):
                    label,name,goal,t,order,rows=read()
                    c.check(tuple(label)==key and name==arm and goal==(ranks[1-side] if arm=='rank' else None))
                    c.check(verify(arm,key[1],worlds[side],rows,goal)==(t,order))
                    if arm=='link':refs[side]=rows
                    else:
                        if arm=='warn':ranks[side]=order
                        for k in range(t if t is not None else 320):c.check(rows[k][:11]==refs[side][k][:11])
                        if t is not None:
                            c.check(rows[t][:3]==refs[side][t][:3] and rows[t][3]==-refs[side][t][3])
                    guard()
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        matrix=list(pairs())
        c.check(len(matrix)==64 and len({key for pair in matrix for key in pair})==128)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/MERKMAL25_ENTSCHEIDUNG.txt'),Path('docs/merkmal24/README.txt'),Path('tests/research_merkmal23.py'),Path('docs/MERKMAL19_PLAN.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-MERKMALSVERKNUEPFUNG-25-EINMAL',task='a0cb6bbf-7f52-4391-87d3-3cf02ae46cd5',domain=DOMAIN,hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,590)
        base.prepare,receive,base.passive,_=base.measured_loop(Counter(),True,True)
        guard()
        execute(matrix)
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
