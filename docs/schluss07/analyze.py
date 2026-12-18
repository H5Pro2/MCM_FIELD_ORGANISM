"""Read sealed records only. Run from workspace, Python without -O."""
import math,json,hashlib,gzip
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
P=Path('docs/schluss05')
def get(n):return json.loads((P/(n+'.json')).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
for name,h in get('complete')['hashes'].items():assert sha((P/name).read_bytes())==h
def lower(k,n,a):
    if not k:return 0.
    lo,hi=0.,1.
    for _ in range(48):
        x=(lo+hi)/2
        if sum(math.comb(n,r)*x**r*(1-x)**(n-r) for r in range(k,n+1))<a:lo=x
        else:hi=x
    return x

@lru_cache(None)
def ci(k,n):
    assert 0<=k<=n<=80
    return lower(k,n,.025/240),1-lower(n-k,n,.025/240)
def orient(l,u):return 1 if u<.5 else -1 if l>.5 else 0
def sg(x):return int(x>0)-int(x<0)
arms=['link','last','major','search']
C=defaultdict(Counter)
events=[]
def audit(key,seq,arm,rows):
    w,j,*_=key
    mem=defaultdict(lambda:[0,0,0,0])
    timeline=[]
    for k,(evt,row) in enumerate(zip(seq,rows,strict=True)):
        path,(u,v),*_=evt
        i,x,p,d,y,g,pre,post,L,f,scores,stats,commit=row
        e=''.join(sorted(path))
        (a,b),(c,h)=[ci(*mem[i,r][:2]) for r in ('XY','XZ','YZ') if r!=e]
        ni,N,last,major=mem[i,e]
        l,r=ci(ni,N)
        lo=max(0,a-h,c-b);hi=min(1,b+h,2-a-c)
        low,high=max(lo,l),min(hi,r)
        direct,other=orient(l,r),orient(lo,hi)
        conflict=low>high
        q=0 if conflict else orient(low,high)
        assert conflict or q==(direct or other)
        alt=(2-i)*x*q if q and x and k%2==0 else None
        assert x==(u if i==j else 0) and y==(v if i==j and d==(2-i)*v else 0)
        if e=='YZ' and x:assert stats==[last,major,N-2*ni,N]
        timeline.append((i,x,ni,N,q))
        t=C['access/'+arm+'/'+w+'/'+e]
        t['offers']+=1
        if x:
            t['visible']+=1
            t['conflict']+=conflict
            t['plus']+=q==1;t['minus']+=q==-1
            t['empty']+=not q and not conflict
            t['direct']+=bool(direct);t['other']+=bool(other)
            t['narrow']+=not conflict and (low>l+1e-12 or high<r-1e-12)
            if not k%2:
                t['focus']+=1;t['secured']+=bool(q)
                if q:
                    events.append([key,arm,k,e,q,ni,N,d,alt,int(bool(y)),int(v==(2-i)*alt)])
            for label,slot in [('actual-'+arm,d)]+([] if arm!='link' else [('same-'+name,commit[idx][1]) for idx,name in enumerate(arms[:3])]):
                if k%2:continue
                z=C[label+'/'+w+'/'+e]
                z['focus']+=1
                if alt is None:continue
                z['secured']+=1
                if alt!=slot:
                    z['changed']+=1
                    z['win' if v==(2-i)*alt else 'loss' if v else 'zero']+=1
            if arm=='link':
                for name,signal in [('last',last),('major',major)]:
                    if k%2:continue
                    slot=(2-i)*x*sg(signal) if signal else d
                    if e=='YZ':assert slot==commit[arms.index(name)][1]
                    z=C['pair-'+name+'/'+w+'/'+e]
                    z['focus']+=1
                    if alt is not None and alt!=slot:
                        z['changed']+=1;z['win' if v==(2-i)*alt else 'loss' if v else 'zero']+=1
        if x*y:
            m=mem[i,e]
            m[2]=x*y;m[3]+=x*y
            if k%2:m[0]+=int(x*y<0);m[1]+=1
    return timeline
with gzip.open(P/'rows.gz','rb') as f:
    it=iter(get('blocks'))
    def read():
        b=next(f)
        assert sha(b[:-1])==next(it)
        return json.loads(b)
    for key in get('matrix'):
        lab,digest,seq=read()
        assert key==lab and len(seq)==320
        for arm in arms:
            lab,name,rows=read()
            assert key==lab and name==arm
            line=audit(key,seq,arm,rows)
            if arm=='link':ref=line
            else:assert ref==line
    assert next(f,None) is None and next(it,None) is None
for name,t in sorted(C.items()):
    if name.startswith('access/link') or t['changed']:print(name,dict(t))
print(len(events),len({tuple(z[0]) for z in events}))
with Path('docs/schluss07/results.json').open('x') as out:json.dump(dict(tables=C,focus=events),out,separators=(',',':'))
