from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/schluss30')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
checks=[]
def candidates(R):
 return [[e,b] for e in (0,1) for b in (-1,1) if all(r[e]*b==r[2]*r[3] for r in R)]
def counts(R):
 return [[sum(r[e]==x and r[e+2]==y for r in R) for x in (-1,1) for y in (-1,1)] for e in (0,1)]
M=J('matrix.json')
stats=defaultdict(Counter)
groups=defaultdict(lambda:defaultdict(Counter))
training=Counter()
for line,h in zip(gzip.open(d/'rows.gz'),J('blocks.json'),strict=True):
 assert sha(line[:-1])==h
 a=json.loads(line)
 if len(a)==5:
  j,w,seal,seq,rows=a
  training[str(j)]+=sum(bool(r[3]*r[6]) for r in rows)
  R=[]
  misses=0
  for r in rows:
   level,path,i,x,_,_,y=r[:7]
   if level==.075:now=[0]*4;stage=0
   if level==.125:stage=2
   misses+=i!=j
   if x*y:
    assert i==j
    t=stage+int(path=='XZ')
    assert now[t]==0
    now[t]=x*y
    if all(now):R.append(now[:])
  S=[r[:] for r in R]
  for a0,b0 in ((1,-1),(-1,1)):
   match=[r for r in S if r[:2]==[a0,b0]]
   if len(match)==2:
    u,v=match
    u[3],v[3]=v[3],u[3]
  checks.append(dict(site=j,world=w,measured=R,missing=32-sum(bool(r[3]*r[6]) for r in rows),
   offsite=misses,first=candidates(R[:1]),fit=candidates(R),single=counts(R),
   swapped=S,after=candidates(S),singleAfter=counts(S)))
  continue
 i,world,case,arm,parent,_,events,log,p,ends=a
 assert (i,world,parent)==(j,w,seal)
 row=log[2]
 choices=row[-1][1]
 assert row[5]==2*arm-1
 for name,action in zip(M['arms'],choices,strict=True):
  weight=.5 if action is None else int(action==arm)
  C=stats[str(j)+('limit' if w[0]==2 else 'main')+name]
  C['Z' if arm else 'Y']+=weight
  C['direct']+=weight*bool(row[6])
  C['miss']+=weight*(row[2]!=j)
  if name=='memory':
   C['open']+=2*weight
   for x,r in zip((-1,1),ends,strict=True):
    C['endMiss']+=weight*(r[2]!=j)
    C['hit']+=weight*(r[2]==j and (2-j)*x*p==(-1,-1,1,1)[(len(seq)+4)%4])
   C['fallback']=C['hit']
   C['fixed']=C['wrong']=0
   continue
  for x,r in zip((-1,1),ends,strict=True):
   C['endMiss']+=weight*(r[2]!=j)
   C['hit']+=weight*bool(r[6])
   C['fixed']+=weight*bool(r[4] and r[6])
   C['wrong']+=weight*bool(r[4] and r[4]!=x*p)
   C['fallback']+=weight*bool(not r[4] and r[6])
   C['open']+=weight*(not r[4])
result=dict(training=training,stats=stats,checks=checks)
if __name__=='__main__':
 assert result==J('analysis.json')
 print(training,J('complete.json'))
 for k,v in stats.items():print(k,*v.values())
 for a in checks:print(a['site'],a['world'],a['first'],a['fit'],a['after'],a['single']==a['singleAfter']==[[2]*4]*2,a['missing'],a['offsite'])
