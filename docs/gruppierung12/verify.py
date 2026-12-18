from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung12')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
from itertools import combinations
P=list(combinations(range(4),2))
stats=defaultdict(Counter)
cost=defaultdict(Counter)
pairs={}
import sys
sys.path[:0]=[str(Path.cwd()),str(Path.cwd()/'src')]
from tests import research_gruppierung10 as old
def sign(x):return int(x>0)-int(x<0)
def dot(w,z):return sign(sum(x*y for x,y in zip(w,z)))
def replay(rows):
 hist={'YX':[],'XZ':[]}
 av=[]
 train=[]
 h10=0
 w=[0]*3
 def trends():
  return [a[-2]*a[-1] for a in hist.values()] if all(len(a)>=2 for a in hist.values()) else None
 def features():
  t=trends()
  if not t or len(av)<2 or not all(a[1] for a in av[-2:]):return [0]*3
  (x,m),(y,n)=av[-2:]
  return [(y-x)//2]+[(x*m[i]+y*n[i])*t[i]//2 for i in range(2)]
 for r in rows:
  path=r[1]
  p=r[3]*r[6]
  if not p:continue
  h10=old.update(h10,path,p)
  if path in hist:hist[path].append(p)
  if path=='XY':av.append((p,trends()))
  if path=='YZ':
   z=features()
   assert r[-1][2]==w
   train.append((tuple(z),p))
   w=[a+b*p for a,b in zip(w,z)]
 return train,w,features(),h10
audit=[]
idx=iter(J('blocks.json'))
with gzip.open(d/'rows.gz') as f:
 def read():
  line=next(f)
  assert sha(line[:-1])==next(idx)
  return json.loads(line)
 def check(seq,rows,part):
  c=cost[str(site)+part]
  for (_,path,vals),r in zip(seq,rows,strict=True):
   assert r[1]==path and 0<=r[8]<2**28
   if vals[0]:
    c['offers']+=1
    c['full']+=int(bool(r[3]*r[6]))
    c['miss']+=int(r[2]!=site)
    if r[3]*r[6]:assert r[3]*r[6]==vals[0]*vals[1]
 for key,(seq,branches) in zip(M['keys'],M['streams'],strict=True):
  site,law=key
  K,seal,rows=read()
  assert K==key
  check(seq,rows,'train')
  train,w,_,_=replay(rows)
  audit.append([key,train,w])
  for q,(tail,p) in enumerate(branches,1):
   K,n,parent,child,log,target,ends=read()
   assert (K,n,parent,target)==(key,q,seal,p)
   check(tail,log,'test')
   _,ww,z,h10=replay(rows+log)
   assert w==ww
   tab=dict(train)
   diag={(1,-1):0,(-1,1):1,(-1,-1):2}.get((tab.get((1,-1,-1)),tab.get((-1,1,-1))))
   bit=int(tab.get((1,-1,-1))==1)
   for x,r in zip(M['tests'],ends,strict=True):
    at=r[2]==site
    assert r[1]=='YZ' and bool(r[6])==bool(at and r[5]==(2-site)*p*x)
    if at:assert (r[-1][1] or [0]*3)==z and r[-1][2]==w and r[4]*x==dot(w,z)
    seen=([row[1:4]+row[5:7] for row in log],r[1:4],r[8]&65535,z)
    same=seen==pairs.setdefault((site,q,x),seen)
    c=cost[str(site)+'inputs']
    c['same']+=int(same)
    c['expectedZ']+=int(z==M['test'][q-1])
    y10=old.choose(site,x,'YZ',(len(seq)+len(log))%4,h10)[0][0]*x
    pred=[r[4]*x,*z,y10,sign(sum(z)),z[0 if bit else 1],0,train[-1][1] if train else 0,
          z[diag] if diag is not None else 0,-tab.get(tuple(-y for y in z),0),
          dot(w[1:]+w[:1],z),dot(w[2:]+w[:2],z)]
    for arm,y in zip(M['arms'],pred,strict=True):
     m=stats[str(site)+'/'+arm]
     m['correct']+=int(y==p)
     m['wrong']+=int(bool(y and y!=p))
     m['open']+=int(not y)
     m['changed']+=int(y!=pred[0])
     m['conflictCorrect']+=int(q>1 and y==p)
     if arm=='active':
      m['fixedHit']+=int(bool(r[6] and y))
      m['conflictHit']+=int(bool(q>1 and r[6] and y))
      m['fallback']+=int(bool(not y and r[6]))
      m['miss']+=int(not at)
 assert next(f,None) is None and next(idx,None) is None
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 print([(k,w) for k,t,w in audit])
 for k,m in stats.items():print(k,dict(m))
