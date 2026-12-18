from itertools import combinations,product
F=(0,1,1)
D=[tuple(-1 if k and j in (k,5) else 1 for j in range(6)) for k in range(5)]
ALL={(i,j,s) for i,j in combinations(range(6),2) for s in (-1,1)}
def val(link,x):
 if not link:return 0
 i,j,s=link
 return s*x[i]*x[j]
def fits(history):
 return {a for a in ALL if all(val(a,x)==t for x,t in history)}
def replay(rows,initial=None):
 ref=initial
 old=None
 hist=[]
 events=[]
 for n,(x,t) in enumerate(rows,1):
  if not t:continue
  if ref and val(ref,x)==t:continue
  if ref:
   old=ref
   ref=None
   hist=[]
  elif old and val(old,x)!=t:old=None
  hist=(hist+[(x,t)])[-5:]
  options=fits(hist)
  if old:options.add(old)
  if len(options)==1:
   ref=next(iter(options))
   old=None
  events.append([n,len(options),ref])
 return events,ref
def mixed():
 data=[]
 for i,j,rule in [(2,1,F),(0,3,(2,3,1))]:
  for x in D+D[:3]:
   v=list(x)
   v[i]=v[j]
   data.append((v,val(rule,v)))
 events,ref=replay(data,F)
 return dict(old=sorted(fits(data)),events=events,local=ref,last=sorted(fits(data[-5:])))
def observed(seq):
 values={'XY':[],'YX':[],'XZ':[]}
 rows=[]
 for _,path,(f,y) in seq:
  if not f:continue
  if path=='YZ':
   rows.append((tuple(v for a in values.values() for v in a[-2:]),f*y if y==-1 else 0))
  else:values[path].append(f*y)
 return rows
def preflight(nodes):
 result={}
 for name,parent,site,seq,tail,rule in nodes:
  rows=observed(seq)
  assert len(rows)==(40 if not tail else 20)
  events,ref=replay(rows,None if not tail else (0,2,1) if name.endswith('R') else F)
  assert tuple(rule)==ref
  if tail and name[-1] in 'GJIR':assert events[-1][0]-events[0][0]<=10
  result[name]=dict(visible=[k for k,(_,t) in enumerate(rows,1) if t],events=events,ref=ref)
 return result
