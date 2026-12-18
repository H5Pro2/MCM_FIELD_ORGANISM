from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung08')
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
def relation(edges,i,k):
 reach={i}
 for _ in range(4):
  for (a,b),z in edges.items():
   if z==1 and reach.intersection((a,b)):reach.update((a,b))
 if k in reach:return 1
 other={k}
 for _ in range(4):
  for (a,b),z in edges.items():
   if z==1 and other.intersection((a,b)):other.update((a,b))
 return 2 if any(z==2 and reach.intersection(ab) and other.intersection(ab) for ab,z in edges.items()) else 0
def edgekey(i,j):return tuple(sorted((i,j)))
def answer(v,b):return {0:0,1:-b,2:b}[v]
with gzip.open(d/'rows.gz') as f:
 for line,digest,key,(seq,p) in zip(f,J('blocks.json'),M['keys'],M['streams'],strict=True):
  assert sha(line[:-1])==digest
  K,seal,rows,z,ends=json.loads(line)
  assert key==K and p==z
  site,w,a,b,r=key
  i,j,k=(2,3,0) if r else (0,1,2)
  ij,jk,ik=edgekey(i,j),edgekey(j,k),edgekey(i,k)
  assert p==(-b if w[0]==w[2] else b)
  c=cost[str(site)]
  ctx={}
  old={}
  writes=[]
  direct={}
  base={}
  last={}
  h=0
  for (_,path,vals),row in zip(seq,rows,strict=True):
   assert row[1]==path and 0<=row[8]<2**48
   if vals[0]:
    c['offers']+=1
    c['full']+=int(bool(row[3]*row[6]))
    c['miss']+=int(row[2]!=site)
   if row[2]!=site:continue
   h=row[8]
   assert not ((h>>(2*P.index(ik)))&3)
   prod=row[3]*row[6]
   if not prod:continue
   assert prod==vals[0]*vals[1]
   if path in ('YX','XZ'):ctx[path]=prod;continue
   if len(ctx)<2:continue
   q=2*int(ctx['YX']>0)+int(ctx['XZ']>0)
   if path=='XY':
    last[q]=prod
    writes.append((q,prod))
   else:
    if q in old:
     y,t=old[q]
     recent=dict(writes[t:])
     if len(recent)==1:
      l,v=next(iter(recent.items()))
      if l!=q and v!=y:direct[edgekey(q,l)]=1 if prod==v else 2
    if len(writes)>=2:
     (l,y),(m,v)=writes[-2:]
     if l==q and m!=q and y!=v:base[edgekey(l,m)]=1 if prod==v else 2
   old[q]=(prod,len(writes))
  edges={edge:(h>>(2*n))&3 for n,edge in enumerate(P)}
  assert all(edges[t]==direct.get(t,0) for t in P)
  c['noIK']+=int(not edges[ik])
  c['ij']+=int(edges[ij]==1+(w[0]!=w[1]))
  c['jk']+=int(edges[jk]==1+(w[1]!=w[2]))
  first,second=edges[ij],edges[jk]
  bv=last.get(i,0)
  truth={(1,1):-bv,(1,2):bv,(2,1):bv}.get((first,second),0)
  for x,end in zip(M['tests'],ends,strict=True):
   at=end[2]==site
   assert end[1]=='YZ' and bool(end[6])==bool(at and end[5]==(2-site)*p*x)
   if w in ('012','010'):
    tag=(site,a,b,r,x)
    pre=(seal,sha(json.dumps(rows).encode()),end[:6],end[9:11],end[-1])
    if w=='012':pairs[tag]=(pre,p)
    else:
     before,y=pairs.pop(tag)
     assert before==pre and y==-p
     c['twins']+=1
   ans=[x*end[4],last.get(k,0),bv,answer(relation({ij:first},i,k),bv),
        answer(relation({jk:second},i,k),bv),answer(relation(base,i,k),bv),
        answer(edges[ik],bv),answer(relation(direct,i,k),bv),truth]
   groups=[(w,1),('all',1)]
   if w not in ('012','010'):groups.extend([('raw',1),('weighted',2 if w=='000' else 1)])
   for arm,v in zip(M['arms'],ans,strict=True):
    for group,n in groups:
     m=stats[f'{site}/{group}/{arm}']
     m['correct']+=n*(v==p)
     m['wrong']+=n*bool(v and v!=p)
     m['open']+=n*(not v)
     if arm=='active':
      m['fixedHit']+=n*bool(v and end[6])
      m['fallback']+=n*bool(not v and end[6])
      m['miss']+=n*(not at)
assert not pairs
result=dict(cost=cost,stats=stats)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 for key,m in stats.items():
  if '/raw/' in key or '/weighted/' in key or key.endswith('/active'):print(key,dict(m))
