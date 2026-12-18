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
OUT=Path('docs/merkmal23')
LIMIT=34560
ARMS=('link','warn','timed','last')
def guard():
    c.check(c.count<=LIMIT and clock()-start<115 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+1048576<=16777216 and shutil.disk_usage(OUT).free>n+1048576)
def pack(x):return json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def save(name,obj):
    data=pack(obj)
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))
    c.check((OUT/name).read_bytes()==data)

def scene(key):
    j,e,a,b,m,world=key
    for k in range(-j,28):
        old=(a,b)
        r=list(old)
        if (world=='change' and k>=5) or (world=='exception' and k==9):r[e]*=-1
        if k in (11,17,21,25):
            yield ('YZ' if e==int(k in (17,25)) else 'ZY'),(m,m*r[0]*r[1])
            continue
        i=1-e if k in (3,12,15,24) else e
        path=('XY','XZ')[i]
        if k in (1,3,4):
            y=1 if k==1 else -1
            x=y*old[i]
        elif k<=0 or k==8:
            x,y=int(k==0),0
        else:
            x=-m if k in (7,20) else m
            y=0 if k in (5,7) and world!='change' else x*r[i]
        yield path,(x,y)

def choose(method,i,x,path,mem,phase,t,level):
    p,d=decide('link',i,x,path,mem,phase)
    eligible=bool(edge(path)>=0 and x and p and phase%2==0)
    flip=eligible and ((method in ('warn','last') and level==2) or (method=='timed' and t==13+i))
    return p,-d if flip else d,eligible,flip

def armrun(arm,j,seq):
    snap=(c.f.start,(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},())
    method=arm
    arm='last' if method=='last' else 'link'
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
                commit.append(choose(method,i,x,path,mem,plan.phase,k,level))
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
        if method in ('warn','last') and e>=0:
            if flip or g:warn[idx0]=0
            elif eligible and y==0:warn[idx0]=min(2,level+1)
        c.check(all(w in (0,1,2) for w in warn.values()))
        after=memory(arm,snap[2],h,target)
        rows.append((i,x,p,d,y,g,pre,after,snap[2][target],f[target],scores,level,flip,warn.get(idx0,0),tuple(v.activation for v in post[0].field.layer.neurons)))
    return rows


def audit(key,arm,seq,rows):
    j,e,a,b,m,world=key
    r=(a,b)[e];f=(a,b)[1-e]
    state={}
    for t,(row,(path,vals)) in enumerate(zip(rows,seq,strict=True)):
        i,x,p,d,y,g,pre,after,L,free,scores,u,flip,v,fast=row
        c.check(i==(t%4 if t%2 else 1+2*int(scores[1]>scores[0])))
        q=edge(path)
        idx=i,q
        c.check(state.get(idx,0)==u)
        valid=bool(q>=0 and x and p and not t%2)
        expected=valid and ((arm=='timed' and t-i==13) or (arm in ('warn','last') and u==2))
        default=(-1,-1,1,1)[t%4] if not p or t%2 else p*(2-i)
        c.check(expected==flip and d==default*(-1 if flip else 1))
        if arm in ('last','warn') and q>=0:
            state[idx]=0 if g or expected else min(2,u+int(valid and not y))
        c.check(state.get(idx,0)==v and bool(g)==bool(x*y and q>=0))
    R=dict(enumerate(rows,-j))
    goal=-r if world=='change' else r
    def first(lo,fn):return next((k for k in range(lo,28) if fn(k)),None)
    def hit(k):return int(bool(R[k][4]))
    def E(k):return edge(seq[k+j][0])==e
    def real(k):return E(k) and R[k][1]*R[k][4]==goal
    search=first(5,lambda k:(k+j)%2 and real(k))
    stop=search if search is not None else 28
    wrong=[k for k in range(9,28) if R[k][7][e]*goal<=0]
    return dict(prefix=all(R[k][5]>0 for k in (1,3,4)) and all(R[k][1] and not R[k][4] and R[k][2] for k in (5,7)),
        tests=[k for k,row in R.items() if row[12]],search=search,first=first(5,real),
        oriented=first(5,lambda k:R[k][7][e]*goal>0),before=sum(real(k) for k in range(5,stop)),
        beforeI=sum(hit(k) for k in range(5,stop) if edge(seq[k+j][0])<0),
        beforeD=sum(hit(k) for k in range(5,stop) if E(k)),wrong=wrong,
        restored=first(wrong[0]+1,lambda k:R[k][7][e]*goal>0) if wrong else None,
        confirm=first(10,real),retained=all(R[k][7][1-e]*f>0 for k in range(4,28)),
        hits=[hit(k) for k in range(28)],total=sum(hit(k) for k in R))

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        cases=[(key,tuple(scene(key))) for key in product((1,3),(0,1),(-1,1),(-1,1),(-1,1),('change','stable','exception'))]
        c.check(len(dict(cases))==96 and sum(len(seq)*12 for key,seq in cases)==LIMIT)
        save('matrix.json',cases)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/MERKMAL23_ENTSCHEIDUNG.txt'),Path('docs/merkmal22/README.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-MERKMALSVERKNUEPFUNG-23-EINMAL',task='70c4f3e2-6dc5-4827-a641-b92a20119f72',hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,115)
        base.prepare,receive,base.passive,_=base.measured_loop(Counter(),True,True)
        summaries=[]
        shared={}
        with (OUT/'rows.gz').open('xb',buffering=0) as file:
            for n,(key,seq) in enumerate(cases):
                j=key[0]
                for arm in ARMS:
                    rows=armrun(arm,j,seq)
                    guard()
                    mark=hashlib.sha256(pack([rows[:9+j],rows[9+j][:4],rows[9+j][6],rows[9+j][10:13],rows[9+j][14]])).hexdigest()
                    c.check(shared.setdefault((key[:-1],arm),mark)==mark)
                    summaries.append((n,arm,mark,audit(key,arm,seq,rows)))
                    blob=gzip.compress(pack([n,arm,rows])+b'\n',compresslevel=2,mtime=0)
                    space(len(blob))
                    c.check(file.write(blob)==len(blob))
                    guard()
        c.check(c.count==LIMIT and len(shared)==128 and len(summaries)==384)
        with gzip.open(OUT/'rows.gz','rt') as file:
            for n,arm,mark,report in summaries:
                idx,name,rows=json.loads(next(file))
                c.check(idx==n and name==arm and audit(cases[n][0],arm,cases[n][1],rows)==report)
                guard()
            c.check(next(file,None) is None)
        save('analysis.json',summaries)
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
