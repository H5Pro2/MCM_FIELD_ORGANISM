from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung28')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
import runpy
globals().update({k:v for k,v in runpy.run_path(str(d/'reference.py')).items() if not k.startswith('_')})
def single(s):return next(iter(s)) if len(s)==1 else None
def norm(a):return json.loads(json.dumps(a))
from math import prod
def check(seq,rows,j):
 for (_,p,(u,v)),r in zip(seq,rows,strict=True):
  assert r[1]==p and 0<=r[8]<1<<88
  if u:
   assert r[2]==j and r[3]==u and r[6]==(v if (2-j)*v==r[5] else 0)
def direct(x,l):
 return l[1]*prod(x[q] for q in l[0])
stats=defaultdict(Counter)
audit=[]
idx=iter(J('blocks.json'))
with gzip.open(d/'rows.gz') as f:
 def block():
  data=next(f).rstrip(b'\n')
  assert sha(data)==next(idx)
  return json.loads(data)
 for node,plan in zip(M['streams'],M['expected'],strict=True):
  j,w,seq,tails=node
  assert norm(flight(node))==plan
  c=stats[str(j)]
  site,world,seal,H,rows=block()
  assert (site,world)==(j,w)
  check(seq,rows,j)
  a,b,k,s,t=worlds[w]
  base=[a,b,s]
  kid=[k,6,t]
  train={}
  events=[]
  for pos,full,n,opts in plan:
   r=rows[pos]
   p=r[1]
   (_,address),(v,parent,l,prior),(post,L,U)=r[-1]
   assert bool(r[6])==full and post==[n,opts] and address==r[5]
   x=tuple(v[:6])
   assert x==(D if p=='XZ' else D[::-1])[len(events)%7]
   if p=='YZ':
    assert parent==base and v[6]==s*x[a]*x[b]
    c['parentReads']+=1
    if full:train[x]=r[3]*r[6]
   c[p+'Full']+=int(full)
   events.append([pos,p,full,prior[0],n,len(opts),L,U])
  c['chains']+=int(L==base and U==kid)
  triples=[(u,z) for u in combinations(range(6),3) for z in (-1,1) if all(direct(x,(u,z))==y for x,y in train.items())]
  assert len(triples)==1
  law=triples[0]
  diag=([i for i in range(6) if train[D[i+1]]!=train[D[0]]],train[D[0]])
  audit.append([j,w,events,law,diag])
  for tail,(x,u) in zip(tails,product(X,(-1,1)),strict=True):
   parentseal,childseal,src,r,arms=block()
   assert parentseal==seal
   check(tail,src+[r],j)
   y=tail[-1][2][1]*u
   v,parent,l,_=r[-1][1]
   assert v==list(x)+[s*x[a]*x[b]] and parent==base and l==kid
   assert arms['copy'][1]==r[-1][:2]
   c['fixed']+=int(bool(r[4] and r[6]))
   c['single']+=int(x[0]==y)
   c['pair']+=int(x[0]*x[1]==y)
   c['h']+=int(v[6]==y)
   c['diag']+=int(direct(x,diag)==y)
   c['exact']+=int(train.get(x)==y)
   inv=tuple(-q for q in x)
   if inv in train:c['inverse']+=int(-train[inv]==y)
   else:c['novelFixed']+=int(bool(r[4] and r[6]))
   for arm,(word,((pred,addr),detail)) in arms.items():
    c[arm+'Direct']+=int(direct(x,law)==y)
    c[arm+('Open' if not pred else 'Right' if addr==(2-j)*u*y else 'Wrong')]+=1
    if arm in ('remove','change','reload'):assert word>>80==0 and (word>>12)&((1<<60)-1)==0
    if arm in ('missing','recover'):assert word>>72==arms['copy'][0]>>72
  assert len(train)==7
 assert next(f,None) is None and next(idx,None) is None
result=dict(stats=stats,audit=audit)
if __name__=='__main__':
 assert norm(result)==J('analysis.json')
 print(stats)
