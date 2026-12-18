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
OUT=Path('docs/schluss20')
LIMIT=91368
ARMS='filter gate p q products change count pause rolling xor candidates'.split()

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
from itertools import combinations,permutations
PERM=list(permutations(range(5),4))
WORDS=[sum(1<<j for j in sub) for n in range(6) for sub in combinations(range(5),n)]
BASIS=WORDS[:16]
FORDER=[w for w in BASIS if w not in (6,12)]+[6,12]
NEW=WORDS[16:]
KEYS=[(j,'U',0,0) for j in (1,3)]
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

CASES=[(mode,r,m,k) for mode,rs in [('start',[0,1,3,4]),('noP',[0,1,3,4]),('noQ',[0,1,3,4]),('edit',[1,3]),('stable',[2])] for r,m,k in product(rs,range(2),range(2))]
GATE='000011000'
P=('000011111','000000011')
Q=('000010110','000001010')
def story(j,mode,r,m,k):
    seq=[]
    pulses=''
    idle=(.1,'XY',(0,0))
    def emit(n,w,offset,missing=False,terminal=False):
        nonlocal pulses
        for bit in ('01'*n)[:n-9]+w:
            if pulses:seq.extend([idle]*(1+len(pulses)%2))
            pulses+=bit
            seq.append((.125 if bit=='1' else .075,'XY',(0,0)))
            if len(pulses) in (3,(22 if mode in ('edit','stable') else 10)+7):seq.extend([idle]*16)
        latent=pulses
        if mode=='edit':
            latent=pulses[:1]+('0'+pulses[1:] if r==3 else pulses[2:])
        age=(len(latent)+(0 if mode in ('edit','stable') else r))%5
        c.check(age==(r+offset)%5 and latent[-9:]==pulses[-9:])
        word=int(latent[-9:][4-age:9-age][::-1],2)
        f,g=law(word,'U',0,0)
        if terminal:
            while len(seq)%2:seq.append(idle)
            return f*g
        while len(seq)%4!=j:seq.append(idle)
        seq.append((.1,'XZ',(1,0 if missing else g)))
        seq.extend([idle]*3)
        seq.append((.1,'XZ',(-1,0 if missing else -g)))
    if mode in ('edit','stable'):emit(12,GATE,0)
    emit(10,GATE,0)
    emit(10,P[m],10,mode=='noP')
    emit(11,Q[k],21,mode=='noQ')
    truth=emit(14,'100100000',35,terminal=True)
    c.check(len(seq)<240 and truth==pol(r in (1,2,4)))
    return seq,truth
def observe(H,i,w,e,v):
    A=H.setdefault((i,e,'basis'),{})
    row,bit=reduce_row(w,A)
    if row:A[row.bit_length()-1]=row,bit^int(v<0)
    else:c.check(bit==int(v<0))
def pulse(t,value):
    z,mask,ages,count,gap,pa,hist,resets=t
    if value==.1:return z,mask,ages,count,gap+1,pa,hist,resets
    z=(z+str(int(value>.1)))[-9:]
    return z,((mask<<1)&31)|(mask>>4),tuple((a+1)%5 for a in ages), (count+1)%5,0,(1 if gap>=2 else pa+1)%5,hist,resets
def word(z,a):return int(z[4-a:9-a][::-1],2)
def restrict(t,H,i,v):
    z,mask,ages,count,gap,pa,hist,resets=t
    if len(z)<9:return t
    def compatible(a):
        row,b=reduce_row(word(z,a),H.get((i,1,'basis'),{}))
        return row or pol(b)==v
    mask &= sum(1<<a for a in range(5) if compatible(a))
    ages=tuple(a for a in ages if compatible(a))
    c.check(mask==sum(1<<a for a in ages))
    if not mask:return '',31,tuple(range(5)),count,gap,pa,(),resets+1
    return z,mask,ages,count,gap,pa,hist+((z,v),),resets
def choose(i,x,path,phase,local,t,H):
    if edge(path)>=0:return [decide('link',i,x,path,local,phase)]
    z,mask,ages,count,gap,pa,hist,resets=t
    def R(a):return readquad(H,i,word(z,a)) if len(z)==9 else 0
    def agree(vals):return next(iter(vals)) if len(vals)==1 else 0
    active=agree({R(a) for a in range(5) if mask>>a&1})
    alt=agree({R(a) for a in ages})
    c.check(active==alt)
    h=dict(hist)
    p=next((v*pol(n) for n,w in enumerate(P) if (v:=h.get(w))),0)
    q=next((v*pol(n) for n,w in enumerate(Q) if (v:=h.get(w))),0)
    raw=[v for w,v in hist]
    signals=[active,h.get(GATE,0),p,q,math.prod(raw),raw[0]*raw[-1] if raw else 0,R(count),R(pa),R(0),p*q,alt]
    return [(sign(x)*v,(2-i)*sign(x)*v if x*v else (-1,-1,1,1)[phase]) for v in signals]
def run(state,arm,j,seq,startk):
    snap,trace,H=state
    rows=[]
    for k,(level,path,vals) in enumerate(seq,startk):
        c.check(not tapped)
        post,plan,delta,tick,scores=hint(snap,k,level)
        c.check(len(tapped)==1)
        value=tapped.pop()
        c.near(value-level)
        trace=track(trace,value) if arm=="train" else pulse(trace,value)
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
            if arm=='train':observe(H,i,now,e,x*y)
            else:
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
        for key in KEYS:
            j=key[0]
            seq=sum((train(key,n) for n in (14,15,16)),[])
            state,rows=run(blank(),'train',j,seq,0)
            seal=pickle.dumps(state)
            idx.append(writeblock(f,[key,sha(seal),seq,rows,[sorted(state[2].get((j,e,'basis'),{}).items()) for e in (0,1)]]))
            for case in CASES:
                seq,truth=story(j,*case)
                snap,_,H=clone(state,seal)
                cont=case[0] in ('edit','stable')
                t=('',1 if cont else 31,(0,) if cont else tuple(range(5)),0,0,0,(),0)
                child,log=run((snap,t,H),'filter',j,seq,768)
                frozen=pickle.dumps(child)
                c.check(child[2]==state[2] and pickle.dumps(state)==seal)
                ends=[]
                for x in SIG:
                    end,row=run(clone(child,frozen),'filter',j,[(.1,'YZ',(x,x*truth))],768+len(seq))
                    c.check(end[2]==state[2] and pickle.dumps(child)==frozen)
                    ends.append(row[0])
                    guard()
                idx.append(writeblock(f,[j,case,sha(seal),sha(frozen),seq,log,truth,ends]))
                guard()
            print(j,c.count,clock()-start,flush=True)
    c.check(c.count==matrix['count'] and len(idx)==122)
    save('blocks.json',idx)
    with gzip.open(OUT/'rows.gz','rb') as f:
        hashes=iter(idx)
        def read():
            b=next(f)
            c.check(sha(b[:-1])==next(hashes))
            guard()
            return json.loads(b)
        for key in KEYS:
            k,h,seq,log,_=read()
            c.check(tuple(k)==key and len(seq)==len(log)==768 and pack(seq)==pack(sum((train(key,n) for n in (14,15,16)),[])))
            for case in CASES:
                j,a,r,_,seq,log,truth,ends=read()
                c.check(j==key[0] and tuple(a)==case and r==h and pack([seq,truth])==pack(story(j,*case)) and len(seq)==len(log) and len(ends)==2)
        c.check(next(f,None) is None and next(hashes,None) is None)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        count=3*(1536+sum(len(story(key[0],*case)[0])+2 for key in KEYS for case in CASES))
        matrix=dict(keys=KEYS,cases=CASES,tests=SIG,training=[BASIS,FORDER],arms=ARMS,count=count)
        c.check(len(set(CASES))==60 and count<=LIMIT)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS20_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS19.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS11.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-20-EINMAL',task='75955f2f-cc77-4741-960e-d039f1fe769c',design="deterministic",hashes=hashes))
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
