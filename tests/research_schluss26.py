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
OUT=Path('docs/schluss26')
LIMIT=16608
ARMS=('AA','AB','L')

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

W=['010011011','101100110','001011000','110100101','011101011']
G=tuple((l,r,b) for l in (2,4,5) for r in range(l) for b in range(2))
F=tuple((l,0,a) for l in (2,4) for a in range(2))
CASES=list(product(range(2),range(2),range(2),ARMS))
def pol(b):return 1-2*b
def story(j,v,m,n):
    seq=[]
    idle=(.1,'XY',(0,0))
    num=0
    def pulses(bits):
        nonlocal num
        for bit in bits:
            if num:seq.extend([idle]*(1+num%2))
            num+=1
            seq.append((.125 if bit=='1' else .075,'XY',(0,0)))
            if num in (7,39):seq.extend([idle]*16)
    def pair(phase,path,x,a,b):
        while len(seq)%4!=phase:seq.append(idle)
        seq.append((.1,path,(x,a)))
        seq.extend([idle]*3)
        seq.append((.1,path,(-x if phase%2 else x,b)))
    for index,z in enumerate(W):
        pulses('01010'[:index+1]+z[::-1])
        pair(j,'XZ',1,-1,1)
    pulses('0000')
    pair(j,'XY',1,1,-1)
    cut=len(seq)
    pulses('0000000100')
    pair(0,'XY',1,m*pol(v),n*pol(v))
    pulses('0'*17+'1000')
    while len(seq)%2:seq.append(idle)
    c.check(num==95 and cut<=272 and len(seq)-cut+2<=104)
    return seq[:cut],seq[cut:],pol(v)
def pulse(t,value):
    if value==.1:return t
    z,g,f=t
    def rotate(pool):return tuple((l,(a+1)%l,b) for l,a,b in pool)
    return (str(int(value>.1))+z)[:9],rotate(g),rotate(f)
def valueset(z,pool,e):
    return {pol(int(z[a+(l-1 if e else 0)])^b) for l,a,b in pool}
def choose(i,x,path,phase,local,t,H,arm):
    z,g,f=t
    d=(-1,-1,1,1)[phase]
    if not x or phase%2:return [(0,d)]
    if path=='YZ':
        cand={a*b for a in valueset(z,g,1) for b in valueset(z,f,0)}
        p=sign(x)*next(iter(cand)) if len(cand)==1 else 0
        return [(p,(2-i)*p if p else d)]
    cand=valueset(z,f,0)
    p=sign(x)*next(iter(cand)) if len(cand)==1 else 0
    last=H.get(i)
    if last:
        old,hit=last
        flip=arm=='AB' or (arm=='L' and not hit and len(cand)>1)
        d=-old if flip else old
    elif p and arm=='L':d=(2-i)*p
    return [(p,d)]
def restrict(t,e,v):
    z,g,f=t
    pool=g if e else f
    kept=tuple(h for h in pool if v in valueset(z,[h],e))
    return (z,kept,f) if e else (z,g,kept)
def run(state,arm,j,seq,startk):
    snap,trace,H=state
    rows=[]
    for k,(level,path,vals) in enumerate(seq,startk):
        c.check(not tapped)
        post,plan,delta,tick,scores=hint(snap,k,level)
        c.check(len(tapped)==1)
        value=tapped.pop()
        c.near(value-level)
        trace=pulse(trace,value)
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
                commit.extend(choose(i,x,path,plan.phase,local,trace,H,arm))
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
        if x*y and e>=0:
            trace=restrict(trace,e,x*y)
        if x and e==0 and not plan.phase%2:H[i]=(d,bool(y))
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
        for j in (1,3):
            seq=story(j,0,0,0)[0]
            root,rows=run((blank()[0],('',G,F),{}),'prefix',j,seq,0)
            seal=pickle.dumps(root)
            idx.append(writeblock(f,[j,sha(seal),seq,rows]))
            for v,m,n,arm in CASES:
                pre,tail,p=story(j,v,m,n)
                c.check(pre==seq)
                child,log=run(clone(root,seal),arm,j,tail,len(seq))
                frozen=pickle.dumps(child)
                ends=[]
                for x in SIG:
                    _,last=run(clone(child,frozen),arm,j,[(.1,'YZ',(x,x*p))],len(seq)+len(tail))
                    ends.append(last[0])
                    c.check(pickle.dumps(child)==frozen)
                    guard()
                c.check(pickle.dumps(root)==seal)
                idx.append(writeblock(f,[j,[v,m,n,arm],sha(seal),sha(frozen),sha(pickle.dumps(child[0])),tail,log,p,ends]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==50)
    save('blocks.json',idx)
    with gzip.open(OUT/'rows.gz','rb') as f:
        it=iter(idx)
        def read():
            b=next(f)
            c.check(sha(b[:-1])==next(it))
            guard()
            return json.loads(b)
        for j in (1,3):
            i,h,seq,rows=read()
            c.check(i==j and len(seq)==len(rows))
            for case in CASES:
                i,key,parent,_,_,tail,log,p,ends=read()
                c.check(i==j and tuple(key)==case and parent==h and len(tail)==len(log) and len(ends)==2)
                c.check(pack([seq,tail,p])==pack(story(j,*case[:3])))
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        count=3*sum(len(story(j,0,0,0)[0])+sum(len(story(j,*case[:3])[1])+2 for case in CASES) for j in (1,3))
        matrix=dict(cases=CASES,sites=[1,3],G=G,F=F,windows=W,tests=SIG,arms=ARMS,count=count)
        c.check(len(set(CASES))==24 and count<=LIMIT)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS26_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS25.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS24.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-26-EINMAL',task='177dbc3e-ed4c-425c-b231-18473d553a3f',design="deterministic",hashes=hashes))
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
