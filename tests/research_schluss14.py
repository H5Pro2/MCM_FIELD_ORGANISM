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
OUT=Path('docs/schluss14')
LIMIT=211968
ARMS=('select','hold','reset','last','UV','invert','explicit')

def guard():
    c.check(c.count<=LIMIT and clock()-start<410 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+2097152<=25165824 and shutil.disk_usage(OUT).free>n+2097152)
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

T=[3,5,9,6,10,12]
TARGET=[m+16 for m in T]
ALL=[m for m in BASIS if m.bit_count()==2]
CASES=list(product((0,1),T+['error','gap']))
TEST=list(product(TARGET,SIG))
def diag(key,e,case):
    j=key[0]
    old=law(15,*key[1:])[e]
    seq=block(15,('XY','XZ')[e],(old,0 if case=='gap' else -1),8+j,0)
    for w in (14,13,11):
        for x in (1,-1):
            y=x*law(w,*key[1:])[e]*pol(isinstance(case,int) and w&case==case)
            seq+=block(w,('XY','XZ')[e],(x,y),8+j,int(x<0))
    return seq
def testseq(key,case,w,u):
    y=u*math.prod(law(w,*key[1:]))*pol(isinstance(case,int) and w&case==case)
    return block(w,'YZ' if u>0 else 'ZY',(u,y),10,int(u<0))
def effect(w):
    return sum(1<<n for n,m in enumerate(ALL) if w&m==m)
def observe(H,i,w,e,v):
    A=H.setdefault((i,e,'basis'),{})
    row,bit=reduce_row(w,A)
    r=bit^int(v<0)
    H[i,e,'last']=v
    H[i,'uv']=[k for k in H.get((i,'uv'),list(product('UV',(0,1),(0,1)))) if law(w,*k)[e]==v]
    if row:
        A[row.bit_length()-1]=row,r
        return
    if not H.get((i,'conflict')):
        if not r:return
        H[i,'conflict']=e+1
        H[i,'old']=copy.deepcopy(H)
        H[i,'cand']=[0]+[m for m in ALL if w&m==m]
        mask=1024|effect(w)
    else:
        if e+1!=H[i,'conflict']:return
        H[i,'cand']=[m for m in H[i,'cand'] if bool(m and w&m==m)==bool(r)]
        mask=H[i,'mask'] & (effect(w) if r else ~effect(w))
    H[i,'mask']=mask
    c.check(set(H[i,'cand'])=={m for n,m in enumerate(ALL+[0]) if mask>>n&1})
    H[i,'packed']=mask|(e<<11)|(4096 if mask.bit_count()!=1 else 0)
    if mask.bit_count()==1:
        if mask!=1024:
            col=BASIS.index(ALL[mask.bit_length()-1])
            for pivot,(q,b) in A.items():A[pivot]=q,b^((q>>col)&1)
        H[i,'done']=True
def views(H,i,w):
    old=readquad(H.get((i,'old'),H),i,w)
    conflict=bool(H.get((i,'conflict')))
    z=readquad(H,i,w)
    if conflict and not H.get((i,'done')):
        mask=H[i,'mask']
        z=0 if not mask or (mask&effect(w) and mask&~effect(w)) else old*pol(bool(mask&effect(w)))
    poss={old*pol(bool(m and w&m==m)) for m in H.get((i,'cand'),[0])}
    explicit=next(iter(poss)) if len(poss)==1 else 0
    c.check(z==explicit)
    uv={math.prod(law(w,*k)) for k in H.get((i,'uv'),[])}
    return [z,old,0 if conflict else old,H.get((i,0,'last'),0)*H.get((i,1,'last'),0),
            next(iter(uv)) if len(uv)==1 else 0,-old if conflict else old,explicit]
def choose(i,x,path,phase,local,trace,H):
    if edge(path)>=0:return [decide('link',i,x,path,local,phase)]
    result=[]
    for z in views(H,i,trace[1]):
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
        ix=0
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
        if x*y and e>=0 and not H.get((i,"done")):observe(H,i,now,e,x*y)
        if x*y and e>=0:H[i,e,"last"]=x*y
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
def snapshot(H,j):
    return [H.get((j,'packed')),H.get((j,'cand')),H.get((j,'done'),False),
            [views(H,j,w) for w in TARGET+[17]],
            [sorted(H.get((j,e,'basis'),{}).items()) for e in (0,1)]]
def execute(matrix):
    index=[]
    with (OUT/'rows.gz').open('x+b',buffering=0) as f:
        for key in KEYS:
            j=key[0]
            seq=sum((train(key,n) for n in (14,15,16)),[])
            state,rows=run(blank(),'select',j,seq,0)
            seal=pickle.dumps(state)
            index.append(writeblock(f,[key,sha(seal),seq,rows,snapshot(state[2],j)]))
            for e,case in CASES:
                child=clone(state,seal)
                seq=diag(key,e,case)
                logs=[]
                for l in range(0,84,12):
                    before=snapshot(child[2],j)
                    child,log=run(child,'select',j,seq[l:l+12],768+l)
                    logs.append((before,log))
                frozen=pickle.dumps(child)
                index.append(writeblock(f,[key,e,case,sha(seal),sha(frozen),seq,logs,snapshot(child[2],j)]))
                for w,u in TEST:
                    seq=testseq(key,case,w,u)
                    end,log=run(clone(child,frozen),'select',j,seq,852)
                    c.check(end[2]==child[2] and pickle.dumps(child)==frozen)
                    index.append(writeblock(f,[key,e,case,sha(frozen),w,u,seq,log]))
                    guard()
                c.check(pickle.dumps(state)==seal)
                guard()
            print(key,c.count,clock()-start,flush=True)
    c.check(c.count==LIMIT and len(index)==16*209)
    save('blocks.json',index)
    with gzip.open(OUT/'rows.gz','rb') as f:
        it=iter(index)
        def read():
            data=next(f)
            c.check(sha(data[:-1])==next(it))
            guard()
            return json.loads(data)
        for key in KEYS:
            k,h,seq,rows,_=read()
            c.check(tuple(k)==key and len(seq)==len(rows)==768 and pack(seq)==pack(sum((train(key,n) for n in (14,15,16)),[])))
            for e,a in CASES:
                k,b,d,r,t,seq,logs,_=read()
                c.check((tuple(k),b,d,r)==(key,e,a,h) and pack(seq)==pack(diag(key,e,a)) and len(logs)==7)
                for w,u in TEST:
                    k,b,d,r,m,v,seq,log=read()
                    c.check((tuple(k),b,d,r,m,v)==(key,e,a,t,w,u) and pack(seq)==pack(testseq(key,a,w,u)) and len(log)==12)
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        matrix=dict(keys=KEYS,cases=CASES,tests=TEST,training=[BASIS,FORDER],arms=ARMS)
        c.check(len(set(KEYS))==len(set(CASES))==16 and len(set(TEST))==12)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS14_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS13.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS11.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-14-EINMAL',task='82f1e258-8d38-4975-ab99-4192820782c3',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,410)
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
