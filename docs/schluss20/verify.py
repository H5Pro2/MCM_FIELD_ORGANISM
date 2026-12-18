from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/schluss20')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
M=J('matrix.json')
stats=defaultdict(Counter)
groups=defaultdict(lambda:defaultdict(Counter))
for line,h in zip(gzip.open(d/'rows.gz'),J('blocks.json'),strict=True):
 assert sha(line[:-1])==h
 a=json.loads(line)
 if len(a)==5:
  assert list(map(len,a[-1]))==[16,16]
  continue
 j,(mode,r,m,k),_,_,seq,rows,y,ends=a
 C=stats[str(j)+mode]
 C['stories']+=1
 pulses=0
 seen=[]
 solved=False
 for t,row in enumerate(rows):
  pulses+=row[0]!=.1
  if row[1]=='XZ':
   C['cost']+=1
   C['full']+=bool(row[3]*row[6])
   C['siteMiss']+=row[2]!=j
   if row[3]*row[6]:
    seen.append((t,row[8][0],row[3]*row[6]))
    if mode!='stable' and not solved and row[8][1].bit_count()==1:
     C['syncPulse'+str(pulses)]+=1
     C['syncContact'+str(t+1)]+=1
     solved=True
 for x,row in zip((-1,1),ends,strict=True):
  mask=row[8][1]
  C['reset'+str(row[8][-1])]+=1
  C['ages'+str(mask.bit_count())]+=1
  C['correctAge']+=mask==1<<r
  C['contains']+=bool(mask&(1<<r))
  C['hit']+=bool(row[6])
  C['fallback']+=bool(row[6] and not row[4])
  C['wrongSite']+=row[2]!=j
  C['wrong']+=bool(row[4] and row[4]!=x*y)
  C['abstain']+=not row[4]
  C['qualified']+=bool(row[6] and row[4]==x*y and mask==1<<r)
  for arm,(p,b) in zip(M['arms'],row[-1],strict=True):
   C[arm]+=row[2]==j and b==(2-j)*x*y
  if mode=='start':
   prod=tuple(v for _,_,v in seen)
   win=tuple(w for _,w,_ in seen)
   timing=tuple(t for t,_,_ in seen)
   for label,key in dict(gate=seen[0],p=seen[1],q=seen[2],products=prod,times=timing,windows=win,wp=(win,prod[1]),wq=(win,prod[2]),withoutP=(prod,win[2]),withoutQ=(prod,win[1])).items():
    groups[str(j)+label][x,key][x*y]+=1
bounds={k:sum(max(g.values()) for g in v.values()) for k,v in groups.items()}
print(bounds)
for k,c in stats.items():print(k,dict(c))
result=dict(stats=stats,bounds=bounds)
assert J('analysis.json')==result
