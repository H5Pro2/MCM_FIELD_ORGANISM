from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung06')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
from itertools import combinations
P=list(combinations(range(4),2))
W=[w for j,w in M['keys'] if j==1]
stats=defaultdict(Counter)
cost=defaultdict(Counter)
timing=[]
cuts=defaultdict(Counter)
blocks=iter(J('blocks.json'))
def decode(h):
 return [(h>>(2*i))&3 for i in range(6)]
def valid(r):
 return [w for w in W if all(not z or z==1+(w[a]!=w[b]) for (a,b),z in zip(P,r))]
def relation(r,a,b):
 g=[{i} for i in range(4)]
 for (i,k),z in zip(P,r):
  if z==1:
   u=g[i]|g[k]
   for t in u:g[t]=u
 if b in g[a]:return -1
 if any(z==2 and ((i in g[a] and k in g[b]) or (k in g[a] and i in g[b])) for (i,k),z in zip(P,r)):return 1
 return 0
def unique(v):
 s=set(v)
 return next(iter(s)) if len(s)==1 else 0
def replay(rows):
 ctx={}
 L=[]
 for r in rows:
  p=r[3]*r[6]
  if not p:continue
  path=r[1]
  if path in ('YX','XZ'):ctx[path]=p
  elif len(ctx)==2:L.append((path,2*int(ctx['YX']>0)+int(ctx['XZ']>0),p))
 return L
def refs(L,a):
 out=[]
 for w in W:
  mem={}
  for path,k,p in L:
   if path=='YZ' and mem.get(w[k],p)!=p:break
   mem[w[k]]=p
  else:out.append((len(set(w)),mem.get(w[a],0)))
 return unique(p for n,p in out),unique(p for n,p in out if n==2)
with gzip.open(d/'rows.gz') as f:
 def read():
  line=next(f)
  assert sha(line[:-1])==next(blocks)
  return json.loads(line)
 def audit(seq,rows,part):
  for (_,path,vals),r in zip(seq,rows,strict=True):
   assert r[1]==path and 0<=r[8]<2**33
   if vals[0]:
    c=cost[str(j)+part]
    c['offers']+=1
    c['full']+=int(bool(r[3]*r[6]))
    c['miss']+=int(r[2]!=j)
    if r[3]*r[6]:assert r[3]*r[6]==vals[0]*vals[1]
 for key,(seq,branches) in zip(M['keys'],M['streams'],strict=True):
  j,w=key
  k,h,rows=read()
  assert k==key
  audit(seq,rows,'root')
  number=partition=None
  R=[0]*6
  n=0
  for tick,row in enumerate(rows,1):
   if row[2]!=j:continue
   n+=int(row[1]=='YZ' and bool(row[3]*row[6]))
   if decode(row[8])==R:continue
   R=decode(row[8])
   V=valid(R)
   if len(set(len(set(x)) for x in V))==1 and number is None:number=(tick,n)
   if len(V)==1 and partition is None:partition=(tick,n)
  exact=valid(R)==[w]
  timing.append(dict(site=j,world=w,number=number,partition=partition,exact=exact,edges=R))
  stats[str(j)+'/learn']['exact']+=int(exact)
  for q,(tail,p) in enumerate(branches,1):
   k,m,parent,seal,log,z,ends=read()
   assert (k,m,parent,z)==(key,q,h,p)
   audit(tail,log,'branch')
   a,b=P[q-1]
   assert p==(-1 if w[a]==w[b] else 1)
   L=replay(rows+log)
   ref,two=refs(L,a)
   last={i:v for path,i,v in L if path=='XY'}
   newest=next((v for path,i,v in reversed(L) if path=='XY'),0)
   reduced=R.copy()
   reduced[q-1]=0
   omit=relation(reduced,a,b)
   assert omit==unique(-1 if x[a]==x[b] else 1 for x in valid(reduced))
   for x,r in zip(M['tests'],ends,strict=True):
    at=r[2]==j
    assert r[1]=='YZ' and bool(r[6])==bool(at and r[5]==(2-j)*x*p)
    pred=[r[4]*x,last.get(a,0),newest,two,ref,{0:0,1:-1,2:1}[R[q-1]],omit]
    for name,y in zip(M['arms'],pred,strict=True):
     c=stats[str(j)+'/'+name]
     d=cuts[f'{j}/{len(set(w))}/{a}{b}/{name}']
     for t in (c,d):
      t['correct']+=int(y==p)
      t['wrong']+=int(y==-p)
      t['open']+=int(not y)
      if name=='active':
       t['fixedHit']+=int(bool(r[6] and y))
       t['fallback']+=int(bool(r[6] and not y))
       t['offsite']+=int(not at)
 assert next(f,None) is None and next(blocks,None) is None
result=dict(cost=cost,stats=stats,timing=timing,cuts=cuts)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 for k,v in stats.items():print(k,dict(v))
 print([(a['site'],a['world'],a['number'],a['partition']) for a in timing])
