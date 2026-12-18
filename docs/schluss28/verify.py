from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/schluss28')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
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
  for x,r in zip((-1,1),ends,strict=True):
   C['endMiss']+=weight*(r[2]!=j)
   C['hit']+=weight*bool(r[6])
   C['fixed']+=weight*bool(r[4] and r[6])
   C['wrong']+=weight*bool(r[4] and r[4]!=x*p)
   C['fallback']+=weight*bool(not r[4] and r[6])
   C['open']+=weight*(not r[4])
result=dict(training=training,stats=stats)
print(training,J('complete.json'))
for k,v in stats.items():print(k,*v.values())
assert J('analysis.json')==result
