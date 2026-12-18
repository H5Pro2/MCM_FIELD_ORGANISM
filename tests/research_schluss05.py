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
OUT=Path('docs/schluss05')
LIMIT=860160
ARMS=('link','last','major','search')
def guard():
    c.check(c.count<=LIMIT and clock()-start<1490 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+4194304<=67108864 and shutil.disk_usage(OUT).free>n+4194304)
def pack(x):return json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def save(name,obj):
    data=pack(obj)
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))
    c.check((OUT/name).read_bytes()==data)

DOMAIN='SCH-FOLLOW04-v1'
def generate(key):
    cell,j,a,b,n=key
    for k in range(320):
        def draw(label,d):return base.draw(DOMAIN,key,k,label,d)
        v=draw('joint',20)
        ix=sum(v>=t for t in {'A':(14,14,14),'B':(8,14,20),'N':(9,14,19)}[cell])
        yield base.event(base.paths6[draw('path',6)],1-2*draw('X',2),(a,b),
                         (bool(ix&2),bool(ix&1)),(draw('first',10)==0,draw('second',4)==0),False)

def choose(method,i,x,path,mem,phase,L):
    p,d=decide('link',i,x,path,mem,phase)
    if edge(path)>=0 or not x:return p,d
    last,major,search,M=L
    v={'link':0,'last':last,'major':major,'search':search}[method]
    if v:
        p=sign(x)*sign(v)
        if phase%2==0:d=(2-i)*p
    return p,d

def record(L,i,x,d,y,k):
    q=x*(2-i)*d
    c.check(q in (-1,1) and (not y or x*y==q))
    if y:
        L[0]=q
        L[1]+=q
        if k%2:
            L[2]+=q
            L[3]+=1

def armrun(method,j,seq):
    snap=(c.f.start,(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},())
    arm='link'
    stats={i:[0]*4 for i in range(4)}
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
        L=stats[i]
        commit=[]
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                for name in (ARMS if method=='link' else (method,)):
                    commit.append(choose(name,i,x,path,mem,plan.phase,L))
                return x
            return get(i,commit[0][1])
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        p,d=commit[0]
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
        rows.append((i,x,p,d,y,g,pre,memory(arm,snap[2],h,target),snap[2][target],f[target],scores,tuple(L),commit))
        if e<0 and x:record(L,i,x,d,y,k)
    return rows

def verify(method,j,seq,rows):
    logs={1:[],3:[]}
    c.check(len(rows)==320)
    for k,(evt,row) in enumerate(zip(seq,rows,strict=True)):
        path,(u,v),ab,noise,sw=evt
        i,x,p,d,y,g,pre,post,L,f,scores,stats,commit=row
        e=edge(path)
        c.check(i==(k%4 if k%2 else 1+2*int(scores[1]>scores[0])))
        c.check(x==(u if i==j else 0) and y==(v if i==j and d==(2-i)*v else 0))
        c.check(bool(g)==bool(x*y and e>=0) and [p,d]==list(commit[0]))
        h=logs[i]
        hits=[q for q,ok,s in h if ok]
        n=sum(q==1 for q,ok,s in h)
        m=len(h)-n
        a=hits.count(1);b=hits.count(-1)
        last=hits[-1] if hits else 0
        search=sum(q for q,ok,s in h if ok and s)
        c.check(list(stats)==[last,a-b,search,sum(ok and s for q,ok,s in h)])
        for name,(pr,slot) in zip(ARMS if method=='link' else (method,),commit,strict=True):
            z=dict(link=0,last=last,major=a-b,search=search)[name]
            expect=x*sign(pre[e] if e>=0 else z or pre[0]*pre[1])
            c.check(pr==expect and slot==((-1 if k%4<2 else 1) if k%2 or not pr else (2-i)*pr))
        if e<0 and x:h.append((x*d*(2-i),bool(y),k%2))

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
        for key in matrix:
            seq=tuple(generate(key))
            digest=hashlib.sha256(pack(seq)).hexdigest()
            c.check(digest not in seen)
            seen.add(digest)
            index.append(writeblock(f,[key,digest,seq]))
            for arm in ARMS:
                before=c.count
                rows=armrun(arm,key[1],seq)
                guard()
                c.check(c.count-before==960 and hashlib.sha256(pack(seq)).hexdigest()==digest)
                verify(arm,key[1],seq,rows)
                index.append(writeblock(f,[key,arm,rows]))
                guard()
            if len(seen)%16==0:print(len(seen),c.count,clock()-start,flush=True)
    c.check(len(seen)==224 and len(index)==1120 and c.count==LIMIT)
    save('blocks.json',index)
    with gzip.open(OUT/'rows.gz','rb') as f:
        def read():
            data=next(f)
            c.check(hashlib.sha256(data[:-1]).hexdigest()==next(it))
            return json.loads(data)
        it=iter(index)
        for key in matrix:
            label,digest,seq=read()
            c.check(tuple(label)==key and hashlib.sha256(pack(seq)).hexdigest()==digest)
            for arm in ARMS:
                label,name,rows=read()
                c.check(tuple(label)==key and name==arm)
                verify(arm,key[1],seq,rows)
                guard()
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        matrix=[key+(n,) for key in product('ABN',(1,3),(-1,1),(-1,1)) for n in range(20 if key[0]=='B' else 4)]
        c.check(len(set(matrix))==len(matrix)==224 and len(set(ARMS))==4)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS05_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS04.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS02.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-05-EINMAL',task='7e67f5b7-55f9-4e51-9b24-753227d39f25',domain=DOMAIN,hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,1490)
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
