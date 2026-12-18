from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung15')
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
def sign(x):return int(x>0)-int(x<0)
def replay(rows):
 hist={'YX':[],'XZ':[]}
 av=[]
 train={}
 w=[0]*3
 def trends():
  return tuple(a[-2]*a[-1] for a in hist.values())
 def extract():
  t=trends()
  a=av[-3:]
  ids=[2]+[next(i for i,(_,b) in enumerate(a) if b[k]==t[k]) for k in range(2)]
  return tuple(a[i][0] for i in ids),ids
 for r in rows:
  path=r[1]
  p=r[3]*r[6]
  if not p:continue
  if path in hist:hist[path].append(p)
  if path=='XY':av.append((p,trends()))
  if path=='YZ':
   z,ids=extract()
   assert r[-1][2]==w and tuple(r[-1][1])==z and r[-1][4]==ids
   train[z]=p
   w=[a+b*p for a,b in zip(w,z)]
 return train,w,*extract(),av[-3:],trends()
audit=[]
idx=iter(J('blocks.json'))
records={}
with gzip.open(d/'rows.gz') as f:
 def read():
  line=next(f)
  assert sha(line[:-1])==next(idx)
  return json.loads(line)
 def check(seq,rows,part):
  c=cost[str(site)+part]
  for (_,path,vals),r in zip(seq,rows,strict=True):
   assert r[1]==path and 0<=r[8]<2**35
   if vals[0]:
    c['offers']+=1
    c['full']+=int(bool(r[3]*r[6]))
    c['miss']+=int(r[2]!=site)
    assert r[3]==vals[0] and (r[6]==vals[1] or path=='YZ')
 for key,(seq,branches) in zip(M['keys'],M['streams'],strict=True):
  site,law=key
  K,seal,rows=read()
  assert K==key
  check(seq,rows,'train')
  train,w,*_=replay(rows)
  assert len(train)==4
  audit.append([key,list(train.items()),w])
  diag={(1,-1):0,(-1,1):1,(-1,-1):2}[train[1,-1,-1],train[-1,1,-1]]
  for q,(tail,p) in enumerate(branches,1):
   K,n,parent,child,log,target,ends=read()
   assert (K,n,parent,target)==(key,q,seal,p)
   check(tail,log,'test')
   _,ww,z,ids,a,t=replay(rows+log)
   assert w==ww and list(z)==M['test'][q-1][0]
   seen=[r[1:4]+r[5:7] for r in log]
   assert seen==pairs.setdefault((site,q),seen)
   for x,r in zip(M['tests'],ends,strict=True):
    assert r[2]==site and r[3]==x and r[1]=='YZ' and bool(r[6])==bool(r[5]==(2-site)*p*x)
    assert r[-1][1]==list(z) and r[-1][2]==w and r[-1][4]==ids
    c=cost[str(site)+'end']
    y=r[4]*x
    c['fixedHit']+=int(bool(r[6] and y))
    c['conflictHit']+=int(bool(r[6] and y and p!=z[0]))
    c['wrong']+=int(bool(y and y!=p))
    c['fallback']+=int(bool(r[6] and not y))
    c['open']+=int(not y)
    c['miss']+=int(r[2]!=site)
   assert ends[0][4]==-ends[1][4] and ends[0][-1][1:]==ends[1][-1][1:]
   rank=r[-1][5]
   values=tuple(b for b,_ in a)
   records[site,law,t,values,tuple(b for _,b in a)]=(rank,y,r[5])
   tables=[{b[k]:v for v,b in a} for k in range(2)]
   table=[values[2],tables[0][t[0]],tables[1][t[1]]][diag]
   def vote(v):return sign(sum(b*g for b,g in zip(v,w)))
   flipped=[values[2]]+[values[1-i] for i in ids[1:]]
   sw=sign(w[0]*z[0]+w[2]*z[1]+w[1]*z[2])
   distances={u:sum(b!=g for b,g in zip(u,z)) for u in train}
   nn=sign(sum(train[u] for u in train if distances[u]==min(distances.values())))
   pred=[y,*z,values[0],values[1],values[1],sign(sum(z)),values[2 if diag==0 else 0],
         z[0 if diag==0 else 1],0,list(train.values())[-1],z[diag],table,train.get(z,0),
         train.get(z,-train.get(tuple(-b for b in z),0)),nn,0,sw,vote(flipped)]
   for arm,v in zip(M['arms'],pred,strict=True):
    m=stats[str(site)+'/'+arm]
    m['correct']+=int(v==p)
    m['wrong']+=int(bool(v and v!=p))
    m['open']+=int(not v)
    m['changed']+=int(y!=v)
   c=cost[str(site)+'rank']
   c['correct']+=int(rank==ids[law])
   if law:
    c['swapWeightRank']+=int(rank!=ids[3-law])
    c['swapTrendRank']+=int(rank!=1-ids[law])
    c['swapWeightAddress']+=int(sw!=y)
    c['swapTrendAddress']+=int(vote(flipped)!=y)
 assert next(f,None) is None and next(idx,None) is None
assert len(records)==192
for (site,law,t,v,b),(rank,y,direction) in records.items():
 c=cost[str(site)+'pairs']
 if law==1:
  r2,y2,d2=records[site,2,t,v,b]
  c['BC']+=1
  c['rankChange']+=int(rank!=r2)
  c['productChange']+=int(y!=y2)
  c['addressChange']+=int(direction!=d2)
 if law:
  if b[0]<b[1]:
   r2,y2,d2=records[site,law,t,v,(b[1],b[0],b[2])]
   c['trendPairs']+=1
   c['trendRank']+=int(rank!=r2)
   c['trendAddress']+=int(direction!=d2)
  for j in (0,1):
   if v[j]<0:
    vv=list(v)
    vv[j]=1
    r2,y2,d2=records[site,law,t,tuple(vv),b]
    label='selected' if rank==j else 'other'
    c[label]+=1
    c[label+'Address']+=int(direction!=d2)
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 print([(k,w) for k,t,w in audit])
 for k,m in stats.items():print(k,dict(m))
