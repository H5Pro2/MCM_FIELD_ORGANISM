from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung22')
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
def decode(h):
 vals=[0,1,2,-2,-1]
 return [(h>>20)&7,(h>>23)&1,(h>>24)&3,(h>>26)&3,vals[(h>>28)%5],vals[(h>>28)//5]]
def mask(v):return sum(1<<j for j in v)
def active(m):return [i for i in range(3) if m&(1<<i)]
lookup={(c,n):([0,1][int(bool(c))]^n if abs(c)<2 else int(c>0)^int(n==2))
        for c in range(-2,3) for n in range(2 if abs(c)<2 else 3)}
with gzip.open(d/'rows.gz') as f:
 for key,nodes in zip(M['keys'],M['streams'],strict=True):
  site,plus,minus=key
  c=cost[str(site)]
  states={'':(None,0,[7,0,0,0,0,0])}
  seen={}
  outcomes=[]
  hits=Counter()
  for name,parent,expected,seq,ends,pref in nodes:
   line=next(f)
   assert sha(line[:-1])==next(idx)
   K,N,par,seal,rows,empty=json.loads(line)
   prev,k,before=states[parent]
   assert K==key and name==N and (prev is None or prev==par)
   z,u=measure(rows)
   assert z==expected
   m,ctx,old,n,l,r=before
   cells=[l,r]
   for j,((_,path,vals),row) in enumerate(zip(seq,rows,strict=True)):
    assert row[1]==path and 0<=row[8]<2**33
    if not vals[0]:continue
    assert row[2]==site and row[3]==vals[0]
    t=row[3]*row[6]
    if path!='YZ' or pref is None:
     c['search']+=1
     c['searchHit']+=int(bool(t))
    if path!='YZ':
     assert t==vals[0]*vals[1]
     continue
    pre=row[-1]
    assert pre[2]==z and pre[3]==m and pre[5:]==[old,ctx,*cells,n]
    if pref is not None:
     group='training' if name[0] in 'PQ' else name[0]
     side=lookup[cells[ctx],n] if old else None
     prod=z[(old-1)^side] if old else z[active(m)[0]]
     phase=(-1,-1,1,1)[(k+j)%4]
     assert phase==(2-site)*row[3]*pref
     assert row[5]==(2-site)*row[3]*prod and side==pre[4]
     assert row[6]==(vals[1] if (2-site)*vals[1]==row[5] else 0)
     hits[group]+=int(bool(t))
     c['tableAgree']+=1
     c['nullAbsent']+=int(not vals[1])
     c['nullWrong']+=int(not t and bool(vals[1]))
     if name in ('W1','W2','W3','L1','L2','L3'):
      view=[rows[:-1],row[:6],row[9:11],pre]
      if name[1]!='3':view=rows
      assert view==seen.setdefault(name[1],view)
      if name[0]=='W':
       c['sameBefore']+=1
       c['hold20agree']+=int(prod==pref)
     if name=='S1':
      lastU,last=outcomes[-1]
      target=int(cells[ctx]>0)
      total=sum(v for _,v in outcomes)
      c['globalCorrect']+=int((last^int(ctx!=lastU))==target)
      c['totalCorrect']+=int(int(total>2)==target)
      c['firstCorrect']+=int(side==plus)
    if t:
     good=[i for i,v in enumerate(z) if v==t]
     if len(active(m))==1 and not m&mask(good):
      old=active(m)[0]+1
      ctx=int(u>0)
      m |= mask(good)
      n=0
     else:
      m &= mask(good)
      if old and len(active(m))==1:
       y=int(active(m)[0]!=old-1)
       outcomes.append((ctx,y))
       v=2*y-1
       cells[ctx]=v*(2 if abs(cells[ctx])==2 or cells[ctx]==v else 1)
       old=n=0
       c['bookings']+=1
    elif old and pref is not None:
     n=(n+1)%(3 if abs(cells[ctx])==2 else 2)
    assert decode(row[8])==[m,ctx,old,n,*cells]
   states[name]=(seal,k+len(seq),[m,ctx,old,n,*cells])
   audit.append([key,name,before,states[name][2],rows[-1][3:7],rows[-1][-1]])
  stats[str(key)]=dict(hits)
 assert next(f,None) is None and next(idx,None) is None
result=dict(cost=cost,stats=stats,audit=audit)
if __name__=='__main__':
 assert json.loads(json.dumps(result))==J('analysis.json')
 print(dict(cost))
 print(dict(stats))
