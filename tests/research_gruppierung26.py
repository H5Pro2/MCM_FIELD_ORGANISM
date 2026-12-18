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
OUT=Path('docs/gruppierung26')
LIMIT=80280
ARMS="active hold reset library rule24".split()

def guard():
    c.check(c.count<=LIMIT and clock()-start<145 and c.peak_working_set()<256*1024**2)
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

from itertools import combinations
KEYS=(1,3)
ROLES=('XY','YX','XZ')
T='YZ'
F=(0,1,1)
D=[tuple(-1 if k!=0 and (k==j or j==5) else 1 for j in range(6)) for k in range(5)]
def design(site):
    nodes=[]
    time={'':0}
    def node(name,parent,j,rule,phase,probe=True):
        seq=[]
        k=time[parent]
        idle=(.1,'XY',(0,0))
        def add(path,x,y):
            while (k+len(seq))%4!=j:seq.append(idle)
            seq.append((.1,path,(x,y)))
        def sources(x,n):
            order=((0,2,4,1,3,5),(2,0,3,4,5,1),(4,5,0,2,1,3))[n%3]
            for a,pos in enumerate(order):
                if a==n%6:seq.extend([idle]*4)
                add(ROLES[pos//2],-x[pos],-1)
        for n in range(20 if probe else 40):
            x=D[(1,0,2,3,4)[n%5]]
            sources(x,n)
            a,b,s=rule
            p=s*x[a]*x[b]
            if n==0 and name.endswith('E'):p=-p
            if n==0 and name.endswith('L'):p=0
            f=phase*(-1)**(n//5)
            add(T,f,f*p)
            add('XY',-1,-1)
        time[name]=k+len(seq)
        main=seq
        seq=[]
        k=time[name]
        if probe:sources(D[1],1)
        c.check(len(main)<=(720 if probe else 1440) and len(seq)<=28)
        nodes.append([name,parent,j,main,seq,rule])
    node('protected','',4-site,F,-1,False)
    node('root','protected',site,F,-1,False)
    for f in SIG:
        for tag,rule in zip('SELGJI',(F,F,F,(0,2,1),(2,3,1),(0,1,-1))):
            node(str(f)+tag,'root',site,rule,f)
        node(str(f)+'R',str(f)+'G',site,F,f)
    return nodes

def slots(h):return [(h>>(2*k))&3 for k in range(6)]
def stored(h):
    return ((h>>50)&7,(h>>53)&7,1 if h&(1<<56) else -1)
def link(h):return stored(h) if ((h>>57)&3)==1 else None
def bind(h,a,b,s):
    return (h&4095)|(a<<50)|(b<<53)|(int(s>0)<<56)|(1<<57)
def options(h):
    n=(h>>47)&7
    mask=(1<<n)-1
    traces=[(h>>(12+5*k))&mask for k in range(7)]
    directory={}
    for k,v in enumerate(traces[:6]):directory.setdefault(v,[]).append(k)
    for a,v in enumerate(traces[:6]):
        for s in SIG:
            for b in directory.get(v^traces[6]^(mask if s==1 else 0),()):
                if a<b:yield (a,b,s)
def describe(h):
    mode=(h>>57)&3
    alt=h>>59
    found=set(options(h)) if mode!=1 else {stored(h)}
    if alt:found.add(stored(h))
    return [mode,(h>>47)&7,alt,stored(h) if mode else None,sorted(found)]
def update(h,path,p):
    if path!=T:
        shift=4*ROLES.index(path)
        v=((h>>(shift+2))&3)+4*(1+int(p>0))
        return (h&~(15<<shift))|(v<<shift)
    raw=slots(h)
    if not all(raw):return h
    mode=(h>>57)&3
    if mode:
        a,b,s=stored(h)
        ok=s*(2*raw[a]-3)*(2*raw[b]-3)==p
        if mode==1:
            if ok:return h
            h=(h&~(3<<57))|(2<<57)|(1<<59)
        elif not ok:h &= ~(1<<59)
    n=min(5,1+((h>>47)&7))
    data=sum(((((h>>(12+5*k))<<1)|bit)&31)<<(12+5*k)
             for k,bit in enumerate([v-1 for v in raw]+[int(p>0)]))
    h=(h&~(((1<<38)-1)<<12))|data|(n<<47)
    count=0
    for candidate in options(h):
        if h>>59 and candidate==stored(h):continue
        count+=1
        found=candidate
    if h>>59:
        count+=1
        found=stored(h)
    return bind(h,*found) if count==1 else h
def choose(i,x,path,phase,h):
    d=(-1,-1,1,1)[phase]
    edge=link(h)
    if path==T and x and edge:
        a,b,s=edge
        v=slots(h)
        if v[a] and v[b]:
            p=sign(x)*s*(2*v[a]-3)*(2*v[b]-3)
            return [(p,(2-i)*p if not phase%2 else d),edge]
    return [(0,d),None]
def run(state,j,seq,startk,stop=False):
    snap,trace,H=state
    rows=[]
    for k,(level,path,vals) in enumerate(seq,startk):
        c.check(not tapped)
        post,plan,delta,tick,scores=hint(snap,k,level)
        c.check(len(tapped)==1)
        value=tapped.pop()
        c.near(value-level)

        i=c.f.indices[plan.selected]
        local=post[2][plan.selected][1:3]
        prior=H.get(i,0)
        pre=choose(i,1,path,plan.phase,prior)[0][0] if path==T else None
        get,used=sensor(j,vals)
        commit=[]
        ix=0
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                commit.extend(choose(i,x,path,plan.phase,H.get(i,0)))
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
        if vals[0]:
            c.check(i==j and (path==T or y))
        if x*y and not stop:
            H[i]=update(prior,path,x*y)
        if path==T:commit.extend([pre,describe(prior),describe(H.get(i,0))])
        c.check(0<=H.get(i,0)<2**60)

        trace=H.get(i,0)
        rows.append((value,path,i,x,p,d,y,g,trace,local,scores,snap[2][plan.selected],f[plan.selected],commit))
    guard()
    return (snap,None,H),rows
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
        for site,nodes in zip(KEYS,matrix['streams'],strict=True):
            initial=blank()
            states={'':(initial,pickle.dumps(initial),0)}
            for name,parent,j,seq,tail,rule in nodes:
                root,seal,k=states[parent]
                child,log=run(clone(root,seal),j,seq,k)
                frozen=pickle.dumps(child)
                states[name]=(child,frozen,k+len(seq))
                c.check(root[2].get(4-j,0)==child[2].get(4-j,0))
                if not tail:c.check(link(child[2][j])==F)
                else:c.check(link(child[2][4-j])==F)
                probes=[]
                extra=[]
                allD=[]
                if tail:
                    test,extra=run(clone(child,frozen),j,tail,k+len(seq))
                    end=pickle.dumps(test)
                    c.check(test[2][4-j]==root[2][4-j])
                    when=k+len(seq)+len(tail)
                    for x in D:
                        trial=clone(test,end)
                        word=(trial[2][j]&~4095)|sum((1+int(v>0))<<(2*i) for i,v in enumerate(x))
                        allD.append(choose(j,1,T,when%4,word))
                    for first in SIG:
                        controls=[]
                        for arm in ('copy','blocked','F'):
                            trial=clone(test,end)
                            h=trial[2][j]
                            if arm=='blocked':h &= ~(3<<57)
                            if arm=='F':h=bind(h,*F)
                            trial[2][j]=h
                            controls.append(choose(j,first,T,when%4,h))
                        a,b,s=rule
                        p=s*D[1][a]*D[1][b]
                        _,last=run(clone(test,end),j,[(.1,T,(first,first*p))],when,True)
                        c.check(controls[0]==last[0][-1][:2] and pickle.dumps(test)==end)
                        probes.append([last[0],controls])
                        guard()
                c.check(pickle.dumps(root)==seal and pickle.dumps(child)==frozen)
                idx.append(writeblock(f,[site,name,sha(seal),sha(frozen),root[2],child[2],log,extra,probes,allD]))
                guard()
    c.check(c.count==matrix['count'] and len(idx)==32)
    save('blocks.json',idx)

if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt','verify.py','reference.py'})
    try:
        from runpy import run_path
        oracle=run_path(str(OUT/'reference.py'))
        streams=[design(k) for k in KEYS]
        count=3*sum(len(seq)+len(tail)+2*bool(tail) for nodes in streams for _,_,_,seq,tail,_ in nodes)
        matrix=dict(streams=streams,keys=KEYS,tests=SIG,arms=ARMS,count=count,
                    expected=[oracle['preflight'](nodes) for nodes in streams],mixed=oracle['mixed']())
        c.check(count<=LIMIT and all(len(nodes)==16 for nodes in streams))
        save('matrix.json',matrix)
        paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/GRUPPIERUNG26_ENTSCHEIDUNG.txt'),Path('docs/GRUPPIERUNG25.txt'),Path('tests/research_merkmal20.py'),OUT/'verify.py',OUT/'reference.py',Path('tests/research_merkmal08.py')]
        paths.extend(Path(p) for p in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'])
        hashes={str(p):c.digest(p) for p in paths}
        save('consumed.json',dict(id='DEC-GRUPPIERUNG-26-EINMAL',task='2850f130-4b41-48d9-b1b2-b1078001810e',design="deterministic",hashes=hashes))
        c.start=base.start=start
        base.guard=guard
        base.LIMIT=LIMIT
        c.setup(LIMIT,145)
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
        from runpy import run_path
        save('analysis.json',run_path(str(OUT/'verify.py'),run_name='audit')['result'])
        guard()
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
