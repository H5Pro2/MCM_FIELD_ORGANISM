"""Post-run evaluation, no generator or integration."""
import json,gzip,hashlib,statistics,shutil
from collections import Counter,defaultdict
from pathlib import Path
P=Path(__file__).parent
def get(n):return json.loads((P/(n+'.json')).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
z=get('complete')
assert z['count']==368640
for name,h in z['hashes'].items():assert sha((P/name).read_bytes())==h
for name,h in get('consumed')['hashes'].items():assert sha(Path(name).read_bytes())==h
C=defaultdict(Counter)
pairs=[];trials=[]
def edge(path):return -1 if 'X' not in path else int('Z' in path)
def summarize(key,seq,arm,t,order,rows):
    cell,j,a,b,E,n=key
    e=int(E=='XZ')
    h=C[cell+arm]
    h['runs']+=1
    cuts=[k for k in range(320) if seq[k][4]]+[320]
    for k,row in enumerate(rows):
        path,vals,ab,noise,sw=seq[k]
        i,x,p,d,y,g,pre,post,*_=row
        typ='I' if edge(path)<0 else 'E' if edge(path)==e else 'F'
        stage='early' if k<64 else 'late'
        h[stage+typ+'n']+=1
        h[stage+typ]+=bool(y)
        h['total']+=bool(y)
        h['both']+=bool(y*x)
        h['indirect']+=bool(y and typ=='I')
        h['search']+=bool(y and k%2)
        h['wrongF']+=int(post[1-e]*ab[1-e]<0)
        h['wrongE']+=int(post[e]*ab[e]<0)
        if g and x*y*pre[edge(path)]<0:
            h['counter']+=1
            h['validCounter']+=x*y==ab[edge(path)]
        if g and pre[edge(path)]*ab[edge(path)]>0 and post[edge(path)]*ab[edge(path)]<0:
            h['false'+typ]+=1
    if t is not None:
        h['tests']+=1
        h['earlyTests']+=t<64
        path,vals,ab,noise,sw=seq[t]
        i,x,p,d,y,g,pre,post,*_=rows[t]
        q=edge(path);role='E' if q==e else 'F'
        h['tests'+role]+=1
        h['read'+role]+=bool(g)
        h['good'+role]+=x*y==ab[q]
        h['newCorrect'+role]+=pre[q]*ab[q]<0 and post[q]*ab[q]>0
        if pre[q]*ab[q]>0 and post[q]*ab[q]<0:
            h['error'+role]+=1
            end=next((k for k in cuts if k>t),320) if q==e else 320
            back=next((k for k in range(t+1,end) if rows[k][7][q]*ab[q]>0),None)
            C[cell+arm+'restore'][str(None if back is None else back-t)]+=1
            h['errorTime']+=(end if back is None else back)-t
    for a0,b0 in zip(cuts,cuts[1:]):
        r=seq[a0][2][e]
        prior=rows[a0][6][e]*r>0
        was=any(v[2][e]==r for v in seq[:a0])
        f=seq[a0][2][1-e]
        def ok(k):return rows[k][7][e]*r>0
        def keep(k):return rows[k][7][1-e]*f>0
        fixed=next((k-a0 for k in range(a0,b0) if ok(k)),None)
        seen=next((k-a0 for k in range(a0,b0) if edge(seq[k][0])==e and rows[k][1]*rows[k][4]==r),None)
        for group in ['all','prior' if prior else 'need','return' if was else 'initial']:
            g=C[cell+arm+group]
            g['n']+=1
            g['end' if b0==320 else 'switch']+=1
            if rows[a0][6][1-e]*f>0:
                g['held']+=1
                loss=next((k for k in range(a0,b0) if not keep(k)),None)
                if loss is not None:
                    g['loss']+=1;g['regain']+=any(keep(k) for k in range(loss+1,b0))
            for lab,duration in [('correct',fixed),('seen',seen)]:
                g[lab+str(duration)]+=1
                g[lab+('by8' if duration is not None and duration<8 else 'limited8' if b0-a0<8 else 'open8')]+=1
    return h

def differences(cell,seq,arms,method,ref):
    a=arms[method];b=arms[ref]
    h=C[cell+method+'-'+ref]
    T=sorted(set(t for t in (a[0],b[0]) if t is not None))
    diff=0
    for k,(x,y) in enumerate(zip(a[2],b[2],strict=True)):
        d=int(bool(x[4]))-int(bool(y[4]))
        if not d:continue
        diff+=d
        assert T and k>=T[0]
        typ='D' if edge(seq[k][0])>=0 else 'I'
        stage='at' if k in T else 'after' if k>max(T) else 'between'
        h[stage+typ+('win' if d>0 else 'loss')]+=1
        h['net']+=d
    return diff
with gzip.open(P/'rows.gz','rb') as f:
    hashes=iter(get('blocks'))
    def read():
        data=next(f)
        assert sha(data[:-1])==next(hashes)
        return json.loads(data)
    for pair in get('matrix'):
        cell=pair[0][0]
        worlds=[]
        for key in pair:
            label,digest,seq=read()
            assert label==key
            worlds.append(seq)
        runs=[{},{}]
        for arm in ('link','warn','rank'):
            for side,key in enumerate(pair):
                label,name,goal,t,order,rows=read()
                assert label==key and name==arm
                if arm=='rank':assert goal==runs[1-side]['warn'][1]
                runs[side][arm]=(t,order,rows)
                summarize(key,worlds[side],arm,t,order,rows)
        tally=Counter()
        for key,seq,arms in zip(pair,worlds,runs,strict=True):
            for m,r in [('warn','link'),('rank','link'),('warn','rank')]:
                tally[m+'-'+r]+=differences(cell,seq,arms,m,r)
            trials.append([key,{k:[t,o,sum(bool(x[4]) for x in rows)] for k,(t,o,rows) in arms.items()}])
        pairs.append([pair,tally])
    assert next(f,None) is None and next(hashes,None) is None
for cell in 'SW':
    for k in ('link','warn','rank','warn-link','rank-link','warn-rank'):
        h=C[cell+k]
        print(cell,k,dict(h))
        if '-' in k:
            d=[x[k] for pair,x in pairs if pair[0][0]==cell]
            assert len(d)==32 and sum(d)==h['net']
            print('pairs +0-',sum(x>0 for x in d),d.count(0),sum(x<0 for x in d))
decision=[C['Wwarn']['total']>C['Wlink']['total'],C['Wwarn']['total']>C['Wrank']['total'],C['Wwarn']['indirect']>C['Wlink']['indirect'],C['Slink']['total']-C['Swarn']['total']<64]
data=json.dumps(dict(results=C,pairs=pairs,trials=trials,criteria=decision),separators=(',',':')).encode()
assert shutil.disk_usage(P).free>len(data)+2**21 and sum(p.stat().st_size for p in P.iterdir())+len(data)<30*2**20
with (P/'analysis.json').open('xb') as f:f.write(data)
print(decision)
