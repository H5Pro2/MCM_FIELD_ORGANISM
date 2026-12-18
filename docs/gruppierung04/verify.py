from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung04')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
stats=defaultdict(Counter)
cost=defaultdict(Counter)
cuts=defaultdict(Counter)
blocks=iter(J('blocks.json'))
with gzip.open(d/'rows.gz') as f:
 def read():
  line=next(f)
  assert sha(line[:-1])==next(blocks)
  return json.loads(line)
 def audit(seq,rows):
  for (_,path,vals),r in zip(seq,rows,strict=True):
   assert r[1]==path
   if vals[0]:
    c=cost[str(j)]
    c['offers']+=1
    c['full']+=int(bool(r[3]*r[6]))
    c['miss']+=int(r[2]!=j)
    if r[3]*r[6]:assert r[3]*r[6]==vals[0]*vals[1]
 for key,(seq,branches) in zip(M['keys'],M['streams'],strict=True):
  j,u,v,s,t,rev=key
  k,h,rows=read()
  assert k==key
  audit(seq,rows)
  for q,(tail,p) in enumerate(branches,1):
   k,n,parent,seal,log,z,ends=read()
   assert (k,n,parent,z)==(key,q,h,p)
   audit(tail,log)
   older=int(((u,v)[q-1]==1) != bool(rev))
   conflict=int(s!=t)
   assert p==(s if (u,v)[q-1]==1 else t)
   for x,r in zip(M['tests'],ends,strict=True):
    assert r[1]=='YZ'
    at=r[2]==j
    ans=r[-1][1] if at else [0]*len(M['arms'])
    assert r[4]==x*ans[0] and bool(r[6])==bool(at and r[5]==(2-j)*x*p)
    tag=f'{j}/order{rev}/q{q}/rank{(2+q if older else 1)}/conflict{conflict}'
    for name,y in zip(M['arms'],ans,strict=True):
     c=stats[str(j)+'/'+name]
     c['correct']+=int(y==p)
     c['wrong']+=int(y==-p)
     c['open']+=int(not y)
     if name=='active':
      for b in (c,cuts[tag]):
       b['offers']+=1
       b['hit']+=int(bool(r[6]))
       b['fixedHit']+=int(bool(r[6] and y))
       b['fallback']+=int(bool(r[6] and not y))
       b['offsite']+=int(not at)
       b['olderConflictFixed']+=int(bool(older and conflict and y and r[6]))
      if at:
       c['identified']+=int(len(r[-1][2][0])==1)
       c['omitTmultiple']+=int(len(r[-1][2][1])>1)
       c['emptySource']+=int(not r[-1][2][3])
 assert next(f,None) is None and next(blocks,None) is None
result=dict(cost=cost,stats=stats,cuts=cuts)
if __name__=='__main__':
 assert result==J('analysis.json')
 print(dict(cost))
 for k,v in stats.items():print(k,dict(v))
