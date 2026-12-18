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
OUT=Path('docs/schluss28')
LIMIT=13920
ARMS=('gain','Y','Z','blind','switch','uncertainty','table')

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

KEYS=list(product((1,3),((0,-1),(0,1),(1,-1),(1,1),(2,1))))
CASES=list(product(SIG,SIG,(0,1),(0,1)))
idle=(.1,'XY',(0,0))
def late(world,e,a):
    h,b=world
    return a if h in (e,2) else b
def training(j,world):
    seq=[]
    for e,path in enumerate(('XY','XZ')):
        for a in ((-world[1],world[1]) if e else (1,-1)):
            for level,p in ((.075,a),(.125,late(world,e,a))):
                seq.append((level,'XY',(0,0)))
                while len(seq)%4!=j:seq.append(idle)
                seq.append((.1,path,(1,p)))
                seq.extend([idle]*3)
                seq.append((.1,path,(-1,-p)))
    c.check(len(seq)<=80 and len(seq)%2==0)
    return seq
def tail(case):
    a,b,m,n=case
    return [(.075,'XY',(0,0)),idle,(.1,'choice',(1,a*m,b*n)),(.125,'XY',(0,0))]
def receptor(j,vals):
    used=[]
    def get(i,d):
        c.check((not used and d==0) or (used==[(i,0)] and d in SIG))
        used.append((i,d))
        return vals[{0:0,-1:1,1:2}[d]]/256 if i==j else 0.
    return get,used
def pulse(H,value):
    if value==.075:
        H['stage']=0
        H['now']={}
    if value==.125:H['stage']=1
def learn(H,i,e,p):
    if H['stage']==0:H['now'][i,e]=p
    elif (i,e) in H['now']:
        key=i,e,H['now'][i,e]
        c.check(H.get(key,p)==p)
        H[key]=p
def options(H,i,e):
    return [pair for pair in ((-1,1),(-1,-1),(1,1))
            if all(H.get((i,e,x),v)==v for x,v in zip(SIG,pair))]
def choices(H,i):
    # Number of variable output bits resolved for a known transition.
    gain=[int(options(H,i,e)==[(-1,1)]) for e in range(2)]
    variable=[int(H.get((i,e,-1),0)*H.get((i,e,1),0)<0) for e in range(2)]
    return [int(gain[1]>gain[0]),0,1,None,H.get((i,'next'),0),0,int(variable[1]>variable[0])]
def choose(i,x,path,phase,H,arm):
    d=(-1,-1,1,1)[phase]
    if path=='choice':
        c.check(phase%2==0)
        return [(0,2*arm-1),choices(H,i)]
    if path!='YZ':return [(0,d)]
    def possible(e):
        now=H['now'].get((i,e))
        return {v for pair in options(H,i,e) for a,v in zip(SIG,pair) if now is None or a==now}
    products={a*b for a in possible(0) for b in possible(1)}
    p=sign(x)*next(iter(products)) if len(products)==1 else 0
    return [(p,(2-i)*p if p and not phase%2 else d)]
def run(state,arm,j,seq,startk):
    snap,trace,H=state
    rows=[]
    for k,(level,path,vals) in enumerate(seq,startk):
        c.check(not tapped)
        post,plan,delta,tick,scores=hint(snap,k,level)
        c.check(len(tapped)==1)
        value=tapped.pop()
        c.near(value-level)
        pulse(H,value)
        i=c.f.indices[plan.selected]
        local=post[2][plan.selected][1:3]
        get,used=(receptor if path=='choice' else sensor)(j,vals)
        commit=[]
        ix=0
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                commit.extend(choose(i,x,path,plan.phase,H,arm))
                return x
            return get(i,commit[ix][1])
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        c.check(len(tapped)==1 and tapped.pop()==0.)
        p,d=commit[ix]
        x,y=[int(z*256) for z in values]
        c.check(used==[(i,0),(i,d)] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
        if path=='choice':
            e=(d+1)//2
            c.check(e==arm and (x,y)==((1,vals[1+e]) if i==j else (0,0)))
        else:
            c.check((x,y)==(vals[0] if i==j else 0,vals[1] if i==j and d==(2-j)*vals[1] else 0))
            e=edge(path)
        snap,g,f=advance(post,raw.state.field,e,delta,plan.selected,values if e>=0 else (sum(values),0.))
        c.check(bool(g)==bool(e>=0 and x*y))
        if x*y and e>=0:
            learn(H,i,e,x*y)
        if x and e>=0:H[i,'next']=e if y else 1-e
        trace=repr(H)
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
        for j,world in KEYS:
            seq=training(j,world)
            root,rows=run(blank(),None,j,seq,0)
            seal=pickle.dumps(root)
            idx.append(writeblock(f,[j,world,sha(seal),seq,rows]))
            for case in CASES:
                for arm in (0,1):
                    events=tail(case)
                    child,log=run(clone(root,seal),arm,j,events,len(seq))
                    frozen=pickle.dumps(child)
                    p=late(world,0,case[0])*late(world,1,case[1])
                    ends=[]
                    for x in SIG:
                        _,last=run(clone(child,frozen),None,j,[(.1,'YZ',(x,x*p))],len(seq)+len(events))
                        ends.append(last[0])
                        c.check(pickle.dumps(child)==frozen)
                        guard()
                    c.check(pickle.dumps(root)==seal)
                    idx.append(writeblock(f,[j,world,case,arm,sha(seal),sha(frozen),events,log,p,ends]))
                    guard()
    c.check(c.count==matrix['count'] and len(idx)==330)
    save('blocks.json',idx)
    with gzip.open(OUT/'rows.gz','rb') as f:
        it=iter(idx)
        def read():
            b=next(f)
            c.check(sha(b[:-1])==next(it))
            guard()
            return json.loads(b)
        for j,world in KEYS:
            i,w,h,seq,rows=read()
            c.check(i==j and tuple(w)==world and pack(seq)==pack(training(j,world)) and len(seq)==len(rows))
            for case in CASES:
                pair=[]
                for arm in (0,1):
                    i,w,key,a,parent,_,events,log,p,ends=read()
                    c.check((i,tuple(w),tuple(key),a,parent)==(j,world,case,arm,h))
                    c.check(pack(events)==pack(tail(case)) and len(log)==4 and len(ends)==2)
                    c.check(p==late(world,0,case[0])*late(world,1,case[1]))
                    pair.append((log[:2],log[2][:4],log[2][-1][1]))
                c.check(pair[0]==pair[1])
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        count=3*sum(len(training(j,w))+32*6 for j,w in KEYS)
        matrix=dict(cases=CASES,keys=KEYS,tests=SIG,arms=ARMS,count=count)
        c.check(len(set(CASES))==16 and len(KEYS)==10 and count<=LIMIT)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS28_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS27.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS24.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-28-EINMAL',task='06167b1b-b02a-4750-9193-b93de756f1c3',design="deterministic",hashes=hashes))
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
