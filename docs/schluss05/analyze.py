"""External read-only analyses of the sealed run. No field code."""
import gzip,json,hashlib,math,statistics as st,shutil,time,ctypes
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
from itertools import product
P=Path(__file__).parent
def get(s):return json.loads((P/(s+'.json')).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
start=time.perf_counter()
z=get('complete')
def guard():
    mem=(ctypes.c_size_t*12)()
    assert ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1),ctypes.byref(mem),ctypes.sizeof(mem))
    assert mem[1]<256<<20 and time.perf_counter()-start+z['elapsed']<1490
    return mem[1]
def save(name,obj):
    guard()
    b=json.dumps(obj,allow_nan=False,separators=(',',':')).encode()
    assert shutil.disk_usage(P).free>len(b)+(4<<20) and sum(p.stat().st_size for p in P.iterdir())+len(b)<60<<20
    with (P/(name+'.json')).open('xb') as f:assert f.write(b)==len(b)
    assert (P/(name+'.json')).read_bytes()==b
def quant(df,N=512):
    coef=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    lo,hi=0.,10.
    for _ in range(45):
        x=(lo+hi)/2
        y=x/N
        cdf=.5+coef*y/3*math.fsum((1 if i in (0,N) else 4 if i%2 else 2)*(1+(i*y)**2/df)**(-(df+1)/2) for i in range(N+1))
        if cdf<1-.05/6:lo=x
        else:hi=x
    return x
def lower(k,n,a):
    if not k:return 0.
    lo,hi=0.,1.
    for _ in range(48):
        x=(lo+hi)/2
        if sum(math.comb(n,r)*x**r*(1-x)**(n-r) for r in range(k,n+1))<a:lo=x
        else:hi=x
    return x
@lru_cache(None)
def bounds(k,n):
    return [[lower(k,n,a),1-lower(n-k,n,a)] for a in (.025,.025/80)]
used=set()
assert abs(lower(9,9,.025)-.025**(1/9))<1e-12
assert z['count']==860160
for k,v in z['hashes'].items():assert sha((P/k).read_bytes())==v
for k,v in get('consumed')['hashes'].items():assert sha(Path(k).read_bytes())==v
A=['link','last','major','search']
C=defaultdict(Counter);D=defaultdict(Counter);Q=defaultdict(Counter)
runs=[]
matrix=get('matrix')
assert matrix==[list(key)+[n] for key in product('ABN',(1,3),(-1,1),(-1,1)) for n in range(20 if key[0]=='B' else 4)]
def audit(key,seq,arm,rows):
    w,j,a,b,n=key
    H=G=M=K=0
    local=Counter()
    for k,(evt,row) in enumerate(zip(seq,rows,strict=True)):
        path,(u,v),ab,(I,J),sw=evt
        i,x,p,d,y,g,pre,post,L,f,scores,stats,commit=row
        R=a*b*(-1 if I!=J else 1)
        assert not sw and ab==[a,b] and (not x or i==j)
        indirect='X' not in path
        if indirect and u*v:assert u*v==R
        if i==j:assert stats[1:]==[2*G-H,2*K-M,M]
        c=Counter(all=1,total=int(bool(y)))
        if not indirect:c['direct']=int(bool(y))
        else:
            c['offer']=1
            c['hit']=int(bool(y))
            if x:
                c['visible']=1
                c['abstain']=int(not p)
                c['wrong']=int(bool(p and x*p!=R))
                c['loss']=c['wrong']+.5*c['abstain']
                c['fallback']=int(dict(link=False,last=not H,major=2*G==H,search=2*K==M)[arm])
                if arm=='link':
                    z=Q[w]
                    z['n']+=1
                    den=math.comb(H,M)
                    for r in range(max(0,M-H+G),min(G,M)+1):
                        prob=math.comb(G,r)*math.comb(H-G,M-r)/den
                        pred=x*((2*r>M)-(2*r<M)) if 2*r!=M else p
                        slot=d if k%2 or not pred else (2-i)*pred
                        if not pred:slot=(-1,-1,1,1)[k%4]
                        z['matchedHit']+=prob*int(bool(v and slot==(2-i)*v))
                        z['matchedLoss']+=prob*(.5 if not pred else int(x*pred!=R))
                        z['matchedEmpty']+=prob*int(not pred)
                    pr,sl=commit[-1]
                    z['searchHit']+=bool(v and sl==(2-i)*v)
                    z['searchLoss']+=.5 if not pr else int(x*pr!=R)
                    z['searchEmpty']+=not pr
                if arm=='search':
                    prob=K/M if M else .5
                    for part in ('all','M'+str(M),'bin'+str(min(4,int(prob*5)))):
                        t=D[w+'/'+part]
                        t['n']+=1;t['sum']+=prob;t['yes']+=R==1
                        t['sse']+=(prob-int(R==1))**2
                        t['empty']+=not M
                        used.add((K,M))
                        for idx,(lo,hi) in enumerate(bounds(K,M)):
                            t['width'+str(idx)]+=hi-lo
                if y:
                    H+=1;G+=x*y>0
                    if k%2:
                        M+=1;K+=x*y>0
                        c['searchSuccess']=1
        local.update(c)
        for part in ('all','early' if k<64 else 'late','site'+str(j),path,'searchPhase' if k%2 else 'focus'):
            C[w+'/'+arm+'/'+part].update(c)
    local['rate']=local['hit']/local['offer'] if local['offer'] else 0
    local['M']=M;local['K']=K
    return local
with gzip.open(P/'rows.gz','rb') as f:
    it=iter(get('blocks'))
    def read():
        b=next(f)
        assert sha(b[:-1])==next(it)
        return json.loads(b)
    for key in matrix:
        lab,digest,seq=read()
        assert key==lab and len(seq)==320
        trial={}
        for arm in A:
            lab,name,rows=read()
            assert lab==key and name==arm
            trial[arm]=audit(key,seq,arm,rows)
            guard()
        assert len({(r['offer'],r['M'],r['K']) for r in trial.values()})==1
        runs.append([key,trial])
    assert next(f,None) is None and next(it,None) is None
primary={}
for arm in A[:-1]:
    strata=defaultdict(list)
    for (w,j,a,b,n),trial in runs:
        if w=='B':strata[j,a,b].append(trial['search']['rate']-trial[arm]['rate'])
    assert len(strata)==8 and all(len(x)==20 for x in strata.values())
    v=[st.variance(x)/20 for x in strata.values()]
    delta=st.mean(map(st.mean,strata.values()))
    se=math.sqrt(sum(v))/8
    nz=sum(y!=0 for x in strata.values() for y in x)
    res=dict(delta=delta,se=se,nz=nz,direction='open',practical='open',strata={str(k):[st.mean(x),st.stdev(x)] for k,x in strata.items()})
    if se:
        df=sum(v)**2/sum(y*y/19 for y in v)
        t=quant(df)
        assert abs(t-quant(df,1024))<1e-8
        lo,hi=delta-t*se,delta+t*se
        res.update(df=df,t=t,lo=lo,hi=hi)
        if nz>=10:
            res.update(direction='+' if lo>0 else '-' if hi<0 else 'open',practical='+' if lo>.01 else '-' if hi<-.01 else 'equivalent' if lo>-.01 and hi<.01 else 'open')
    primary[arm]=res
    print(arm,{k:v for k,v in res.items() if k!='strata'})
for k,t in C.items():
    for name,num,den in [('coverage','abstain','visible'),('halfLoss','loss','visible'),('yield','hit','offer'),('overall','total','all')]:
        if t[den]:t[name]=(1-t[num]/t[den] if name=='coverage' else t[num]/t[den])
    if t['visible']>t['abstain']:t['conditionalError']=t['wrong']/(t['visible']-t['abstain'])
    if k.endswith('/all'):print(k,*[t[x] for x in 'total direct hit offer visible wrong abstain fallback searchSuccess'.split()])
for k,t in D.items():
    for a,b in [('brier','sse'),('forecast','sum'),('observed','yes')]:t[a]=t[b]/t['n']
    if k.endswith('/all'):print(k,dict(t))
print(dict(Q))
save('trials',runs)
save('secondary',dict(tables=C,calibration=D,matched=Q,intervals={str((k,m)):bounds(k,m) for m in range(81) for k in range(m+1) if (k,m) in used}))
save('primary',primary)
print(guard(),time.perf_counter()-start)
