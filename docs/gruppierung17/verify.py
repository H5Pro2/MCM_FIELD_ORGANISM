from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung17')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
from itertools import product
from copy import deepcopy
arms=M['arms']
stats=defaultdict(Counter)
cost=defaultdict(Counter)
audit=[]
def sign(x):return int(x>0)-int(x<0)
def consensus(m,z):
 vals={z[j] for j in m}
 return vals.pop() if len(vals)==1 else 0
U=set(range(3))
def bits(m):return sum(1<<j for j in m)
def indices(n):return {j for j in U if n&(1<<j)}
table={}
for m,g in product(range(8),repeat=2):
 a,b=indices(m),indices(g)
 table[m,g]=bits(a|b if len(a)==1 and a.isdisjoint(b) else a&b)
def controls(hist,z):
 rigid,mask,instant,reset=[U.copy() for _ in range(4)]
 w=[0]*3
 exact={}
 inv={}
 state=7
 for i,(v,t) in enumerate(hist):
  good={j for j in U if v[j]==t}
  if i<4:rigid &= good
  mask &= good
  instant=(instant&good) or good
  reset=(reset&good) or U.copy()
  w=[b+t*x for b,x in zip(w,v)]
  exact[v]=inv[v]=t
  inv[tuple(-x for x in v)]=-t
  state=table[state,bits(good)]
 return [consensus(rigid,z),sign(sum(a*b for a,b in zip(w,z))),consensus(mask,z),
         exact.get(z,0),inv.get(z,0),consensus(instant,z),consensus(reset,z),consensus(indices(state),z)],state

idx=iter(J('blocks.json'))
with gzip.open(d/'rows.gz') as f:
 for key,nodes in zip(M['keys'],M['streams'],strict=True):
  site,a=key
  c=cost[str(site)]
  states={'':([],None)}
  for name,parent,expected,seq,targets in nodes:
   line=next(f)
   assert sha(line[:-1])==next(idx)
   K,N,par,seal,rows,ends=json.loads(line)
   history,prev=states[parent]
   assert K==key and N==name and (prev is None or prev==par)
   history=history.copy()
   src={'YX':[],'XZ':[]}
   entries=[]
   contacts=[]
   def trends():return [v[-1]*v[-2] for v in src.values()]
   for (_,path,vals),r in zip(seq,rows,strict=True):
    assert r[1]==path and 0<=r[8]<2**23
    if not vals[0]:
     assert r[3]==r[6]==0
     continue
    assert r[2]==site and r[3]==vals[0]
    c['offers']+=1
    t=r[3]*r[6]
    c['full']+=int(bool(t))
    if path=='YZ':
     contacts.append(r)
     continue
    assert t==vals[0]*vals[1] and t
    if path in src:src[path].append(t)
    else:entries.append((t,trends()))
   z=[entries[-1][0]]
   for j,b in enumerate(trends()):
    only,=[v for v,l in entries if l[j]==b]
    z.append(only)
   assert z==expected
   z=tuple(z)
   passive,m=controls(history,z)
   pre=consensus(indices(m),z)
   if contacts:
    assert len(contacts)==2 and sum(bool(r[6]) for r in contacts)==1
    assert contacts[0][-1][1:]==[pre,list(z),m]
    t=sum(r[3]*r[6] for r in contacts)
    history.append((z,t))
    after=controls(history,z)[1]
    assert contacts[-1][8]>>20==after
    audit.append([key,name,z,m,pre,t,after])
    if not name.startswith('D'):
     c['firstWrong' if pre and pre!=t else 'correct' if pre else 'open']+=1
   else:
    assert name=='L' or targets
    assert rows[-1][8]>>20==m
   states[name]=(history,seal)
   assert len(ends)==2*len(targets)
   if name=='Lx':
    for u,v in zip(ends[:2],ends[2:],strict=True):
     assert u[:6]==v[:6] and u[-1]==v[-1] and u[8]==v[8]
   for i,p in enumerate(targets):
    for x,r in zip(M['tests'],ends[2*i:2*i+2],strict=True):
     assert r[2]==site and r[3]==x and r[-1][1:]==[pre,list(z),m]
     assert r[4]*x==pre and bool(r[6])==(r[5]==(2-site)*p*x)
     c['fixed']+=int(bool(pre and r[6]))
     c['wrong']+=int(bool(pre and pre!=p))
     c['abstain']+=int(not pre)
     c['fallback']+=int(bool(not pre and r[6]))
    for arm,y in zip(arms,[pre]+passive,strict=True):
     for label in ('all',name[0]):
      k=stats[f'{site}/{a}/{label}/{arm}']
      k['right']+=int(y==p)
      k['wrong']+=int(bool(y and y!=p))
      k['open']+=int(not y)
      k['hits']+=2*int(y==p)+int(not y)
 assert next(f,None) is None and next(idx,None) is None
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 for k,v in stats.items():
  if '/all/' in k:print(k,dict(v))
