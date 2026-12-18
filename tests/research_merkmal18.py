"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math,gzip
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal18')
LIMIT=191232

def guard():
    c.check(c.count<=LIMIT and clock()-start<295 and c.peak_working_set()<256*1024**2)


def emit(**data):
    print(json.dumps(data,default=float,allow_nan=False,separators=(',',':')),file=log,flush=data['kind']=='prefix')


from itertools import product
from mcm_field_organism.research_merkmal02 import A,R
from tests.research_merkmal08 import sensor
SIG=(-1,1)
METHODS=('link','last','gap','exp','separate','majority')
import shutil,io
def space(n):
    reserve=2**20
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+reserve<=2**25 and shutil.disk_usage(OUT).free>n+reserve)

def matrix():
    for key in product(METHODS,(1,3),(0,1),SIG,SIG,SIG,SIG,(0,1)):
        yield key,list(product(SIG,(0,1)))

def scene(k,key,w,missing):
    _,j,e,s,t,r,m,l=key
    u=t*w if 9<=k<=16 else t
    if k in (9,13,17,21,25):
        return ('YZ' if e==int(k in (13,21)) else 'ZY'),(m,m*u*r)
    path=('XY','XZ')[1-e if k in (7,15) else e]
    if k in (-4,0,4,7,8):
        v={-4:-s,0:s,4:t,7:r,8:-t}[k]
        return path,(-v,-1)
    if k==5:return path,(m,m*t)
    if k<9:return path,(m if k==1+2*l else 0,0)
    x=-m if k in (16,24) else m
    return path,(x,0 if k==12 and missing else x*(r if k==15 else u))

def decode(x,y,z,fast):
    return sign(x)*sign(y*z)

def memory(arm,local,hist,recent,site):
    if arm in ('link','separate'):return local[site][1:3]
    def at(e):
        q=recent.get((site,e),())
        if arm=='majority':return sum(r for i,n,r,w in hist if i==site and n==e)
        if arm=='exp':return math.fsum(w*r for i,n,r,w in hist if i==site and n==e)
        if not q:return 0
        if arm=='gap' and len(q)==3 and q[-1][0]-q[-2][0]<=2 and q[0][1]==q[1][1]:
            return q[1][1]
        return q[-1][1]
    return at(0),at(1)

def advance(snap,field,e=-1,delta=None,site=None,values=()):
    state,phases,local,shadow,history=snap
    packed={i:(T,0.,U) for i,(T,y,z,U) in local.items()}
    end,book,g,errors,f=joint(state,packed,field,delta,site,values)
    for x in errors:c.near(x)
    c.minimum=min(c.minimum,min(f.values()))
    r=sign(values[0]*values[1]) if values else 0
    c.check((r==0)==(g==0))
    updated={};explicit={}
    for i,(T,y,z,U) in local.items():
        h=g if i==site else 0.
        t=B*T+h
        u=(1-R)*U+(1-B)*T
        dy=B*y+(r*h if e==0 else 0.)
        dz=B*z+(r*h if e==1 else 0.)
        c.check(t>=0 and u>=0 and t+1e-12>=abs(dy)+abs(dz))
        updated[i]=t,dy,dz,u
        old=shadow[i]
        q=[B*w for w in old[:4]]
        if i==site and r:
            c.check(e in (0,1))
            amount=A*(next(v.free for v in state.anatomy().local_ledgers() if v.node_id==i)-sum(old))
            c.near(amount-g)
            q[2*e+int(r<0)]+=amount
        q.append((1-R)*old[4]+(1-B)*sum(old[:4]))
        c.check(all(math.isfinite(x) and x>=0 for x in q))
        explicit[i]=tuple(q)
        for v in (t-sum(q[:4]),dy-q[0]+q[1],dz-q[2]+q[3],u-q[4],t-sum(book[i][:2]),u-book[i][2]):
            c.near(v)
    for v in end.anatomy().local_ledgers():
        c.near(v.free-sum(explicit[v.node_id])-f[v.node_id])
    history=tuple((i,k,r0,w*B) for i,k,r0,w in history)
    if r:history+=((site,e,r,1.),)
    return (end,phases,updated,explicit,history),g,f

def hint(snap,k,tag):
    state,phases,*_=snap
    j=key[1]
    tick=(k+j+4)*10
    base,step,cfg=c.contact(tick,0)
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
    c.check(plan.phase==(k+j)%4 and all(map(math.isfinite,scores)))
    c.check(choice==(plan.phase if plan.phase%2 else 1+2*int(scores[1]>scores[0])))
    cue=plan.cue.state
    tmp,g,f=advance(snap,cue.field)
    c.check(g==0)
    for a,b in zip(tmp[0].edges,cue.edges,strict=True):
        for attr in ('forward','reverse','refractory'):
            c.near(getattr(a,attr)-getattr(b,attr))
    post=(cue,phases,*tmp[2:])
    emit(tag=tag,k=k,kind='cue',choice=choice,phase=plan.phase,scores=scores,
         gap=(2-j)*(scores[0]-scores[1]),local=post[2],shadow=post[3],free=f)
    return post,plan,delta,tick


def step18(snap,recent,k,tag):
    arm,j=key[:2]
    path,vals=scene(k,key,*tag)
    post,plan,delta,tick=hint(snap,k,tag)
    i=c.f.indices[plan.selected]
    get,used=sensor(j,vals)
    y,z=memory(arm,post[2],post[4],recent,plan.selected)
    indirect='X' not in path
    e=-1 if indirect else int(path=='XZ')
    v=(0 if arm=='separate' else y*z) if indirect else (y,z)[e]
    def read(site,n):
        c.check(site==plan.selected and n==len(used) and n<2)
        if n==0:
            x=get(i,0)
            p=sign(x)*sign(v)
            if k==9:
                fast=tuple(a.activation for a in post[0].field.layer.neurons)
                a,b=post[2][site][1:3]
                hist=[r for node,n,r,w0 in post[4] if node==site and n==key[2]]
                other=[r for node,n,r,w0 in post[4] if node==site and n!=key[2]]
                f=other[-1] if other else 0
                emit(kind='control',k=k,tag=tag,fast=fast,normal=decode(x,a,b,fast),
                     aligned=decode(x,a,b,(0.,)*len(fast)),cuts=[decode(x,a,0,fast),decode(x,0,b,fast)],
                     fourth=sign(x)*f*(hist[-4] if len(hist)>=4 else 0),
                     inverse=sign(x)*f*(-hist[0] if hist else 0),hist=hist,other=other)
            d=(-1,-1,1,1)[plan.phase] if plan.phase%2 or not p else (2-i)*p
            emit(kind='commit',k=k,tag=tag,path=path,i=i,x=x,p=p,d=d,mem=[y,z])
            address.append(d)
            return x
        return get(i,address[0])
    address=[]
    raw,values=receive(plan,*c.contact(tick+5),read)
    c.inspect(raw)
    c.check(used==[(i,0),(i,address[0])] and all(math.isfinite(v.activation) for v in raw.state.field.layer.neurons))
    c.check(tuple(values)==(vals[0]/256 if i==j else 0.,vals[1]/256 if i==j and address[0]==(2-j)*sign(vals[1]) else 0.))
    # Keep measured contrast for spatial learning, suppress all indirect pair demand.
    inputs=(sum(values),0.) if indirect else values
    end,g,f=advance(post,raw.state.field,e,delta,plan.selected,inputs)
    out=recent.copy()
    if g:
        c.check(not indirect and all(values))
        idx=(plan.selected,e)
        out[idx]=(out.get(idx,())+((k,sign(values[0]*values[1])),))[-3:]
    target=c.f.ids[j]
    emit(kind='detail',k=k,tag=tag,world=vals,values=values,g=g,local=end[2],free=f,
         targetmem=memory(arm,end[2],end[4],out,target),q=list(c.weights(end[0]).values()))
    return end,out

def run():
    j=key[1]
    state=(c.f.start,(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},())
    prefix=state,{}
    for k in range(-4-j,9):prefix=step18(*prefix,k,(0,0))
    mark=repr(prefix)
    for tag in seq:
        h=prefix
        for k in range(9,26):h=step18(*h,k,tag)
        c.check(mark==repr(prefix))
        guard()

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    c.check({p.name for p in OUT.iterdir()}=={"PLAN.txt"})
    try:
        paths=[Path(__file__),Path('mcm_field_organism/research_merkmal02.py'),
               Path('docs/MERKMAL14_PLAN.txt'),Path('mcm_field_organism/research_shared19.py'),c.DLL,
               Path('mcm_field_organism/research_change.py'),Path('tests/research_compare16.py')]
        paths.extend([Path('docs/MERKMAL05.txt'),Path('mcm_field_organism/research_detail_loop.py')])
        cases=list(matrix())
        c.check(len(cases)==len(dict(cases))==768)
        c.check(len({k+tag for k,seq in cases for tag in seq})==3072)
        paths.extend([Path('docs/MERKMAL17.txt'),Path('docs/MERKMAL18_ENTSCHEIDUNG.txt'),Path('tests/research_merkmal16.py')])
        space(2**25-2**20-(OUT/'PLAN.txt').stat().st_size)
        (OUT/'matrix.json').write_text(json.dumps([dict(key=k,seq=v) for k,v in cases]))
        paths.extend([OUT/'PLAN.txt',Path('docs/MERKMAL15.txt'),Path('tests/research_merkmal14.py'),Path('docs/merkmal14/complete.json')])
        paths.extend([OUT/'matrix.json',Path('docs/MERKMAL13.txt'),Path('tests/research_merkmal08.py')])
        space(65536)
        with (OUT/'consumed.json').open('x') as stamp:stamp.write(json.dumps(dict(id='DEC-MERKMALSVERKNUEPFUNG-18-EINMAL',
             task='b729567f-9287-487a-bb66-8f15eb0874bf',hashes={str(p):c.digest(p) for p in paths})))
        c.start=start
        c.setup(LIMIT,295)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        with (OUT/'rows.jsonl.gz').open('xb',buffering=0) as rawfile:
            for n,(key,seq) in enumerate(cases):
                log=io.StringIO()
                emit(kind='prefix',key=key,n=n)
                run()
                data=gzip.compress(log.getvalue().encode(),compresslevel=2,mtime=0)
                space(len(data))
                c.check(rawfile.write(data)==len(data))
                guard()
        c.check(c.count==LIMIT)
        c.check(all(c.digest(Path(p))==h for p,h in json.loads((OUT/"consumed.json").read_text())["hashes"].items()))
        space(65536)
        report=dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                    minimum=c.minimum,worst=c.worst,sha=c.digest(OUT/'rows.jsonl.gz'),
                    consumption=c.digest(OUT/'consumed.json'))
        guard()
        (OUT/'complete.json').write_text(json.dumps(report,default=float,allow_nan=False))
        guard()
        print(report)
    except BaseException:
        if (OUT/'complete.json').exists():(OUT/'complete.json').rename(OUT/'invalid.json')
        (OUT/'failed.txt').write_text(str(c.count)+traceback.format_exc(),encoding='utf8')
        raise
