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
OUT=Path('docs/schluss12')
LIMIT=331776
ARMS=('table','prod','cond','quad')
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
from itertools import combinations,permutations
PERM=list(permutations(range(5),4))
WORDS=[sum(1<<j for j in sub) for n in range(6) for sub in combinations(range(5),n)]
BASIS=WORDS[:16]
FORDER=[w for w in BASIS if w not in (6,12)]+[6,12]
NEW=WORDS[16:]
KEYS=list(product((1,3),'UV',(0,1),(0,1)))
def probes(n):
    words={14:[21,7],15:[],16:[0,6]+NEW}[n]
    return list(product(words,SIG,('YZ','ZY')))
def pol(bit):return 1-2*bit
def law(w,s,a,b):
    r,t,u,v,z=[(w>>i)&1 for i in range(5)]
    return pol(a^r^(u&(t if s=='U' else v))),pol(b^t^z)
def block(w,path,values,pos,form):
    times=((0,1,3,5,6),(0,2,3,4,6))[form]
    return [((.125 if w&(1<<times.index(t)) else .075) if t in times else .1,
             path if t==pos else 'XY',values if t==pos else (0,0)) for t in range(12)]
def train(key,n):
    j,s,a,b=key
    pairs=([(1,w) for w in BASIS]+[(0,w) for w in FORDER[:14]]) if n==14 else [(0,FORDER[n-1])]
    return [ev for e,w in pairs for x in (1,-1)
            for ev in block(w,('XY','XZ')[e],(x,x*law(w,s,a,b)[e]),8+j,int(x<0))]
def probe(key,test):
    w,u,path=test
    f,g=law(w,*key[1:])
    return block(w,path,(u,u*f*g),10,int((u==1)!=(path=='YZ')))
def track(state,value):
    acc,prev=state
    if value==.1:return state
    acc=acc+(int(value>.1),)
    return ((),sum(t<<i for i,t in enumerate(acc))) if len(acc)==5 else (acc,prev)
def reduce_row(w,basis):
    row=sum(1<<i for i,m in enumerate(BASIS) if w&m==m)
    bit=0
    while row:
        pivot=row.bit_length()-1
        if pivot not in basis:break
        q,r=basis[pivot]
        row^=q;bit^=r
    return row,bit
def readquad(H,i,w):
    out=1
    for e in (0,1):
        row,bit=reduce_row(w,H.get((i,e,'basis'),{}))
        if row:return 0
        out*=pol(bit)
    return out
def terms(w,p):
    r,t,u,v=[1 if w&(1<<j) else -1 for j in p]
    return r*(t if u==1 else v),t*v
def observe(H,i,w,e,v):
    c.check(w in BASIS and e in (0,1))
    A=H.setdefault((i,e,'basis'),{})
    row,bit=reduce_row(w,A)
    rhs=bit^int(v<0)
    if row:A[row.bit_length()-1]=row,rhs
    else:c.check(not rhs)
    H[i,e,w]=v
    H[i,e,'last']=v
    H[i,e,'prod']=v*(1 if w&(1<<e) else -1)
    H[i,e,'cond']=[v*terms(w,p)[e] for p in PERM]
    H[i,'family']=[k for k in H.get((i,'family'),list(product('UV',(0,1),(0,1)))) if law(w,*k)[e]==v]
    c.check(H[i,'family'] and read_edge(H,i,w,e)==v)
def read_edge(H,i,w,e):
    r,b=reduce_row(w,H[i,e,'basis'])
    return 0 if r else pol(b)
def choose(i,x,path,phase,local,trace,H):
    if edge(path)>=0:return [decide('link',i,x,path,local,phase)]*4
    w=trace[1]
    def pair(k):return H.get((i,0,k),0)*H.get((i,1,k),0)
    coef=[H.get((i,e,'cond'),[0]*120) for e in (0,1)]
    cond=[coef[0][j]*coef[1][j]*math.prod(terms(w,p)) for j,p in enumerate(PERM)]
    family={math.prod(law(w,*k)) for k in H.get((i,'family'),list(product('UV',(0,1),(0,1))))}
    signals=[pair(w),pair('prod')*pol((w&3).bit_count()%2),cond[0],readquad(H,i,w),
             0,pair('last'),next(iter(family)) if len(family)==1 else 0]+cond
    signals.extend(s*pol((m&w).bit_count()%2) for m in range(32) for s in SIG)
    result=[]
    for z in signals:
        p=sign(x)*z
        result.append((p,(-1,-1,1,1)[phase] if phase%2 or not p else (2-i)*p))
    return result
def run(state,arm,j,seq,startk):
    snap,trace,H=state
    rows=[]
    for k,(level,path,vals) in enumerate(seq,startk):
        c.check(not tapped)
        post,plan,delta,tick,scores=hint(snap,k,level)
        c.check(len(tapped)==1)
        value=tapped.pop()
        c.near(value-level)
        trace=track(trace,value)
        now=trace[1]
        i=c.f.indices[plan.selected]
        local=post[2][plan.selected][1:3]
        get,used=sensor(j,vals)
        commit=[]
        ix=ARMS.index(arm)
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                commit.extend(choose(i,x,path,plan.phase,local,trace,H))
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
        if x*y and e>=0:observe(H,i,now,e,x*y)
        rows.append((value,path,i,x,p,d,y,g,trace,local,scores,snap[2][plan.selected],f[plan.selected],commit))
    guard()
    return (snap,trace,H),rows
def blank():
    return ((copy.deepcopy(c.f.start),(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},()),((),None),{})
def sha(b):return hashlib.sha256(b).hexdigest()

def execute(matrix):
    index=[]
    with (OUT/'rows.gz').open('x+b',buffering=0) as f:
        for arm in ARMS:
            for key in KEYS:
                j=key[0]
                state=blank()
                startk=0
                for n in (14,15,16):
                    seq=train(key,n)
                    state,rows=run(state,arm,j,seq,startk)
                    startk+=len(seq)
                    c.check(startk==(16+n)*24)
                    seal=pickle.dumps(state)
                    ref=[arm,key,n,sha(seal)]
                    H=state[2]
                    diag=[len(H.get((j,e,'basis'),{})) for e in (0,1)]
                    diag.extend([[readquad(H,j,w) for w in NEW],H.get((j,'family'),[])])
                    index.append(writeblock(f,[ref,seq,rows,diag]))
                    for test in probes(n):
                        child=pickle.loads(seal)
                        c.check(child==state and child[0][0] is not state[0][0] and child[0][2] is not state[0][2] and child[0][3] is not state[0][3] and child[2] is not state[2])
                        seq=probe(key,test)
                        end,log=run(child,arm,j,seq,startk)
                        c.check(end[2]==state[2] and pickle.dumps(state)==seal)
                        index.append(writeblock(f,[ref,test,seq,log]))
                        guard()
            print(arm,c.count,clock()-start,flush=True)
    c.check(c.count==LIMIT and len(index)==64*83)
    save('blocks.json',index)
    with gzip.open(OUT/'rows.gz','rb') as f:
        it=iter(index)
        def read():
            data=next(f)
            c.check(sha(data[:-1])==next(it))
            return json.loads(data)
        for arm in ARMS:
            for key in KEYS:
                for n in (14,15,16):
                    ref,seq,rows,diag=read()
                    c.check(ref[:3]==[arm,list(key),n] and pack(seq)==pack(train(key,n)) and len(seq)==len(rows))
                    guard()
                    for test in probes(n):
                        ptr,label,seq,rows=read()
                        c.check(ptr==ref and tuple(label)==test and pack(seq)==pack(probe(key,test)) and len(rows)==len(seq))
                        guard()
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        matrix=dict(keys=KEYS,arms=ARMS,training=[BASIS,FORDER],new=NEW,tests={n:probes(n) for n in (14,15,16)})
        c.check(len(set(KEYS))==16 and len(set(ARMS))==4 and len(set(NEW))==16 and len(PERM)==120)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS12_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS11.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS01.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-12-EINMAL',task='91818f56-aaf9-4d1b-a88f-cdaf20b4f875',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,590)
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
