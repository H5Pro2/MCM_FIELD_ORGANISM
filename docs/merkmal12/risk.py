from time import perf_counter as clock
start=clock()
import os,sys,math,json,hashlib,inspect,gzip,traceback
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
from statistics import mean,variance
for name in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from tests import research_merkmal09 as m
from tests import research_compare16 as c
from mcm_field_organism.research_merkmal02 import A,B,sign
P=Path('docs/merkmal12')
H=Path('docs/merkmal10')
LIMIT=245760
CELLS=('00','01','10','11')
DOMAIN='MV12-20261217-8f517cd9'
cols=[[0,1,2,3,4],[0,5,6,7,3,4],list(range(8)),list(range(10))]
def guard():
    c.check(c.count<=LIMIT and clock()-start<deadline and c.peak_working_set()<256*1024**2)
def js(x):return json.dumps(x,separators=(',',':'),allow_nan=False,default=float)
def save(n,x):
    with (P/n).open('x') as out:out.write(js(x))
def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def sources():
    files=list(read(H/'manifest.json')['hashes'])+[__file__,'docs/MERKMAL12_PLAN.txt']
    return {str(p):sha(Path(p)) for p in files}
class Past:
    def __init__(self):
        self.last={}
        self.e={1:0.,3:0.}
    def features(self,k,i,x,p,before):
        pos,neg,_=before
        if not x or not p:return None
        c.check(i in self.last and pos+neg>0 and p==sign(x)*sign(pos-neg))
        t,r=self.last[i]
        h=math.log(k-t)
        d=abs(pos-neg)/A
        e=abs(self.e[i])
        z=2*min(pos,neg)/(pos+neg)
        return [1.,d,d*d,h,h*h,e,e*e,int(sign(pos-neg)!=r),z,z*z]
    def update(self,k,i,x,y):
        r=sign(x*y)
        if r:self.last[i]=(k,r)
        for j in self.e:self.e[j]=B*B*self.e[j]+(r if i==j else 0)

def fit(X,y):
    w=np.zeros(X.shape[1])
    pen=np.eye(len(w));pen[0,0]=0
    for _ in range(40):
        guard()
        p=1/(1+np.exp(-X@w))
        step=np.linalg.solve(X.T@((p*(1-p))[:,None]*X)+pen,X.T@(p-y)+pen@w)
        w-=step
        if max(abs(step))<1e-9:return w.tolist()
    raise ArithmeticError('fit')

def develop():
    a=np.empty((768*256,11))
    n=0
    digest=hashlib.sha256()
    with (H/'rows.jsonl').open('rb') as f:
        def line():
            b=next(f);digest.update(b);return json.loads(b)
        for key,arms in read(H/'manifest.json')['schedule']:
            guard()
            obj=line()
            c.check(key==obj['key'])
            for arm in arms:
                if arm!='field' or key[0]=='null':
                    for _ in range(641):digest.update(next(f))
                    continue
                past=Past()
                for k,ev in enumerate(obj['events']):
                    u=line()
                    i=u['choice'];x=u['x'];p=u['p']
                    v=past.features(k,i,x,p,u['before'])
                    b=line()
                    past.update(k,i,x,b['y'])
                    if k>=64 and v and ev[1]:
                        a[n]=v+[int(p!=ev[1])]
                        n+=1
                c.check(line()['arm']=='field')
        c.check(not f.read(1) and digest.hexdigest()==read(H/'complete.json')['hashes']['rows.jsonl'])
    y=a[:n,-1]
    c.check(n==129291 and int(y.sum())==29176)
    weights=[fit(a[:n,ix],y) for ix in cols]
    guard()
    save('fit.json',dict(n=n,errors=int(y.sum()),constant=float(y.mean()),cols=cols,weights=weights,
        hashes=sources(),raw=digest.hexdigest(),elapsed=clock()-start,peak=c.peak_working_set()))
    guard()
    print(n,clock()-start,c.peak_working_set())

def estimate(v):
    if v is None:return None
    return [model['constant']]+[1/(1+math.exp(-math.fsum(v[i]*b for i,b in zip(ix,w,strict=True))))
                               for ix,w in zip(cols,model['weights'],strict=True)]

class Recorder:
    def __init__(self,key):
        self.key=key
        self.past=Past()
        self.rows=[]
        self.pending=None
    def __call__(self,**a):
        k=a['k']
        c.check(k==len(self.rows) and a['key']==self.key and a['arm']=='field')
        if 'x' in a:
            c.check(self.pending is None)
            i=a['choice'];x=a['x'];p=a['p']
            v=self.past.features(k,i,x,p,a['before'])
            self.pending=[i,sign(x),p,a['d'],a['before'],estimate(v)]
        else:
            i,x,*_=self.pending
            self.past.update(k,i,x,a['y'])
            self.rows.append(self.pending+[sign(a['y']),a['g']])
            self.pending=None

def score(key,ev,rows):
    cell,j,s,n=key
    last=None
    loss=[0.]*5
    totals=Counter()
    for k,(i,x,p,d,L,probs,b,g) in enumerate(rows):
        xx,y,truth,flip,odd,lost=ev[k]
        c.check(x==xx*(j==i) and b==y*(i==j and d==(2-j)*y))
        mass=L[0]+L[1]
        if k>=64:
            totals.update(n=1,noX=int(not x),absentY=int(lost),empty=int(not mass),
                          emptyX=int(bool(x) and not mass),abstain=int(bool(x) and not p))
            if probs and y:
                err=int(p!=y)
                totals.update(valid=1,error=err,unreadError=err*int(not b))
                for u,v in enumerate(probs):
                    loss[u]+=(err-v)**2
                    cal[f'{cell}/{u+1}/{min(9,int(v*10))}'].update(n=1,p=v,error=err)
                age=2*(k-last)
                def band(x):return int(x>=A/4)+int(x>=A)
                tag=(cell,band(mass),band(abs(L[0]-L[1])),int(4*min(L[:2])>=mass),min(age,10))
                risk['/'.join(map(str,tag))].update(n=1,error=err)
        if b:last=k
    c.check(totals['valid']>0)
    return totals,[v/totals['valid'] for v in loss]

def test():
    global model,cal,risk
    model=read(P/'fit.json')
    c.check(model['hashes']==sources() and model['cols']==cols)
    src=inspect.getsource(m.events)
    c.check(src.count('MV09-20261217-8cd2c717')==1)
    scope=dict(vars(m))
    exec(src.replace('MV09-20261217-8cd2c717',DOMAIN),scope)
    keys=list(product(CELLS,(1,3),(-1,1),range(16)))
    c.check(len(set(keys))==len(keys)==256)
    c.start=start
    c.setup(LIMIT,deadline)
    m.guard=guard
    m.prepare,m.receive,m.passive,m.acquire=m.measured_loop(Counter(),True,True)
    c.check(c.limit==LIMIT and c.deadline==595 and c.count==0 and m.run.__globals__['guard'] is guard)
    cal=defaultdict(Counter);risk=defaultdict(Counter)
    results={}
    save('consumed.json',dict(id='DEC-MERKMALSVERKNUEPFUNG-12-EINMAL',task='8f517cd9-2440-4a9d-8be2-7ada5a16361b',
         keys=keys,domain=DOMAIN,fit=sha(P/'fit.json'),hashes=model['hashes']))
    with (P/'rows.jsonl.gz').open('xb') as f,gzip.open(f,'wt',compresslevel=3) as out:
        for index,key in enumerate(keys,1):
            guard()
            ev=list(scope['events'](key))
            c.check(len(ev)==320 and key not in results)
            m.emit=rec=Recorder(key)
            rows=m.run(key,[(x,y) for x,y,*_ in ev],'field')
            guard()
            m.evaluate(key,ev,rows,64)
            c.check(c.count==960*index and len(rec.rows)==320 and rec.pending is None)
            results[key]=score(key,ev,rec.rows)
            print(js([key,ev,rec.rows]),file=out,flush=True)
            guard()
            if index%64==0:print(index,c.count,clock()-start,flush=True)
    c.check(len(results)==256 and c.count==LIMIT and sources()==model['hashes'])
    with gzip.open(P/'rows.jsonl.gz','rt') as f:
        for key in keys:
            k,ev,rows=json.loads(next(f))
            c.check(tuple(k)==key and len(rows)==len(ev)==320)
            guard()
        c.check(not f.read())
    groups=defaultdict(list)
    table={}
    for k,(cnt,v) in results.items():groups[k[:3]].append(v[3]-v[4])
    c.check(len(groups)==16 and all(len(g)==16 for g in groups.values()))
    se=math.sqrt(sum(variance(g)/16 for g in groups.values()))/16
    diff=mean(mean(g) for g in groups.values())
    for cell in (*CELLS,'all'):
        sub=[v for k,v in results.items() if cell=='all' or cell==k[0]]
        totals=Counter()
        for v,_ in sub:totals.update(v)
        table[cell]=dict(counts=totals,brier=[mean(col) for col in zip(*(v for _,v in sub))])
    save('results.json',dict(table=table,delta=diff,se=se,ci=[diff-2.13145*se,diff+2.13145*se],
            runs=list(results.items()),calibration=cal,risk=risk))
    guard()
    hashes={p.name:sha(p) for p in P.iterdir() if p.is_file()}
    save('complete.json',dict(count=c.count,worst=c.worst,minimum=c.minimum,peak=c.peak_working_set(),
          seconds=clock()-start,hashes=hashes))
    guard()
    print(diff,se,c.count,clock()-start,c.peak_working_set())

if __name__=='__main__':
    c.check(sys.argv[1] in ('develop','test') and not (P/'consumed.json').exists())
    deadline=175 if sys.argv[1]=='develop' else 595
    try:(develop if deadline==175 else test)()
    except BaseException:
        save('failed-'+sys.argv[1]+'.json',[c.count,traceback.format_exc()])
        raise
