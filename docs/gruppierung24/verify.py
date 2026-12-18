from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung24')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
from itertools import combinations
P=list(combinations(range(6),2))
stats=defaultdict(Counter)
cost=defaultdict(Counter)
audit=[]
idx=iter(J('blocks.json'))
roles=['XY','YX','XZ']
def check(seq,rows):
 for (_,path,vals),r in zip(seq,rows,strict=True):
  assert path==r[1] and 0<=r[8]<1<<137
  if vals[0]:
   assert r[2]==site and r[3]==vals[0]
   assert r[6]==(vals[1] if (2-site)*vals[1]==r[5] else 0)
   c['search']+=1
   c['full']+=int(bool(r[6]))
def predict(link,x):
 if not link:return 0
 i,j,s=link
 return s*x[i]*x[j]
def assess(name,v):
 k=stats[str(site)+'/'+name]
 k['right']+=int(v==p)
 k['wrong']+=int(bool(v and v!=p))
 k['open']+=int(not v)
with gzip.open(d/'rows.gz') as f:
 def read():
  line=next(f)
  assert sha(line[:-1])==next(idx)
  return json.loads(line)
 for key,(seq,branches) in zip(M['keys'],M['streams'],strict=True):
  site,pair,sigma,order=key
  c=cost[str(site)]
  K,seal,rows,empty,initial=read()
  assert K==key and not empty and initial is None
  check(seq,rows)
  src={k:[] for k in roles}
  memory={}
  trace=[]
  signs=Counter()
  count=0
  last=0
  for k,r in enumerate(rows):
   if not r[3]:continue
   t=r[3]*r[6]
   if r[1] in src:
    src[r[1]].append(t)
   else:
    x=tuple(v for l in src.values() for v in l[-2:])
    assert list(x)==M['train'][::order][count] and r[3]==-x[1]
    count+=1
    if not t:
     assert r[8]==last
     continue
    signs[t]+=1
    memory[x]=t
    candidates=[[a,b,s] for a,b in P for s in (-1,1)
                if all(v[a]*v[b]*s==y for v,y in memory.items())]
    ref=candidates[0] if len(candidates)==1 else None
    assert r[-1][2]==[len(memory),len(candidates),ref]
    trace.append([k+1,count,*r[-1][2]])
   last=r[8]
  assert signs=={-1:8,1:8} and count==32
  c['links']+=int(ref==pair+[sigma])
  lookup={tuple(x):t for x,t in memory.items()}
  corr={(a,b):sum(x[a]*x[b]*t for x,t in memory.items()) for a,b in P}
  best=max(corr,key=lambda ab:abs(corr[ab]))
  table=list(best)+[1 if corr[best]>0 else -1]
  raw=[(a,b) for a,b in P if abs(sum(x[a]*x[b] for x in memory))==16]
  assert not raw
  audit.append([key,initial,trace,ref,table])
  for n,(tail,p) in enumerate(branches,1):
   K,q,par,child,log,target,ends=read()
   assert (K,q,par,target)==(key,n,seal,p)
   check(tail,log)
   values=[r[3]*r[6] for r in log if r[3]]
   x=tuple(r[3]*r[6] for a in roles for r in log if r[3] and r[1]==a)
   assert list(x)==M['test'][n-1] and len(values)==6
   assert all((r[8]>>12)==(last>>12) for r in log if r[3])
   for first,(r,controls) in zip(M['tests'],ends,strict=True):
    assert r[2]==site and r[3]==first and r[-1][1]==ref
    assert r[6]==(first*p if r[5]==(2-site)*first*p else 0)
    c['fixed']+=int(bool(r[4] and r[6]))
    c['fallback']+=int(bool(not r[4] and r[6]))
    c['blockedFallback']+=int(controls[1][0][1]==(2-site)*first*p)
    c['flipAddress']+=int(controls[2][0][1]!=r[5])
    assert controls[0]==r[-1]
    for name,item in zip(M['arms'][:5],[r[-1]]+controls,strict=True):
     assess(name,item[0][0]*first)
    assess('library',predict(ref,x))
    assess('table',predict(table,x))
    assess('single',x[1])
    assess('fixed',sigma*x[0]*x[5])
    assess('fixedPositive',x[0]*x[5])
    i,j,s=table
    original=[0,2,4,1,3,5]
    assess('position',s*values[original.index(i)]*values[original.index(j)])
    assess('rawPair',0)
    assess('exact',lookup.get(x,0))
    assess('inverse',lookup.get(tuple(-v for v in x),0))
 assert next(f,None) is None and next(idx,None) is None
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 for k,v in stats.items():print(k,dict(v))
 for k,_,trace,ref,table in audit:print(k,next(row for row in trace if row[-1]))
