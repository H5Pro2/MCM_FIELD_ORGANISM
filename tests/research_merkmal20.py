"""One deterministic polarity comparison."""
from time import perf_counter as clock
start=clock()
import json,traceback,math,gzip
from collections import Counter
from pathlib import Path
from tests import research_compare16 as c
from mcm_field_organism.research_shared19 import measured_loop
from mcm_field_organism.research_merkmal02 import ZERO,joint,sign,predict,free,B

OUT=Path('docs/merkmal20')
LIMIT=26880

def guard():
    c.check(c.count<=LIMIT and clock()-start<115 and c.peak_working_set()<256*1024**2)


from itertools import product
from mcm_field_organism.research_merkmal02 import A,R
from tests.research_merkmal08 import sensor
SIG=(-1,1)
METHODS=('link','last','gap','exp','separate','majority','fourth')
import shutil
def space(n):
    reserve=2**20
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+reserve<=2**23 and shutil.disk_usage(OUT).free>n+reserve)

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
    return (end,phases,updated,explicit,()),g,f

def hint(snap,k,j):
    state,phases,*_=snap
    tick=k*10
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



import hashlib,statistics
from collections import defaultdict
paths6=('XY','YX','XZ','ZX','YZ','ZY')
def edge(path):
    return -1 if 'X' not in path else int('Z' in path)

def draw(domain,key,k,label,d):
    for n in range(1000):
        raw='|'.join(map(str,(domain,*key,k,label,n))).encode('ascii')
        x=int.from_bytes(hashlib.sha256(raw).digest()[:8],'big')
        if x<(2**64//d)*d:return x%d
    raise ArithmeticError

def event(path,x,ab,noise,miss,sw):
    v={'X':x,'Y':x*ab[0]*(-1 if noise[0] else 1),'Z':x*ab[1]*(-1 if noise[1] else 1)}
    return path,tuple(v[p]*(not miss[i]) for i,p in enumerate(path)),tuple(ab),noise,sw

def generate(domain,key,length):
    cell,j,a,b,E,n=key
    ab=[a,b]
    for k in range(length):
        def z(label,d):return draw(domain,key,k,label,d)
        sw=cell=='W' and z('switch',20)==0
        if sw:ab[int(E=='XZ')]*=-1
        noise=(z('noiseY',10)==0,z('noiseZ',10)==0)
        if cell=='N':
            ab=[1-2*z(label,2) for label in ('nullY','nullZ')]
            noise=(False,False)
        yield event(paths6[z('pair',6)],1-2*z('X',2),ab,noise,(z('miss1',10)==0,z('miss2',4)==0),sw)

def fixed(n):
    j=1+2*(n%2)
    e=n//2
    ab=[1 if n%2 else -1,1 if e else -1]
    seq=[]
    for k in range(320):
        sw=k in (80,83,147,229,318)
        if sw:ab[e]*=-1
        path=paths6[(k+k//7+n)%6]
        noise=((k+n)%13==3,(k+2*n)%17==7)
        miss=((k+n)%11==0 or k==100,(k+n)%5==1 or k==100)
        seq.append(event(path,(-1)**(n+k+k//5),ab,noise,miss,sw))
    return j,e,tuple(seq)

def memory(arm,local,h,site):
    if arm in ('link','separate'):return local[site][1:3]
    def at(e):
        q,total,exp=h.get((site,e),((),0,0.))
        if arm=='exp':return exp
        if arm=='majority':return total
        if arm=='fourth':return q[-4][1] if len(q)>=4 else 0
        if arm=='gap' and len(q)>=3 and q[-1][0]-q[-2][0]<=2 and q[-3][1]==q[-2][1]:
            return q[-2][1]
        return q[-1][1] if q else 0
    return at(0),at(1)

def decide(arm,i,x,path,mem,phase):
    e=edge(path)
    v=mem[e] if e>=0 else 0 if arm=='separate' else mem[0]*mem[1]
    p=sign(x)*sign(v)
    return p,(-1,-1,1,1)[phase] if phase%2 or not p else (2-i)*p

def armrun(arm,j,seq):
    snap=(c.f.start,(0,)*4,{i:(0.,)*4 for i in c.f.indices},{i:(0.,)*5 for i in c.f.indices},())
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
        commit=[]
        def read(site,n):
            c.check(site==plan.selected and n==len(used) and n<2)
            if not n:
                x=get(i,0)
                commit.append(decide(arm,i,x,path,mem,plan.phase))
                return x
            return get(i,commit[0][1])
        raw,values=receive(plan,*c.contact(tick+5),read)
        c.inspect(raw)
        p,d=commit[0]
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
        after=memory(arm,snap[2],h,target)
        rows.append((i,x,p,d,y,g,pre,after,snap[2][target],f[target],scores))
    return rows

def classify(lo,hi):
    return ('+' if lo>0 else '-' if hi<0 else '?',
            '+' if lo>1 else '-' if hi< -1 else '=' if lo> -1 and hi<1 else '?')

def compare(groups):
    c.check(len(groups)==16 and all(len(g)==18 for g in groups))
    dif=[[100*(x-y) for x,y in g] for g in groups]
    mu=statistics.mean(map(statistics.mean,dif))
    se=math.sqrt(sum(statistics.variance(g)/18 for g in dif))/16
    nz=sum(v!=0 for g in dif for v in g)
    if not se or nz<16:return mu,se,nz,None,('?','?')
    lo,hi=mu-3.30*se,mu+3.30*se
    return mu,se,nz,(lo,hi),classify(lo,hi)

def eight(rates):
    return {cell+'_'+a:compare([[(r['link'],r[a]) for r in group] for group in rates[cell]])
            for cell in ('S','W') for a in ('last','fourth','exp','majority')}

def episodes(seq,rows,e,start=64):
    stops=[k for k in range(start,len(seq)) if seq[k][4]]+[len(seq)]
    out=[]
    for a,b in zip(stops,stops[1:]):
        r=seq[a][2][e]
        f=seq[a][2][1-e]
        def ok(i):return rows[i][7][e]*r>0
        def first(fn):return next((i-a for i in range(a,b) if fn(i)),None)
        def offer(i):return edge(seq[i][0])==e and all(seq[i][1])
        def keep(i):return rows[i][7][1-e]*f>0
        lost=first(lambda i:not keep(i))
        times=[first(ok),first(lambda i:edge(seq[i][0])==e and rows[i][1]*rows[i][4]==r),
               first(lambda i:edge(seq[i][0])<0 and i%2==0 and rows[i][4] and rows[i][2]==rows[i][4]),
               first(lambda i:i>a and ok(i-1) and ok(i))]
        out.append(dict(k=a,length=b-a,returned=any(x[2][e]==r for x in seq[:a]),times=times,
            pre=rows[a][6][e]*r>0,offers=[sum(offer(i) for i in range(a,b if t is None else a+t+1)) for t in times],
            horizon=[['yes' if t is not None and t<h else 'short' if b-a<h else 'open' for h in (1,4,8,16)] for t in times],
            held=rows[a][6][1-e]*f>0,lost=lost,recovered=first(lambda i:lost is not None and i>a+lost and keep(i))))
    return out

def evaluate(j,e,seq,rows):
    C=defaultdict(Counter)
    acquired=[None,None]
    exceptions=[]
    for k,((path,(u,v),ab,noise,sw),(i,x,p,d,y,g,*_)) in enumerate(zip(seq,rows,strict=True)):
        kind=edge(path)
        phase='search' if k%2 else 'focus'
        stage='eval' if k>=64 else 'learn'
        family='I' if kind<0 else 'D'
        failure='hit' if y else 'place' if j!=i else 'absent' if not v else 'address'
        for key in (stage,stage+family,stage+phase,stage+path,stage+family+phase):
            h=C[key]
            h.update(n=1,hit=int(bool(y)),first=int(bool(x)),both=int(bool(x*y)),available=int(bool(v)),
                     miss1=int(not u),miss2=int(not v),empty=int(not (u or v)),abstain=int(not p),
                     fallbackHit=int(not p and bool(y)),pred=int(bool(p and v)),error=int(bool(p and v and p!=v)),
                     cancel=int(bool(x and x==-y)),gain=int(g>0),**({'fail_'+failure:1} if not y else {}))
        if g and acquired[kind] is None:acquired[kind]=k
        if k>=64 and noise[e] and not noise[1-e] and not sw:
            stop=next((z for z in range(k+1,min(k+5,len(seq))) if seq[z][4] or any(seq[z][3])),min(k+5,len(seq)))
            exceptions.append([k,'other' if kind!=e else 'absent' if not u*v else 'seen' if g else 'miss',stop-k-1,
                               sum(bool(rows[z][4]) for z in range(k+1,stop))])
    return dict(counts=C,rate=C['evalI']['hit']/max(1,C['evalI']['n']),first=acquired,
                episodes=episodes(seq,rows,e),exceptions=exceptions)

def checks():
    K=('T',3,-1,1,'XY',0)
    c.check(draw('TECH20',K,0,'pair',6)==0x3ce4caeb56253675%6)
    dig={}
    for cell in 'SWN':
        key=(cell,*K[1:])
        seq=list(generate('TECH20',key,64))
        c.check(seq==list(generate('TECH20',key,64)))
        for k,evt in enumerate(seq):
            def ref(label,d):
                payload=f'TECH20|{cell}|3|-1|1|XY|0|{k}|{label}|0'
                return int(hashlib.sha256(payload.encode()).hexdigest()[:16],16)%d
            path,(x,y),ab,noise,sw=evt
            c.check(path==paths6[ref('pair',6)] and (not x)==(ref('miss1',10)==0) and (not y)==(ref('miss2',4)==0))
            c.check(sw==(cell=='W' and ref('switch',20)==0))
            root=1-2*ref('X',2)
            actual={'X':root,'Y':root*ab[0]*(-1)**noise[0],'Z':root*ab[1]*(-1)**noise[1]}
            c.check((x,y)==(actual[path[0]]*(ref('miss1',10)!=0),actual[path[1]]*(ref('miss2',4)!=0)))
            if cell=='N':c.check(ab==tuple(1-2*ref(l,2) for l in ('nullY','nullZ')))
            else:
                prev=seq[k-1][2] if k else (-1,1)
                c.check(ab==(prev[0]*(-1 if sw else 1),1) and noise==(ref('noiseY',10)==0,ref('noiseZ',10)==0))
        dig[cell]=hashlib.sha256(repr(seq).encode()).hexdigest()
    c.check(len(set(dig.values()))==3)
    loc={1:(1.,-.3,.2,0.)}
    mem={(1,0):(((0,-1),(3,1),(4,1),(6,-1)),0,-.2)}
    for arm,want in zip(METHODS,(-.3,-1,1,-.2,-.3,0,-1),strict=True):
        c.check(memory(arm,loc,mem,1)[0]==want)
        c.check(decide(arm,1,1,'YZ',(1,-1),0)[0]==(0 if arm=='separate' else -1))
        c.check(decide(arm,3,1,'YX',(0,0),2)==(0,1))
        if arm not in ('link','separate'):c.check(memory(arm,loc,{},1)==(0,0))
    c.check(memory('fourth',loc,{(1,0):(((2,1),),1,1)},1)[0]==0)
    c.check(memory('gap',loc,{(1,0):(((0,1),(1,1),(4,-1)),1,0)},1)[0]==-1)
    rates={}
    for cell in 'SW':
        groups=[]
        for i in range(16):
            group=[]
            for n in range(18):
                base=.5+n/128
                d=((i%2)+(-1)**n)/128
                group.append(dict(link=base,last=base-d,fourth=base+d,exp=base-.125,majority=base-.125*(i==0 and n<15)))
            groups.append(group)
        rates[cell]=groups
    table=eight(rates)
    c.check(len(table)==8)
    for name,(mu,se,n,ci,decision) in table.items():
        if name.endswith(('last','fourth')):
            expected=(1 if name.endswith('last') else -1)*50/128
            err=100/128/math.sqrt(17*16)
            c.check(max(abs(mu-expected),abs(se-err),abs(ci[0]-expected+3.3*err),abs(ci[1]-expected-3.3*err))<1e-12)
        else:c.check(ci is None and (se==0 if name.endswith('exp') else n==15))
    for groups in rates.values():
        for group in groups:
            for row in group:
                row.update(exp=row['last'],majority=row['fourth'])
    full=eight(rates)
    for name,value in full.items():
        c.check(value==table[name[0]+('_last' if name.endswith(('last','exp')) else '_fourth')])
    for lo,hi,z in [(1,2,'?'),(-2,-1,'?'),(-.9,.9,'='),(1.01,2,'+'),(-2,-1.01,'-')]:
        c.check(classify(lo,hi)[1]==z)
    seq=[('XY',(1,1),(s,1),(False,False),k in (1,3)) for k,s in enumerate([1,-1,-1,1,1])]
    rows=[(1,1,1,1,1,1,(1,1),(1,1))]*5
    a,b=episodes(seq,rows,0,1)
    c.check(a['times']==[None]*4 and a['horizon'][0]==['open','short','short','short'] and b['returned'] and b['times']==[0,0,None,1])
    return dict(generator=dig,intervals=full,degenerate=table,episodes=[a,b])

def save(name,value):
    data=json.dumps(value,allow_nan=False,separators=(',',':')).encode()
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    try:
        cases=[fixed(n) for n in range(4)]
        save('cases.json',cases)
        files=[Path(__file__),OUT/'PLAN.txt',OUT/'cases.json',c.DLL,Path('docs/MERKMAL19_PLAN.txt'),
               Path('docs/MERKMAL20_ENTSCHEIDUNG.txt'),Path('tests/research_merkmal18.py'),
               Path('tests/research_compare16.py'),Path('tests/research_merkmal08.py')]
        files.extend(Path('mcm_field_organism')/('research_'+n+'.py') for n in ('merkmal02','shared19','detail_loop','change'))
        hashes={str(p):c.digest(p) for p in files}
        save('consumed.json',dict(id='DEC-MERKMALSVERKNUEPFUNG-20-TECHNIK',task='c5d86957-b801-4a82-a6be-aff9e9eca1af',hashes=hashes))
        c.start=start
        c.setup(LIMIT,115)
        prepare,receive,passive,acquire=measured_loop(Counter(),True,True)
        save('checks.json',checks())
        guard()
        timing=Counter()
        coverage=Counter()
        with (OUT/'rows.gz').open('xb',buffering=0) as f:
            for n,(j,e,seq) in enumerate(cases):
                observed=set()
                for arm in METHODS:
                    t=clock()
                    rows=armrun(arm,j,seq)
                    timing['field']+=clock()-t
                    guard()
                    t=clock()
                    report=evaluate(j,e,seq,rows)
                    c.check(len(rows)==320 and len(report['episodes'])==5)
                    observed.add(tuple((v[0],v[3],v[4]) for v in rows))
                    for evt,row in zip(seq,rows,strict=True):
                        if row[5]:coverage[evt[0]]+=1
                        if row[1] and row[1]==-row[4]:coverage['cancel']+=1
                        if edge(evt[0])<0 and row[1]*row[4]:coverage['indirect']+=1
                    timing['evaluate']+=clock()-t
                    t=clock()
                    blob=gzip.compress((json.dumps([n,arm,rows,report],allow_nan=False,separators=(',',':'))+'\n').encode(),mtime=0,compresslevel=2)
                    space(len(blob))
                    c.check(f.write(blob)==len(blob))
                    timing['log']+=clock()-t
                    guard()
                c.check(len(observed)>1)
                coverage['distinct'+str(n)]=len(observed)
        c.check(all(coverage[k]>0 for k in ('XY','YX','XZ','ZX','cancel','indirect')))
        c.check(c.count==LIMIT and all(c.digest(Path(p))==h for p,h in hashes.items()))
        t=clock()
        with gzip.open(OUT/'rows.gz','rt') as f:
            for idx in range(28):
                n,arm,rows,report=json.loads(next(f))
                c.check((n,arm)==(idx//7,METHODS[idx%7]) and report==evaluate(*cases[n],rows))
                guard()
            c.check(next(f,None) is None)
        timing['readback']+=clock()-t
        guard()
        files={p.name:c.digest(p) for p in OUT.iterdir()}
        save('complete.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),
                worst=c.worst,minimum=c.minimum,coverage=coverage,timing=timing,hashes=files))
        guard()
        print(c.count,clock()-start,c.peak_working_set(),timing,coverage)
    except BaseException:
        if (OUT/'complete.json').exists():(OUT/'complete.json').rename(OUT/'invalid.json')
        save('failed.json',[c.count,traceback.format_exc()])
        raise
