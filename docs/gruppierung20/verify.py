from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung20')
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
idx=iter(J('blocks.json'))
pairs={}
histories={}
def measure(rows):
 src={'YX':[],'XZ':[]}
 av=[]
 def trend():return tuple(v[-1]*v[-2] for v in src.values())
 for r in rows:
  if not r[3] or r[1]=='YZ':continue
  t=r[3]*r[6]
  if r[1] in src:src[r[1]].append(t)
  else:av.append((t,trend()))
 z=[av[-1][0]]
 for i,b in enumerate(trend()):
  only,=[v for v,l in av if l[i]==b]
  z.append(only)
 return z,trend()[0]
with gzip.open(d/'rows.gz') as f:
 for key,nodes in zip(M['keys'],M['streams'],strict=True):
  site,order,env=key
  c=cost[str(site)]
  seals={'':None}
  learned=[]
  paths={}
  for name,parent,expected,seq,targets,action in nodes:
   line=next(f)
   assert sha(line[:-1])==next(idx)
   K,N,par,seal,rows,ends=json.loads(line)
   assert K==key and N==name and seals[parent] in (None,par)
   seals[name]=seal
   z,u=measure(rows)
   assert z==expected
   hits=[]
   for (_,path,vals),r in zip(seq,rows,strict=True):
    assert r[1]==path and 0<=r[8]<2**33
    if not vals[0]:continue
    assert r[2]==site and r[3]==vals[0]
    if path=='YZ':
     assert r[-1][2]==z
     hits.append(r)
    if path!='YZ' or name[0] in 'DF' or len(name)<=3 and name.startswith('U'):
     c['search']+=1
     c['searchHit']+=int(bool(r[6]))
    if r[6]:assert r[6]==vals[1]
   if name[0]=='D':
    assert sum(bool(r[6]) for r in hits)==1
   elif name[0]=='F':
    old=hits[0][-1][3]
    context=u
   elif name[0] in 'PQ':
    r,=hits
    c['trainingProbe']+=1
    c['trainingHit']+=int(bool(r[6]))
    if r[6]:
     new=(r[8]>>20)&7
     learned.append((context,int(new!=old)))
    audit.append([key,name,context,old,r[-1],r[6],r[8]])
   elif parent[0]!='U':
    trigger=u
    start=[r[1:4]+r[5:7] for r in rows]
    histories[tuple(a for a,b in learned),site,trigger,env]=learned[:]
   elif action is not None:
    r,=hits
    vis=int(name[-1])
    pre=r[-1]
    same=[start,[l[1:4]+l[5:7] for l in rows[:-1]],r[1:4],pre[1:4],pre[5:7]]
    assert pairs.setdefault((site,trigger),same)==same
    assert pre[3]==3 and pre[5]==1 and pre[6]==int(trigger>0)
    assert r[5]==(2-site)*z[action]*r[3]
    paths[name]=[pre[4],int(bool(r[6])),(r[8]>>20)&7,seal]
    audit.append([key,name,trigger,pre,r[5],r[6],r[8]])
   else:
    local,hit,mask,frozen=paths[parent]
    p=targets[0]
    side,vis=map(int,parent[-2:])
    correct=int(trigger!=env)
    assert len(ends)==2 and frozen==par
    fixed=fallback=wrong=0
    for x,r in zip(M['tests'],ends,strict=True):
     assert r[2]==site and r[3]==x and r[-1][2]==z and r[-1][3]==mask
     assert bool(r[6])==(r[5]==(2-site)*x*p)
     fixed+=int(bool(r[6] and r[4]))
     fallback+=int(bool(r[6] and not r[4]))
     wrong+=int(bool(r[4] and r[4]!=x*p))
    values=dict(paths=1,b=side,choiceRight=int(side==correct),immediate=hit,
          absent=1-vis,miss=int(vis and not hit),open=int(mask==3),
          falseSwitch=int(mask!=3 and mask!=1<<correct),fixed=fixed,
          fallback=fallback,wrong=wrong,total=hit+fixed+fallback)
    last,result=learned[-1]
    table=sum(2*b-1 for a,b in learned if a==trigger)
    choices=[local,0,1,None,0,int(last!=trigger),int(learned[0][0]!=trigger),
             result^int(last!=trigger),int(table>0)]
    for arm,choice in zip(arms,choices,strict=True):
     if choice is not None and choice!=side:continue
     for mode,mul in [('raw',1),('weighted',4 if vis else 1)]:
      k=stats[f'{site}/{order}/{mode}/{arm}']
      k.update({a:b*mul for a,b in values.items()})
  audit.append([key,'learned',learned])
  c['learned']+=len(learned)
  c['unresolved']+=4-len(learned)
  for tag in {n[:-2] for n in paths}:
   for v in '01':
    a,b=[paths[tag+i+v] for i in '01']
    assert a[0]==b[0]
    c['differentAfter'+v]+=int(a[3]!=b[3])
 assert next(f,None) is None and next(idx,None) is None
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 for k,v in stats.items():
  if 'weighted' in k:print(k,dict(v))
