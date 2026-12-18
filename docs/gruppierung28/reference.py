from itertools import product,combinations
D=[tuple(-1 if i==n else 1 for i in range(6)) for n in range(-1,6)]
X=[v+(-1,-1) for v in product((-1,1),repeat=4)]
worlds=[(0,1,2,1,1),(0,2,1,-1,-1),(1,3,0,1,-1),(2,3,1,-1,1)]
def fit(data,n):
 return [(i,j,s) for i,j in combinations(range(n),2) for s in (-1,1)
         if all(x[i]*x[j]*s==y for x,y in data)]
def flight(node):
 site,w,seq,tails=node
 a,b,k,s,t=worlds[w]
 expected=[]
 for path,order in [('XZ',D),('YZ',D[::-1])]:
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
 assert len(tails)==32 and sum(tuple(-u for u in x) not in D for x in X)==11
 for tail,(x,f) in zip(tails,product(X,(-1,1)),strict=True):
  assert len(tail)<=36 and not (len(seq)+len(tail)-2-site)%4
  assert [v[1] for v in tail if v[2][0]].count('YZ')==1
  assert tuple(-u for p in ('XY','YX') for _,r,(u,v) in tail if r==p and u)==x
  assert tail[-1][2]==(f,f*t*s*x[a]*x[b]*x[k])
 return expected
