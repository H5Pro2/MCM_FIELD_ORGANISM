from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/schluss23')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
M=J('matrix.json')
stats=defaultdict(Counter)
groups=defaultdict(lambda:defaultdict(Counter))
details=[]
for line,h in zip(gzip.open(d/'rows.gz'),J('blocks.json'),strict=True):
 assert sha(line[:-1])==h
 j,case,_,seq,rows,branches=json.loads(line)
 mode,s,l,r,b,w=case
 c=stats[str(j)+mode]
 n=0
 when={}
 for t,row in enumerate(rows,1):
  n+=row[0]!=.1
  if row[1]=='XZ':
   c['full']+=bool(row[3]*row[6])
   c['missSite']+=row[2]!=j
   c['offers']+=1
  cand=[(L,(a-n)%L,B) for L,a,B in row[8][1]]
  assert (l,r,b) in cand
  for label,idx in [('L',0),('r',1),('b',2)]:
   if len({v[idx] for v in cand})==1:when.setdefault(label,[n,t])
  if len(cand)==1:when.setdefault('all',[n,t])
 assert n==60
 details.append([j,case,when,cand])
 c['left'+str(len(cand))]+=1
 if 'all' in when:c['pulse'+str(when['all'][0])]+=1
 for flip,_,tail,log,p,ends in branches:
  for x,row in zip((-1,1),ends,strict=True):
   c['actual']+=bool(row[6])
   c['fallback']+=not row[4] and bool(row[6])
   c['abstain']+=not row[4]
   c['wrong']+=bool(row[4] and row[4]!=p*x)
   c['endSiteMiss']+=row[2]!=j
   if mode!='core':continue
   for arm,(pred,slot) in zip(M['arms'],row[-1],strict=True):
    c[arm]+=w*int(row[2]==j and slot==(2-j)*x*p)
   z,ages,hist=log[-1][8]
   sig=tuple(v for _,v in hist)
   for lag in range(-1,9):
    key=(x,z,sig,tuple(a[lag] for a,_ in hist) if lag>=0 else ())
    groups[str(j)+'/'+str(lag)][key][p*x]+=w
bounds={k:sum(max(g.values()) for g in v.values()) for k,v in groups.items()}
print(bounds)
for k,c in stats.items():print(k,dict(c))
result=dict(stats=stats,bounds=bounds,details=details)
assert J('analysis.json')==json.loads(json.dumps(result))
