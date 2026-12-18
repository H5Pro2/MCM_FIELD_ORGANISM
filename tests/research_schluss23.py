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
OUT=Path('docs/schluss23')
LIMIT=58464
ARMS='active signature changes divisibility rolling triple'.split()+[f'd{i}' for i in range(9)]

def guard():
    c.check(c.count<=LIMIT and clock()-start<235 and c.peak_working_set()<256*1024**2)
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

W=[['010011011','010011010','000011111','010011011'],
   ['101100110','100110110','101100110','101100110'],
   ['001011000']*4,['110100101','100101101','100100111','110101100'],
   ['011101011','011101011','001101111','011101011']]
E='011001011'
HYP=tuple((l,r,b) for l in (2,4,5) for r in range(l) for b in (0,1))
CORE=[('core',s,l,r,b,2 if s==0 and (l,r) in ((2,0),(4,0)) else 1)
      for s,pairs in enumerate([[(2,0),(4,0),(5,2),(5,3)],[(2,0),(4,0)],[(2,0),(5,2)],[(4,0),(5,3)]])
      for l,r in pairs for b in range(2)]
CASES=CORE+[(name,0,*h,1) for name,pair in [
 ('agree',[(2,0,0),(5,0,1)]),('phase',[(5,0,0),(5,4,0)]),
 ('split',[(4,2,0),(5,1,0)]),('empty',[(2,0,0),(4,1,0)])] for h in pair]
def pol(b):return 1-2*b
def story(j,case,flip):
    mode,s,l,r,b,_=case
    seq=[]
    idle=(.1,'XY',(0,0))
    n=0
    for a,z in enumerate([w[s] for w in W]+[E]):
        if a==5:
            cut=len(seq)
            if flip:z=''.join(str(1-int(v)) for v in z)
        for v in '010101'[:a+1]+z[::-1]:
            if n:seq.extend([idle]*(1+n%2))
            n+=1
            seq.append((.125 if v=='1' else .075,'XY',(0,0)))
            if n in (7,39):seq.extend([idle]*16)
        p=pol(int(z[l-1+(n+r)%l])^b)
        if a==5:
            while len(seq)%2:seq.append(idle)
            c.check(n==75 and cut<=252 and len(seq)-cut+1<=47)
            return seq[:cut],seq[cut:],p
        while len(seq)%4!=j:seq.append(idle)
        missing=mode=='empty' or (mode in ('agree','split') and a==0) or (mode=='phase' and a==4)
        seq.append((.1,'XZ',(1,0 if missing else p)))
        seq.extend([idle]*3)
        seq.append((.1,'XZ',(-1,0 if missing else -p)))
# Passive templates in hypothesis order, independent of active state
CODES=['11111 00001 10101 00110 01011 11000 10000 11011 01100 10111 10001',
'10101 00001 11111 00110 01011 11000 10010 11011 01100 10111 01001',
'01100 00001 10101 10110 01011 11001 10000 11011 11111 10111 10001',
'11111 00001 10111 00110 01011 11000 10010 11011 01100 10101 10001']
def pulse(t,value):
    z,ages,h=t
    if value==.1:return t
    return (str(int(value>.1))+z)[:9],tuple((l,(a+1)%l,b) for l,a,b in ages),h
def pred(z,h):
    l,a,b=h
    return pol(int(z[l-1+a])^b)
def restrict(t,H,i,v):
    z,ages,h=t
    return z,tuple(a for a in ages if pred(z,a)==v),h+((z,v),)
def choose(i,x,path,phase,local,t,H):
    if path!='XZ':return [(0,(-1,-1,1,1)[phase])]
    z,ages,h=t
    valid={pred(z,a) for a in ages}
    active=next(iter(valid)) if len(valid)==1 else 0
    signature=triple=0
    if len(h)==5:
        bits=''.join(str(int(v<0)) for w,v in h)
        tag=''.join(h[3][0][d] for d in (1,5,7))
        def lookup(idx):
            for m,code in enumerate(CODES[idx].split()):
                for b in range(2):
                    if bits==''.join(str(int(v)^b) for v in code):
                        return pol(int('11000101011'[m])^b^int(z[0]))
            return 0
        signature=lookup(0)
        if tag in ('100','010','001','110'):triple=lookup(('100','010','001','110').index(tag))
    last=h[-1][1] if h else 0
    fixed=[last*pol(int(z[d])^int(h[-1][0][d])) if h else 0 for d in range(9)]
    # All intervening gaps exceed maximum group length, so no divisor is excluded.
    signals=[active,signature,h[0][1]*last if h else 0,0,pol(int(z[0])),triple]+fixed
    return [(sign(x)*v,(-1,-1,1,1)[phase] if phase%2 or not x*v else (2-i)*sign(x)*v) for v in signals]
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
        if x*y and e>=0:
            c.check(e==1)
            trace=restrict(trace,H,i,x*y)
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
            for case in CASES:
                seq=story(j,case,0)[0]
                root,log=run((blank()[0],('',HYP,()),{}),'filter',j,seq,0)
                seal=pickle.dumps(root)
                branches=[]
                for flip in range(2):
                    pre,tail,p=story(j,case,flip)
                    c.check(pre==seq)
                    child,rows=run(clone(root,seal),'filter',j,tail,len(seq))
                    frozen=pickle.dumps(child)
                    ends=[]
                    for x in SIG:
                        _,end=run(clone(child,frozen),'filter',j,[(.1,'XZ',(x,x*p))],len(seq)+len(tail))
                        ends.append(end[0])
                        c.check(pickle.dumps(child)==frozen)
                        guard()
                    branches.append([flip,sha(frozen),tail,rows,p,ends])
                    c.check(pickle.dumps(root)==seal)
                    guard()
                idx.append(writeblock(f,[j,case,sha(seal),seq,log,branches]))
            print(j,c.count,clock()-start,flush=True)
    c.check(c.count==matrix['count'] and len(idx)==56)
    save('blocks.json',idx)
    with gzip.open(OUT/'rows.gz','rb') as f:
        it=iter(idx)
        for j,case in product((1,3),CASES):
            line=next(f)
            c.check(sha(line[:-1])==next(it))
            i,a,_,seq,rows,branches=json.loads(line)
            c.check(i==j and tuple(a)==case and len(seq)==len(rows) and len(branches)==2)
            for flip,(v,_,tail,log,p,ends) in enumerate(branches):
                c.check(v==flip and pack([seq,tail,p])==pack(story(j,case,flip)) and len(tail)==len(log) and len(ends)==2)
                guard()
        c.check(next(f,None) is None and next(it,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        count=3*sum(len(story(j,a,0)[0])+sum(len(story(j,a,v)[1])+2 for v in range(2)) for j,a in product((1,3),CASES))
        matrix=dict(cases=CASES,sites=[1,3],hyp=HYP,windows=W,tests=SIG,arms=ARMS,count=count)
        c.check(len(set(CASES))==28 and len(HYP)==22 and count<=LIMIT)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS23_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS22.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS21.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-23-EINMAL',task='2235046f-b488-4a3f-85e3-a2eed0f5f822',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,235)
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
