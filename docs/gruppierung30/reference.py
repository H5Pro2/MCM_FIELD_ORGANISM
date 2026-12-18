from itertools import product,combinations
D=[tuple(-1 if i==n else 1 for i in range(6)) for n in range(-1,6)]
E=[tuple(-1 if str(i) in m else 1 for i in range(6)) for m in ('','03','13','23','4','5','45')]
X=[v+(q,-q) for v in product((-1,1),repeat=4) if v.count(-1)%2 for q in (-1,1)]
worlds=[(a,a+1,4,1,t) for t in (1,-1) for a in (0,2)]
def fit(data,n):
 return [(i,j,s) for i,j in combinations(range(n),2) for s in (-1,1)
         if all(x[i]*x[j]*s==y for x,y in data)]
def flight(node):
 site,w,seq,tails=node
 a,b,k,s,t=worlds[w]
 expected=[]
 for path,order in [('XZ',D),('YZ',E)]:
  data=[]
  seen=[]
  tracks={'XY':[],'YX':[]}
  for z,(_,p,(f,v)) in enumerate(seq):
   if not f:continue
   assert z%4==site
   if p in tracks:
    assert v==-1
    tracks[p].append(-f)
   elif p==path:
    assert min(map(len,tracks.values()))>=3
    x=tuple(tracks['XY'][-3:]+tracks['YX'][-3:])
    tracks={'XY':[],'YX':[]}
    h=s*x[a]*x[b]
    assert x==order[len(seen)%7] and f==(1 if len(seen)<7 else -1)
    assert f*v==(h if path=='XZ' else t*h*x[k])
    if v<0:data.append((x if path=='XZ' else x+(h,),-f))
    seen.append((z,v<0,len(data),fit(data,6+(path=='YZ'))))
  assert len(seen)==14 and len(data)==7 and seen[-1][-1]==([(a,b,s)] if path=='XZ' else [(k,6,t)])
  expected+=seen
 assert len(tails)==32 and sum(tuple(-u for u in x) not in D+E and x not in D+E for x in X)==16
 for tail,(x,f) in zip(tails,product(X,(-1,1)),strict=True):
  assert len(tail)<=36 and not (len(seq)+len(tail)-2-site)%4
  assert [v[1] for v in tail if v[2][0]].count('YZ')==1
  assert tuple(-u for p in ('XY','YX') for _,r,(u,v) in tail if r==p and u)==x
  assert tail[-1][2]==[f,f*t*s*x[a]*x[b]*x[k]]
 return expected

import json
def canon(x):return json.loads(json.dumps(x,allow_nan=False))
def same(a,b):
 return type(a)==type(b) and (len(a)==len(b) and all(same(u,v) for u,v in zip(a,b)) if isinstance(a,list) else a.keys()==b.keys() and all(same(v,b[k]) for k,v in a.items()) if isinstance(a,dict) else a==b)
def pairs(a,b):
 return same(a,b)
def validate(m):
 assert m['count']==46440 and len(m['streams'])==8
 for n,node in enumerate(m['streams']):
  j,w,seq,tails=node
  assert [j,w]==[1+2*(n//4),n%4] and len(seq)==1005+j
  assert same(canon(flight(node)),m['expected'][n])
  assert all(len(tail)==29 and all(type(z)==int for z in tail[-1][2]) for tail in tails)
  if w%2:
   _,_,p,pt=m['streams'][n-1]
   assert pairs(p[-504:],seq[-504:])
   for u,v in zip(pt,tails,strict=True):
    assert pairs(u[:-1],v[:-1]) and pairs(u[-1][:2],v[-1][:2])
    assert u[-1][2]==[v[-1][2][0],-v[-1][2][1]]
   bad=canon(seq[-504:])
   next(z for z in bad if z[1]=='YZ')[2][0]*=-1
   assert not pairs(p[-504:],bad)
 return True
def visible(rows,start):
 return [[start+n,(start+n)%4,*r[:7],r[-1][1][0][-1] if r[1]=='YZ' else None] for n,r in enumerate(rows)]
