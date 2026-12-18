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
OUT=Path('docs/schluss09')
LIMIT=129024
ARMS=('link','fresh','last','trace','lag','direct')
def guard():
    c.check(c.count<=LIMIT and clock()-start<350 and c.peak_working_set()<256*1024**2)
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
PAT=list(product(SIG,repeat=2))
BR=('normal','false','change')
def block(pattern,path,vals,pos):
    return [((.1+.025*pattern[t] if t<2 else .1),path if t==pos else 'XY',vals if t==pos else (0,0)) for t in range(8)]
def train(j,a,b):
    return [ev for x in (1,-1) for e,path in enumerate(('XY','XZ')) for pat in PAT
            for ev in block(pat,path,(x,x*(a,b)[e]*pat[e]),4+j)]
def test(j,a,b,r,u,path,mode):
    seq=[]
    for n in range(4 if mode=='normal' else 1):
        l,h=PAT[(r+n)%4]
        displayed=l if mode=='normal' else -l
        rel=a*b*h*(displayed if mode=='change' else l)
        seq.extend(block((displayed,h),path,(u,u*rel),4))
    return seq
def track(state,value):
    pending,now,old=state
    z=sign(value-.1)
    if not z:return (0,now,old)
    if pending:return (0,(pending,z),now)
    return (z,now,old)
def choose(i,x,path,phase,local,trace,H):
    _,now,old=trace
    def at(t,e):return H.get((i,t,e),0)
    def both(t):return at(t,0)*at(t,1)
    e=edge(path)
    if e>=0:
        return [decide('link',i,x,path,local,phase)]*9
    choices=[]
    for z in (local[0]*local[1],0,both(None),both(now),both(old),at(now,-1),
              at(now[0],0)*at(now[1],1),at('coef',0)*at('coef',1)*now[0]*now[1],now[0]*now[1]):
        p=sign(x)*sign(z)
        choices.append((p,(-1,-1,1,1)[phase] if phase%2 or not p else (2-i)*p))
    return choices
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
        if x*y:
            H[i,now,e]=x*y
            if e>=0:
                H[i,None,e]=H[i,now[e],e]=x*y
                H[i,'coef',e]=x*y*now[e]
        rows.append((value,path,i,x,p,d,y,g,trace,local,scores,snap[2][plan.selected],f[plan.selected],commit))
    guard()
    return (snap,trace,H),rows
def blank():
    return ((copy.deepcopy(c.f.start),(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},()),(0,None,None),{})
def sha(b):return hashlib.sha256(b).hexdigest()
def execute(matrix):
    index=[]
    with (OUT/'rows.gz').open('x+b',buffering=0) as f:
        for arm in ARMS:
            for j,a,b in product((1,3),SIG,SIG):
                prefix=train(j,a,b)
                state,rows=run(blank(),arm,j,prefix,0)
                seal=pickle.dumps(state)
                ref=[arm,j,a,b,sha(pack(prefix)),sha(seal)]
                index.append(writeblock(f,[ref,prefix,rows]))
                for key in matrix:
                    if key[:3]!=(j,a,b):continue
                    c.check(sha(pack(train(*key[:3])))==ref[4])
                    for mode in BR:
                        child=pickle.loads(seal)
                        c.check(child==state and child[0][0] is not state[0][0] and child[0][2] is not state[0][2] and child[0][3] is not state[0][3] and child[2] is not state[2])
                        seq=test(*key,mode)
                        end,log=run(child,arm,j,seq,128)
                        c.check(pickle.dumps(state)==seal)
                        if mode=='false':prior=log[:4],log[4][:6],log[4][-1]
                        if mode=='change':c.check(prior==(log[:4],log[4][:6],log[4][-1]))
                        index.append(writeblock(f,[ref,key,mode,seq,log]))
                        guard()
            print(arm,c.count,clock()-start,flush=True)
    c.check(c.count==LIMIT and len(index)==2352)
    save('blocks.json',index)
    with gzip.open(OUT/'rows.gz','rb') as f:
        it=iter(index)
        def read():
            data=next(f)
            c.check(sha(data[:-1])==next(it))
            return json.loads(data)
        for arm in ARMS:
            for j,a,b in product((1,3),SIG,SIG):
                ref,seq,rows=read()
                c.check(ref[:4]==[arm,j,a,b] and ref[4]==sha(pack(seq)) and pack(seq)==pack(train(j,a,b)) and len(rows)==128)
                for key in matrix:
                    if key[:3]!=(j,a,b):continue
                    for mode in BR:
                        ptr,label,name,seq,rows=read()
                        c.check(ptr==ref and tuple(label)==key and name==mode and pack(seq)==pack(test(*key,mode)) and len(rows)==len(seq))
                        guard()
        c.check(next(f,None) is None and next(it,None) is None)
if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        matrix=list(product((1,3),SIG,SIG,range(4),SIG,('YZ','ZY')))
        c.check(len(set(matrix))==len(matrix)==128 and len(set(ARMS))==6)
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/SCHLUSS09_ENTSCHEIDUNG.txt'),Path('docs/SCHLUSS08.txt'),Path('tests/research_merkmal20.py'),Path('docs/SCHLUSS01.txt')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-SCHLUSSFOLGERUNGEN-09-EINMAL',task='6a7b5532-309a-43a0-844b-3a4b4619b7b6',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,350)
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
