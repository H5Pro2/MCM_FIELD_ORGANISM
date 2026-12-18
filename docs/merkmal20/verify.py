import gzip,hashlib,json,math,collections,pathlib,shutil
P=pathlib.Path('docs/merkmal20')
z=json.loads((P/'complete.json').read_text())
for p,h in z['hashes'].items():assert hashlib.sha256((P/p).read_bytes()).hexdigest()==h
for p,h in json.loads((P/'consumed.json').read_text())['hashes'].items():assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h
print(z,[(p.name,p.stat().st_size) for p in P.iterdir()],shutil.disk_usage('.').free)
cases=json.loads((P/'cases.json').read_text())
C=collections.Counter();b=math.exp(-.15)
def sign(x):return (x>0)-(x<0)
for line in gzip.open(P/'rows.gz','rt'):
 n,arm,rows,rep=json.loads(line);j,e,seq=cases[n]
 hist=[[],[]];ds=[0.,0.]
 for k,((path,vals,*_),row) in enumerate(zip(seq,rows,strict=True)):
  i,x,p,d,y,g,pre,post,local,free,scores=row
  assert i==(k%4 if k%2 else 1+2*int(scores[1]>scores[0]))
  def at(z):
   h=hist[z]
   if arm in ('link','separate'):return sign(ds[z])
   if arm=='majority':return sign(sum(v for _,v in h))
   if arm=='exp':return sign(math.fsum(v*b**(2*(k-t)-1) for t,v in h))
   if arm=='fourth':return h[-4][1] if len(h)>=4 else 0
   if arm=='gap' and len(h)>=3 and h[-1][0]-h[-2][0]<=2 and h[-2][1]==h[-3][1]:return h[-2][1]
   return h[-1][1] if h else 0
  a,r=at(0),at(1)
  assert [a,r]==list(map(sign,pre))
  v=(a if 'Y' in path else r) if 'X' in path else 0 if arm=='separate' else a*r
  assert p==x*v and d==((-1,-1,1,1)[k%4] if k%2 or not p else (2-i)*p)
  assert x==(vals[0] if i==j else 0) and y==(vals[1] if i==j and vals[1]*(2-i)==d else 0)
  ds=[v*b*b for v in ds]
  if g:
   z0=int('Z' in path);hist[z0].append((k,x*y));ds[z0]+=g*x*y
  assert max(abs(ds[z]-local[z+1]) for z in range(2))<1e-12
  C['rows']+=1;C['absent']+=int(vals==[0,0]);C['unresolved']+=0
 C['unresolved']+=sum(q['times'][0] is None for q in rep['episodes'])
print(C)
