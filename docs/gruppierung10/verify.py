from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung10')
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
sys.path.insert(0,str(Path.cwd()))
sys.path.insert(0,str(Path.cwd()/'src'))
from tests import research_gruppierung08 as old
from itertools import product
W=[w for w in product(range(4),repeat=4) if not w[0] and all(w[n]<=max(w[:n])+1 for n in range(1,4))]
assert len(W)==15
def consensus(seq):
 s=set(seq)
 return next(iter(s)) if len(s)==1 else 0
def ref(events):
 out=[]
 for w in W:
  h={}
  for path,q,p in events:
   if path=='YZ' and h.get(w[q]) and h[w[q]]!=p:break
   h[w[q]]=p
  else:out.append((w,h.get(w[0],0)))
 return out
def local(h):
 return [m for n,m in enumerate(range(1,16,2)) if ((h>>(2*n))&3)!=3]
audit=[]
with gzip.open(d/'rows.gz') as f:
 for line,digest,key,(seq,p) in zip(f,J('blocks.json'),M['keys'],M['streams'],strict=True):
  assert sha(line[:-1])==digest
  K,seal,rows,z,ends=json.loads(line)
  assert key==K and p==z
  site,v,a,b=key
  c=cost[str(site)]
  ctx={}
  events=[]
  h8=0
  h=0
  for (_,path,vals),row in zip(seq,rows,strict=True):
   assert row[1]==path and 0<=row[8]<2**68
   if vals[0]:
    c['offers']+=1
    c['full']+=int(bool(row[3]*row[6]))
    c['miss']+=int(row[2]!=site)
    c[path+'Null']+=int(not row[6])
   if row[2]!=site:continue
   h=row[8]
   prod=row[3]*row[6]
   if prod:
    assert prod==vals[0]*vals[1]
    h8=old.update(h8,path,prod)
   if not row[3]:continue
   if path in ('YX','XZ'):ctx[path]=prod
   elif len(ctx)==2 and (path=='XY' or prod):
    q=2*int(ctx['YX']>0)+int(ctx['XZ']>0)
    events.append((path,q,prod))
  masks=local(h)
  # A updates never delete candidates. Check after the second full T as well.
  diagnoses=[row for row in rows if row[1]=='YZ' and row[3]*row[6]]
  if len(diagnoses)==2:assert local(diagnoses[-1][8])==masks
  rel=consensus(1 if m&2 else -1 for m in masks)
  rel8={0:0,1:1,2:-1}[h8&3]
  possible=ref(events)
  expected=consensus(y for w,y in possible)
  simple=loose=guarded=0
  if len(events)==6:
   u,y,k,t,first,last=[e[2] for e in events]
   if k:
    if t!=k and events[2][1]==events[-1][1]:loose=first
    if y==k and t!=y:simple=first
    if y!=k and t!=u and t!=k:simple=-first
   # Two different writers or unknown A invalidate 07 in these histories.
   guarded=0 if events[1][1]!=events[2][1] or not k else loose
  audit.append([key,masks,rel,rel8,[w for w,y in possible],expected])
  for x,end in zip(M['tests'],ends,strict=True):
   at=end[2]==site
   assert end[1]=='YZ' and bool(end[6])==bool(at and end[5]==(2-site)*p*x)
   if v>=3:
    tag=(site,v>=5,a,b,x)
    pre=(seal,sha(json.dumps(rows).encode()),end[:6],end[9:11],end[-1])
    if v in (3,5):pairs[tag]=(pre,p)
    else:
     before,y0=pairs.pop(tag)
     assert before==pre and y0==-p
     c['twins']+=1
   oldpred=old.choose(site,x,'YZ',len(seq)%4,h8)[0][0]*x
   ans=[x*end[4],guarded,oldpred,simple,expected,loose]
   for arm,y0 in zip(M['arms'],ans,strict=True):
    for group in ('all',str(v)):
     m=stats[f'{site}/{group}/{arm}']
     m['correct']+=int(y0==p)
     m['wrong']+=int(bool(y0 and y0!=p))
     m['open']+=int(not y0)
     if arm=='active':
      m['fixedHit']+=int(bool(y0 and end[6]))
      m['fallback']+=int(bool(not y0 and end[6]))
      m['miss']+=int(not at)
assert not pairs
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 for key,m in stats.items():
  if '/all/' in key or key.endswith('/active') or key.endswith('/08'):print(key,dict(m))
